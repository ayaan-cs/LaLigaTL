"""
API Routes for LaLiga Analytics
"""
from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from datetime import datetime

from ..services.football_api import football_api
from ..services.analytics import analytics_service
from ..ml.predictor import match_predictor, fantasy_optimizer
from ..models.schemas import (
    HealthResponse,
    PredictionInput,
    PredictionOutput,
    FantasyTeamInput,
    FantasyTeamOutput,
)
from ..core.config import settings

router = APIRouter()


# Health Check
@router.get("/health", response_model=HealthResponse)
async def health_check():
    """API health check"""
    # Test API connection
    try:
        await football_api.get_competition_info()
        api_connected = True
    except:
        api_connected = False

    return {
        "status": "healthy",
        "version": settings.VERSION,
        "timestamp": datetime.now(),
        "api_connected": api_connected,
    }


# Standings
@router.get("/standings")
async def get_standings(season: Optional[int] = None):
    """Get current LaLiga standings"""
    try:
        data = await football_api.get_standings(season)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Matches
@router.get("/matches")
async def get_matches(
    status: Optional[str] = Query(None, description="Match status filter"),
    date_from: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    date_to: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
):
    """Get LaLiga matches with optional filters"""
    try:
        data = await football_api.get_matches(status, date_from, date_to)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/matches/live")
async def get_live_matches():
    """Get currently live matches"""
    try:
        data = await football_api.get_live_matches()
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/matches/upcoming")
async def get_upcoming_matches(days: int = Query(7, ge=1, le=30)):
    """Get upcoming matches"""
    try:
        data = await football_api.get_upcoming_matches(days)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/matches/{match_id}")
async def get_match(match_id: int):
    """Get specific match details"""
    try:
        data = await football_api.get_match(match_id)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Teams
@router.get("/teams/{team_id}")
async def get_team(team_id: int):
    """Get team details"""
    try:
        data = await football_api.get_team(team_id)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/teams/{team_id}/matches")
async def get_team_matches(
    team_id: int,
    status: Optional[str] = None,
    limit: int = Query(10, ge=1, le=50),
):
    """Get matches for a specific team"""
    try:
        data = await football_api.get_team_matches(team_id, status, limit)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/teams/{team_id}/form")
async def get_team_form(team_id: int):
    """Get team form analysis"""
    try:
        # Get recent matches
        matches_data = await football_api.get_team_matches(team_id, status="FINISHED", limit=10)
        matches = matches_data.get("matches", [])

        # Calculate form
        form_data = analytics_service.calculate_form(matches, team_id)

        # Get team info
        team_data = await football_api.get_team(team_id)

        return {
            "team_id": team_id,
            "team_name": team_data.get("name", "Unknown"),
            **form_data,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/teams/{team_id}/insights")
async def get_team_insights(team_id: int):
    """Get AI-powered team insights"""
    try:
        # Get standings
        standings_data = await football_api.get_standings()
        standings = standings_data.get("standings", [{}])[0].get("table", [])

        insights = analytics_service.get_team_insights(standings, team_id)
        return insights
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Head to Head
@router.get("/head-to-head/{team1_id}/{team2_id}")
async def get_head_to_head(team1_id: int, team2_id: int, limit: int = Query(10, ge=1, le=20)):
    """Get head-to-head statistics between two teams"""
    try:
        matches = await football_api.get_head_to_head(team1_id, team2_id, limit)
        stats = analytics_service.calculate_head_to_head(matches, team1_id, team2_id)

        # Get team names
        team1_data = await football_api.get_team(team1_id)
        team2_data = await football_api.get_team(team2_id)

        return {
            "team1": {"id": team1_id, "name": team1_data.get("name", "Unknown")},
            "team2": {"id": team2_id, "name": team2_data.get("name", "Unknown")},
            **stats,
            "matches": matches[:5],  # Return last 5 matches
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Top Scorers
@router.get("/scorers")
async def get_top_scorers(season: Optional[int] = None, limit: int = Query(20, ge=1, le=50)):
    """Get top scorers"""
    try:
        data = await football_api.get_top_scorers(season)
        scorers = data.get("scorers", [])[:limit]
        return {"scorers": scorers, "season": data.get("season", {})}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Predictions
@router.post("/predict/match", response_model=PredictionOutput)
async def predict_match(prediction_input: PredictionInput):
    """Predict match outcome using ML"""
    try:
        # Get team data
        home_team_data = await football_api.get_team(prediction_input.home_team_id)
        away_team_data = await football_api.get_team(prediction_input.away_team_id)

        # Get standings for team stats
        standings_data = await football_api.get_standings()
        standings = standings_data.get("standings", [{}])[0].get("table", [])

        # Find team stats in standings
        home_stats = next(
            (
                t
                for t in standings
                if t.get("team", {}).get("id") == prediction_input.home_team_id
            ),
            {},
        )
        away_stats = next(
            (
                t
                for t in standings
                if t.get("team", {}).get("id") == prediction_input.away_team_id
            ),
            {},
        )

        # Convert standings format to expected format
        home_team_stats = {
            "goals_for": home_stats.get("goalsFor", 0),
            "goals_against": home_stats.get("goalsAgainst", 0),
            "points": home_stats.get("points", 0),
            "position": home_stats.get("position", 20),
        }

        away_team_stats = {
            "goals_for": away_stats.get("goalsFor", 0),
            "goals_against": away_stats.get("goalsAgainst", 0),
            "points": away_stats.get("points", 0),
            "position": away_stats.get("position", 20),
        }

        # Get form if not provided
        home_form = prediction_input.home_form
        away_form = prediction_input.away_form

        if not home_form:
            home_form_data = await get_team_form(prediction_input.home_team_id)
            home_form = list(home_form_data.get("form", ""))

        if not away_form:
            away_form_data = await get_team_form(prediction_input.away_team_id)
            away_form = list(away_form_data.get("form", ""))

        # Make prediction
        prediction = match_predictor.predict_match(
            home_team_stats, away_team_stats, home_form, away_form
        )

        return prediction
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Fantasy
@router.post("/fantasy/optimize", response_model=FantasyTeamOutput)
async def optimize_fantasy_team(team_input: FantasyTeamInput):
    """Optimize fantasy team selection"""
    try:
        # Get top scorers and players
        scorers_data = await football_api.get_top_scorers()
        scorers = scorers_data.get("scorers", [])

        # Get standings for opponent strength
        standings_data = await football_api.get_standings()
        standings = standings_data.get("standings", [{}])[0].get("table", [])

        # Prepare player data
        available_players = []

        for scorer in scorers[:100]:  # Top 100 players
            player = scorer.get("player", {})
            team = scorer.get("team", {})

            # Find team in standings
            team_standing = next(
                (t for t in standings if t.get("team", {}).get("id") == team.get("id")), {}
            )

            position = team_standing.get("position", 20)
            opponent_strength = (21 - position) / 20  # Normalize 0-1

            # Calculate predicted points
            player_stats = {
                "goals": scorer.get("goals", 0),
                "assists": scorer.get("assists", 0),
                "appearances": 20,  # Approximate
                "position": player.get("position", "Forward"),
            }

            predicted_points = match_predictor.predict_player_performance(
                player_stats, opponent_strength
            )

            available_players.append(
                {
                    "id": player.get("id"),
                    "name": player.get("name"),
                    "team": team.get("name"),
                    "position": player.get("position", "Forward"),
                    "market_value": 10000000,  # Default value (would need real data)
                    "predicted_points": predicted_points,
                }
            )

        # Optimize team
        optimized_team = fantasy_optimizer.optimize_team(
            available_players,
            budget=team_input.budget,
            formation=team_input.formation,
            must_include=team_input.must_include,
        )

        return optimized_team
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Season Predictions
@router.get("/predict/season")
async def predict_season():
    """Predict final league positions"""
    try:
        standings_data = await football_api.get_standings()
        standings = standings_data.get("standings", [{}])[0].get("table", [])

        # Calculate matches remaining (38 total in LaLiga)
        avg_played = sum(t.get("playedGames", 0) for t in standings) / len(standings)
        matches_remaining = max(0, int(38 - avg_played))

        prediction = analytics_service.predict_season_outcome(standings, matches_remaining)
        return prediction
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Competition Info
@router.get("/competition")
async def get_competition_info():
    """Get LaLiga competition information"""
    try:
        data = await football_api.get_competition_info()
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
