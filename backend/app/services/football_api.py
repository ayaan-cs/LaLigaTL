"""
Football Data API Client
Integrates with football-data.org for live LaLiga data
"""
import httpx
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta
import asyncio
from ..core.config import settings


class FootballDataAPI:
    """Client for football-data.org API"""

    BASE_URL = "https://api.football-data.org/v4"

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or settings.FOOTBALL_DATA_API_KEY
        self.headers = {
            "X-Auth-Token": self.api_key,
            "Content-Type": "application/json",
        }
        self.competition_id = settings.LALIGA_COMPETITION_ID
        self._rate_limit_delay = 60 / settings.FOOTBALL_DATA_RATE_LIMIT  # seconds between requests

    async def _request(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """Make API request with rate limiting"""
        url = f"{self.BASE_URL}/{endpoint}"

        async with httpx.AsyncClient() as client:
            try:
                # Rate limiting
                await asyncio.sleep(self._rate_limit_delay)

                response = await client.get(url, headers=self.headers, params=params, timeout=10.0)
                response.raise_for_status()
                return response.json()
            except httpx.HTTPError as e:
                print(f"API request failed: {e}")
                return {"error": str(e)}

    async def get_standings(self, season: Optional[int] = None) -> Dict[str, Any]:
        """Get current LaLiga standings"""
        endpoint = f"competitions/{self.competition_id}/standings"
        params = {"season": season} if season else None
        return await self._request(endpoint, params)

    async def get_matches(
        self,
        status: Optional[str] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Get LaLiga matches
        status: SCHEDULED, LIVE, IN_PLAY, PAUSED, FINISHED, POSTPONED, SUSPENDED, CANCELLED
        """
        endpoint = f"competitions/{self.competition_id}/matches"
        params = {}
        if status:
            params["status"] = status
        if date_from:
            params["dateFrom"] = date_from
        if date_to:
            params["dateTo"] = date_to

        return await self._request(endpoint, params)

    async def get_live_matches(self) -> Dict[str, Any]:
        """Get currently live matches"""
        return await self.get_matches(status="IN_PLAY,PAUSED")

    async def get_upcoming_matches(self, days: int = 7) -> Dict[str, Any]:
        """Get upcoming matches"""
        today = datetime.now().date()
        date_from = today.isoformat()
        date_to = (today + timedelta(days=days)).isoformat()
        return await self.get_matches(status="SCHEDULED", date_from=date_from, date_to=date_to)

    async def get_team(self, team_id: int) -> Dict[str, Any]:
        """Get team details"""
        endpoint = f"teams/{team_id}"
        return await self._request(endpoint)

    async def get_team_matches(
        self, team_id: int, status: Optional[str] = None, limit: int = 10
    ) -> Dict[str, Any]:
        """Get matches for a specific team"""
        endpoint = f"teams/{team_id}/matches"
        params = {"limit": limit}
        if status:
            params["status"] = status
        return await self._request(endpoint, params)

    async def get_top_scorers(self, season: Optional[int] = None) -> Dict[str, Any]:
        """Get top scorers"""
        endpoint = f"competitions/{self.competition_id}/scorers"
        params = {"season": season} if season else None
        return await self._request(endpoint, params)

    async def get_competition_info(self) -> Dict[str, Any]:
        """Get LaLiga competition information"""
        endpoint = f"competitions/{self.competition_id}"
        return await self._request(endpoint)

    async def get_person(self, person_id: int) -> Dict[str, Any]:
        """Get player/person details"""
        endpoint = f"persons/{person_id}"
        return await self._request(endpoint)

    async def get_match(self, match_id: int) -> Dict[str, Any]:
        """Get specific match details"""
        endpoint = f"matches/{match_id}"
        return await self._request(endpoint)

    async def get_head_to_head(self, team1_id: int, team2_id: int, limit: int = 10) -> List[Dict[str, Any]]:
        """Get head-to-head matches between two teams"""
        # Get matches for team1
        team1_matches = await self.get_team_matches(team1_id, status="FINISHED", limit=50)

        h2h_matches = []
        if "matches" in team1_matches:
            for match in team1_matches["matches"]:
                home_id = match.get("homeTeam", {}).get("id")
                away_id = match.get("awayTeam", {}).get("id")

                if (home_id == team2_id or away_id == team2_id) and len(h2h_matches) < limit:
                    h2h_matches.append(match)

        return h2h_matches


# Singleton instance
football_api = FootballDataAPI()
