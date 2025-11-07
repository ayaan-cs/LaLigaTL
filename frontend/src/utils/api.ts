/**
 * API Client for LaLiga Analytics Backend
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

interface FetchOptions extends RequestInit {
	params?: Record<string, string | number>;
}

async function fetchAPI(endpoint: string, options: FetchOptions = {}) {
	const { params, ...fetchOptions } = options;

	// Build URL with query parameters
	let url = `${API_BASE_URL}${endpoint}`;
	if (params) {
		const queryString = new URLSearchParams(
			Object.entries(params).map(([key, value]) => [key, String(value)])
		).toString();
		url += `?${queryString}`;
	}

	try {
		const response = await fetch(url, {
			...fetchOptions,
			headers: {
				'Content-Type': 'application/json',
				...fetchOptions.headers
			}
		});

		if (!response.ok) {
			throw new Error(`API Error: ${response.statusText}`);
		}

		return await response.json();
	} catch (error) {
		console.error('API request failed:', error);
		throw error;
	}
}

// API methods
export const api = {
	// Health check
	async health() {
		return fetchAPI('/health');
	},

	// Standings
	async getStandings(season?: number) {
		return fetchAPI('/standings', { params: season ? { season } : undefined });
	},

	// Matches
	async getMatches(status?: string, dateFrom?: string, dateTo?: string) {
		return fetchAPI('/matches', {
			params: { ...(status && { status }), ...(dateFrom && { dateFrom }), ...(dateTo && { dateTo }) }
		});
	},

	async getLiveMatches() {
		return fetchAPI('/matches/live');
	},

	async getUpcomingMatches(days: number = 7) {
		return fetchAPI('/matches/upcoming', { params: { days } });
	},

	async getMatch(matchId: number) {
		return fetchAPI(`/matches/${matchId}`);
	},

	// Teams
	async getTeam(teamId: number) {
		return fetchAPI(`/teams/${teamId}`);
	},

	async getTeamMatches(teamId: number, status?: string, limit: number = 10) {
		return fetchAPI(`/teams/${teamId}/matches`, {
			params: { ...(status && { status }), limit }
		});
	},

	async getTeamForm(teamId: number) {
		return fetchAPI(`/teams/${teamId}/form`);
	},

	async getTeamInsights(teamId: number) {
		return fetchAPI(`/teams/${teamId}/insights`);
	},

	// Head to Head
	async getHeadToHead(team1Id: number, team2Id: number, limit: number = 10) {
		return fetchAPI(`/head-to-head/${team1Id}/${team2Id}`, { params: { limit } });
	},

	// Top Scorers
	async getTopScorers(season?: number, limit: number = 20) {
		return fetchAPI('/scorers', {
			params: { ...(season && { season }), limit }
		});
	},

	// Predictions
	async predictMatch(homeTeamId: number, awayTeamId: number, homeForm?: string[], awayForm?: string[]) {
		return fetchAPI('/predict/match', {
			method: 'POST',
			body: JSON.stringify({
				home_team_id: homeTeamId,
				away_team_id: awayTeamId,
				home_form: homeForm,
				away_form: awayForm
			})
		});
	},

	async predictSeason() {
		return fetchAPI('/predict/season');
	},

	// Fantasy
	async optimizeFantasyTeam(budget: number = 100, formation: string = '4-3-3', mustInclude?: number[]) {
		return fetchAPI('/fantasy/optimize', {
			method: 'POST',
			body: JSON.stringify({
				budget,
				formation,
				must_include: mustInclude
			})
		});
	},

	// Competition
	async getCompetitionInfo() {
		return fetchAPI('/competition');
	}
};
