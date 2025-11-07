"""
Analytics service for processing match and team data
"""
from typing import List, Dict, Optional
from collections import Counter


class AnalyticsService:
    """Service for calculating statistics and insights"""

    @staticmethod
    def calculate_form(matches: List[Dict], team_id: int) -> Dict:
        """
        Calculate team form from recent matches
        Returns form string, stats, and rating
        """
        if not matches:
            return {
                "form": "",
                "wins": 0,
                "draws": 0,
                "losses": 0,
                "goals_scored": 0,
                "goals_conceded": 0,
                "form_rating": 0.0,
            }

        form_chars = []
        wins = draws = losses = 0
        goals_scored = goals_conceded = 0

        for match in matches[:10]:  # Last 10 matches
            score = match.get("score", {})
            full_time = score.get("fullTime", {}) or score.get("full_time", {})

            home_team = match.get("homeTeam", {}) or match.get("home_team", {})
            away_team = match.get("awayTeam", {}) or match.get("away_team", {})

            home_id = home_team.get("id")
            away_id = away_team.get("id")

            home_score = full_time.get("home")
            away_score = full_time.get("away")

            if home_score is None or away_score is None:
                continue

            # Determine if team is home or away
            is_home = home_id == team_id

            if is_home:
                goals_scored += home_score
                goals_conceded += away_score
                if home_score > away_score:
                    form_chars.append("W")
                    wins += 1
                elif home_score == away_score:
                    form_chars.append("D")
                    draws += 1
                else:
                    form_chars.append("L")
                    losses += 1
            else:
                goals_scored += away_score
                goals_conceded += home_score
                if away_score > home_score:
                    form_chars.append("W")
                    wins += 1
                elif away_score == home_score:
                    form_chars.append("D")
                    draws += 1
                else:
                    form_chars.append("L")
                    losses += 1

        # Calculate form rating (0-100)
        total_matches = wins + draws + losses
        if total_matches > 0:
            points = wins * 3 + draws
            max_points = total_matches * 3
            form_rating = (points / max_points) * 100
        else:
            form_rating = 0

        return {
            "form": "".join(form_chars[:5]),  # Last 5
            "last_10_form": "".join(form_chars),
            "wins": wins,
            "draws": draws,
            "losses": losses,
            "goals_scored": goals_scored,
            "goals_conceded": goals_conceded,
            "form_rating": round(form_rating, 2),
        }

    @staticmethod
    def calculate_head_to_head(matches: List[Dict], team1_id: int, team2_id: int) -> Dict:
        """Calculate head-to-head statistics between two teams"""
        team1_wins = team2_wins = draws = 0
        total_goals_team1 = total_goals_team2 = 0
        matches_played = 0
        last_meeting = None

        for match in matches:
            score = match.get("score", {})
            full_time = score.get("fullTime", {}) or score.get("full_time", {})

            home_team = match.get("homeTeam", {}) or match.get("home_team", {})
            away_team = match.get("awayTeam", {}) or match.get("away_team", {})

            home_id = home_team.get("id")
            away_id = away_team.get("id")

            home_score = full_time.get("home")
            away_score = full_time.get("away")

            if home_score is None or away_score is None:
                continue

            matches_played += 1
            if not last_meeting:
                last_meeting = match

            # Determine which team is which
            if home_id == team1_id:
                total_goals_team1 += home_score
                total_goals_team2 += away_score
                if home_score > away_score:
                    team1_wins += 1
                elif away_score > home_score:
                    team2_wins += 1
                else:
                    draws += 1
            else:
                total_goals_team1 += away_score
                total_goals_team2 += home_score
                if away_score > home_score:
                    team1_wins += 1
                elif home_score > away_score:
                    team2_wins += 1
                else:
                    draws += 1

        avg_goals = (
            round((total_goals_team1 + total_goals_team2) / matches_played, 2)
            if matches_played > 0
            else 0
        )

        return {
            "team1_wins": team1_wins,
            "team2_wins": team2_wins,
            "draws": draws,
            "matches_played": matches_played,
            "average_goals": avg_goals,
            "last_meeting": last_meeting,
        }

    @staticmethod
    def get_team_insights(standings: List[Dict], team_id: int) -> Dict:
        """Generate insights for a specific team"""
        team_data = next((t for t in standings if t.get("team", {}).get("id") == team_id), None)

        if not team_data:
            return {"error": "Team not found"}

        position = team_data.get("position", 0)
        points = team_data.get("points", 0)
        goals_for = team_data.get("goalsFor", 0) or team_data.get("goals_for", 0)
        goals_against = team_data.get("goalsAgainst", 0) or team_data.get("goals_against", 0)
        form = team_data.get("form", "")

        insights = []

        # Position insights
        if position == 1:
            insights.append("🏆 Currently leading the league!")
        elif position <= 4:
            insights.append("⭐ In Champions League qualifying position")
        elif position <= 6:
            insights.append("🌟 In European competition qualifying zone")
        elif position >= 18:
            insights.append("⚠️ In relegation zone")

        # Form insights
        if form:
            recent_wins = form[:5].count("W")
            recent_losses = form[:5].count("L")

            if recent_wins >= 4:
                insights.append("🔥 Excellent recent form!")
            elif recent_losses >= 3:
                insights.append("📉 Poor recent form")

        # Attack/Defense balance
        goal_diff = goals_for - goals_against
        if goal_diff > 30:
            insights.append("⚔️ Exceptional goal difference")
        elif goal_diff < -15:
            insights.append("🛡️ Struggling defensively")

        if goals_for > 70:
            insights.append("⚽ Potent attacking force")
        elif goals_for < 30:
            insights.append("🎯 Struggling to score goals")

        return {"insights": insights, "team_data": team_data}

    @staticmethod
    def predict_season_outcome(standings: List[Dict], matches_remaining: int) -> Dict:
        """Predict final positions based on current form"""
        predictions = []

        for team in standings:
            current_points = team.get("points", 0)
            form = team.get("form", "")

            # Calculate form factor
            if form:
                recent_form = form[:5]
                form_points = recent_form.count("W") * 3 + recent_form.count("D")
                form_avg = form_points / 5 if len(recent_form) >= 5 else 1.5
            else:
                form_avg = 1.5

            # Project remaining points
            projected_points = current_points + (form_avg * matches_remaining)

            predictions.append(
                {
                    "team": team.get("team", {}),
                    "current_points": current_points,
                    "projected_points": round(projected_points, 1),
                    "current_position": team.get("position"),
                }
            )

        # Sort by projected points
        predictions.sort(key=lambda x: x["projected_points"], reverse=True)

        # Add projected positions
        for i, pred in enumerate(predictions, 1):
            pred["projected_position"] = i
            pred["position_change"] = pred["current_position"] - i

        return {"predictions": predictions}


analytics_service = AnalyticsService()
