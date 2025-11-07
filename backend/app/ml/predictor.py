"""
ML-based match prediction and analytics
"""
import numpy as np
from typing import Dict, List, Tuple
from datetime import datetime
import joblib
import os


class MatchPredictor:
    """Predict match outcomes using ML"""

    def __init__(self):
        self.model = None
        self.is_trained = False

    def _calculate_form_score(self, form: List[str]) -> float:
        """Calculate form score from recent results (W/D/L)"""
        if not form:
            return 0.5

        points = {"W": 1.0, "D": 0.5, "L": 0.0}
        weights = [1.5, 1.3, 1.1, 1.0, 0.9]  # Recent matches weighted more

        score = 0
        total_weight = 0

        for i, result in enumerate(form[:5]):  # Last 5 matches
            weight = weights[i] if i < len(weights) else 0.8
            score += points.get(result, 0.5) * weight
            total_weight += weight

        return score / total_weight if total_weight > 0 else 0.5

    def _calculate_team_strength(self, team_stats: Dict) -> float:
        """Calculate overall team strength"""
        # Normalize metrics
        goals_for = team_stats.get("goals_for", 0)
        goals_against = team_stats.get("goals_against", 0)
        points = team_stats.get("points", 0)
        position = team_stats.get("position", 20)

        # Calculate strength score (0-100)
        position_score = (21 - position) / 20 * 30  # 30 points max
        attack_score = min(goals_for / 100 * 30, 30)  # 30 points max
        defense_score = max(0, (100 - goals_against) / 100 * 25)  # 25 points max
        points_score = min(points / 100 * 15, 15)  # 15 points max

        total = position_score + attack_score + defense_score + points_score
        return min(total / 100, 1.0)

    def predict_match(
        self,
        home_team_stats: Dict,
        away_team_stats: Dict,
        home_form: List[str] = None,
        away_form: List[str] = None,
    ) -> Dict[str, float]:
        """
        Predict match outcome probabilities
        Returns: {home_win_prob, draw_prob, away_win_prob, predicted_score}
        """
        # Calculate team strengths
        home_strength = self._calculate_team_strength(home_team_stats)
        away_strength = self._calculate_team_strength(away_team_stats)

        # Calculate form scores
        home_form_score = self._calculate_form_score(home_form) if home_form else 0.5
        away_form_score = self._calculate_form_score(away_form) if away_form else 0.5

        # Home advantage factor
        home_advantage = 0.15

        # Combined scores
        home_score = (home_strength * 0.6 + home_form_score * 0.4) + home_advantage
        away_score = away_strength * 0.6 + away_form_score * 0.4

        # Calculate probabilities using logistic approach
        strength_diff = home_score - away_score

        # Base probabilities
        if strength_diff > 0.3:
            home_prob = 0.55 + min(strength_diff * 0.5, 0.35)
            draw_prob = max(0.20 - abs(strength_diff) * 0.2, 0.10)
            away_prob = 1 - home_prob - draw_prob
        elif strength_diff < -0.3:
            away_prob = 0.55 + min(abs(strength_diff) * 0.5, 0.35)
            draw_prob = max(0.20 - abs(strength_diff) * 0.2, 0.10)
            home_prob = 1 - away_prob - draw_prob
        else:
            draw_prob = 0.30 - abs(strength_diff) * 0.3
            home_prob = 0.35 + strength_diff * 0.3 + home_advantage
            away_prob = 1 - home_prob - draw_prob

        # Ensure probabilities sum to 1 and are valid
        total = home_prob + draw_prob + away_prob
        home_prob, draw_prob, away_prob = home_prob / total, draw_prob / total, away_prob / total

        # Predict likely score
        home_goals = max(0, round(home_score * 3))
        away_goals = max(0, round(away_score * 3))

        # Calculate confidence based on strength difference
        confidence = min(abs(strength_diff) + 0.5, 0.95)

        return {
            "home_win_probability": round(home_prob, 3),
            "draw_probability": round(draw_prob, 3),
            "away_win_probability": round(away_prob, 3),
            "predicted_score": f"{home_goals}-{away_goals}",
            "confidence": round(confidence, 3),
        }

    def predict_player_performance(self, player_stats: Dict, opponent_strength: float) -> float:
        """
        Predict player fantasy points for next match
        """
        # Base score from recent form
        goals_per_game = player_stats.get("goals", 0) / max(player_stats.get("appearances", 1), 1)
        assists_per_game = player_stats.get("assists", 0) / max(player_stats.get("appearances", 1), 1)

        position = player_stats.get("position", "Midfielder")

        # Position-based scoring
        if position == "Forward":
            base_score = goals_per_game * 10 + assists_per_game * 6
        elif position == "Midfielder":
            base_score = goals_per_game * 8 + assists_per_game * 7
        elif position == "Defender":
            base_score = goals_per_game * 12 + assists_per_game * 8 + 2  # Base defensive points
        else:  # Goalkeeper
            base_score = 3  # Base keeper points

        # Adjust for opponent strength (easier opponents = higher expected points)
        opponent_factor = 1.0 + (1.0 - opponent_strength) * 0.5

        predicted_points = base_score * opponent_factor

        return round(predicted_points, 2)


class FantasyOptimizer:
    """Optimize fantasy team selection"""

    def __init__(self):
        self.predictor = MatchPredictor()

    def optimize_team(
        self,
        available_players: List[Dict],
        budget: float = 100.0,
        formation: str = "4-3-3",
        must_include: List[int] = None,
    ) -> Dict:
        """
        Optimize fantasy team selection using greedy algorithm
        formation: e.g., "4-3-3" means 4 defenders, 3 midfielders, 3 forwards
        """
        must_include = must_include or []

        # Parse formation
        def_count, mid_count, fwd_count = map(int, formation.split("-"))
        gk_count = 1

        # Sort players by predicted points / value ratio
        for player in available_players:
            value = player.get("market_value", 1000000) / 1000000  # Convert to millions
            points = player.get("predicted_points", 0)
            player["value"] = value
            player["efficiency"] = points / value if value > 0 else 0

        # Separate by position
        goalkeepers = [p for p in available_players if p.get("position") == "Goalkeeper"]
        defenders = [p for p in available_players if p.get("position") == "Defender"]
        midfielders = [p for p in available_players if p.get("position") == "Midfielder"]
        forwards = [p for p in available_players if p.get("position") == "Forward"]

        # Sort by efficiency
        goalkeepers.sort(key=lambda x: x["efficiency"], reverse=True)
        defenders.sort(key=lambda x: x["efficiency"], reverse=True)
        midfielders.sort(key=lambda x: x["efficiency"], reverse=True)
        forwards.sort(key=lambda x: x["efficiency"], reverse=True)

        selected_team = []
        remaining_budget = budget

        # Helper function to select players
        def select_players(pool, count, position_name):
            nonlocal remaining_budget
            selected = []

            # First add must-include players
            for player_id in must_include:
                for player in pool:
                    if player.get("id") == player_id and player not in selected:
                        if player["value"] <= remaining_budget:
                            selected.append(player)
                            remaining_budget -= player["value"]
                            break

            # Then fill remaining slots
            for player in pool:
                if len(selected) >= count:
                    break
                if player not in selected and player["value"] <= remaining_budget:
                    selected.append(player)
                    remaining_budget -= player["value"]

            return selected

        # Select team
        selected_gk = select_players(goalkeepers, gk_count, "Goalkeeper")
        selected_def = select_players(defenders, def_count, "Defender")
        selected_mid = select_players(midfielders, mid_count, "Midfielder")
        selected_fwd = select_players(forwards, fwd_count, "Forward")

        selected_team = selected_gk + selected_def + selected_mid + selected_fwd

        # Calculate total points and value
        total_points = sum(p.get("predicted_points", 0) for p in selected_team)
        total_value = sum(p.get("value", 0) for p in selected_team)

        # Select captain (highest predicted points)
        captain = max(selected_team, key=lambda x: x.get("predicted_points", 0)) if selected_team else None

        return {
            "total_value": round(total_value, 2),
            "total_predicted_points": round(total_points, 2),
            "formation": formation,
            "players": selected_team,
            "captain": captain,
            "budget_remaining": round(remaining_budget, 2),
        }


# Singleton instances
match_predictor = MatchPredictor()
fantasy_optimizer = FantasyOptimizer()
