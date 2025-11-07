"""
Pydantic models for API request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class MatchStatus(str, Enum):
    """Match status enum"""
    SCHEDULED = "SCHEDULED"
    LIVE = "LIVE"
    IN_PLAY = "IN_PLAY"
    PAUSED = "PAUSED"
    FINISHED = "FINISHED"
    POSTPONED = "POSTPONED"
    SUSPENDED = "SUSPENDED"
    CANCELLED = "CANCELLED"


class TeamBase(BaseModel):
    """Base team model"""
    id: int
    name: str
    short_name: Optional[str] = None
    tla: Optional[str] = None  # Three Letter Abbreviation
    crest: Optional[str] = None


class Team(TeamBase):
    """Full team model"""
    founded: Optional[int] = None
    club_colors: Optional[str] = None
    venue: Optional[str] = None
    website: Optional[str] = None


class StandingPosition(BaseModel):
    """Team standing position"""
    position: int
    team: TeamBase
    played_games: int = Field(alias="playedGames")
    won: int
    draw: int
    lost: int
    points: int
    goals_for: int = Field(alias="goalsFor")
    goals_against: int = Field(alias="goalsAgainst")
    goal_difference: int = Field(alias="goalDifference")
    form: Optional[str] = None

    class Config:
        populate_by_name = True


class Standings(BaseModel):
    """League standings"""
    stage: str
    type: str
    table: List[StandingPosition]


class Score(BaseModel):
    """Match score"""
    home: Optional[int] = None
    away: Optional[int] = None


class FullTimeScore(BaseModel):
    """Full time score with halftime"""
    home: Optional[int] = None
    away: Optional[int] = None


class MatchScore(BaseModel):
    """Complete match score"""
    winner: Optional[str] = None
    duration: str = "REGULAR"
    full_time: FullTimeScore = Field(alias="fullTime")
    half_time: Optional[FullTimeScore] = Field(None, alias="halfTime")

    class Config:
        populate_by_name = True


class Match(BaseModel):
    """Match model"""
    id: int
    utc_date: datetime = Field(alias="utcDate")
    status: str
    matchday: int
    stage: str
    home_team: TeamBase = Field(alias="homeTeam")
    away_team: TeamBase = Field(alias="awayTeam")
    score: MatchScore
    venue: Optional[str] = None
    referees: Optional[List[Dict]] = None

    class Config:
        populate_by_name = True


class Player(BaseModel):
    """Player model"""
    id: int
    name: str
    first_name: Optional[str] = Field(None, alias="firstName")
    last_name: Optional[str] = Field(None, alias="lastName")
    date_of_birth: Optional[str] = Field(None, alias="dateOfBirth")
    nationality: Optional[str] = None
    position: Optional[str] = None
    shirt_number: Optional[int] = Field(None, alias="shirtNumber")

    class Config:
        populate_by_name = True


class Scorer(BaseModel):
    """Top scorer model"""
    player: Player
    team: TeamBase
    goals: int
    assists: Optional[int] = None
    penalties: Optional[int] = None


class PredictionInput(BaseModel):
    """Input for match prediction"""
    home_team_id: int
    away_team_id: int
    home_form: Optional[List[str]] = None
    away_form: Optional[List[str]] = None


class PredictionOutput(BaseModel):
    """Match prediction output"""
    home_win_probability: float
    draw_probability: float
    away_win_probability: float
    predicted_score: Optional[str] = None
    confidence: float


class FantasyTeamInput(BaseModel):
    """Input for fantasy team optimization"""
    budget: float = 100.0
    formation: str = "4-3-3"
    must_include: Optional[List[int]] = None  # Player IDs


class FantasyPlayer(BaseModel):
    """Fantasy player with score"""
    player_id: int
    name: str
    team: str
    position: str
    value: float
    predicted_points: float
    form: float


class FantasyTeamOutput(BaseModel):
    """Optimized fantasy team"""
    total_value: float
    total_predicted_points: float
    formation: str
    players: List[FantasyPlayer]
    captain: Optional[FantasyPlayer] = None


class FormAnalysis(BaseModel):
    """Team form analysis"""
    team_id: int
    team_name: str
    last_5_form: str
    last_10_form: str
    wins: int
    draws: int
    losses: int
    goals_scored: int
    goals_conceded: int
    form_rating: float


class HeadToHeadStats(BaseModel):
    """Head to head statistics"""
    team1_id: int
    team2_id: int
    team1_wins: int
    team2_wins: int
    draws: int
    matches_played: int
    last_meeting: Optional[Match] = None
    average_goals: float


class HealthResponse(BaseModel):
    """API health check response"""
    status: str
    version: str
    timestamp: datetime
    api_connected: bool
