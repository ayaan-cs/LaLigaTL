<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$utils/api';

	let standings: any[] = [];
	let topScorers: any[] = [];
	let loading = true;
	let selectedTeam: any = null;
	let teamForm: any = null;

	onMount(async () => {
		try {
			const [standingsData, scorersData] = await Promise.all([
				api.getStandings(),
				api.getTopScorers(undefined, 50)
			]);
			standings = standingsData.standings?.[0]?.table || [];
			topScorers = scorersData.scorers || [];
		} catch (error) {
			console.error('Error loading data:', error);
		} finally {
			loading = false;
		}
	});

	async function selectTeam(team: any) {
		selectedTeam = team;
		try {
			teamForm = await api.getTeamForm(team.team.id);
		} catch (error) {
			console.error('Error loading team form:', error);
		}
	}

	function getTeamScorers(teamName: string) {
		return topScorers.filter((s) => s.team.name === teamName).slice(0, 3);
	}
</script>

<svelte:head>
	<title>Teams - LaLiga Analytics</title>
</svelte:head>

<div class="mb-8">
	<h1 class="text-4xl font-bold mb-2">LaLiga Teams</h1>
	<p class="text-lg opacity-70">Team statistics and top performers</p>
</div>

{#if loading}
	<div class="flex justify-center py-20">
		<span class="loading loading-spinner loading-lg"></span>
	</div>
{:else}
	<div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
		<!-- Team List -->
		<div class="lg:col-span-1">
			<div class="card-laliga">
				<h2 class="text-xl font-bold mb-4">All Teams</h2>
				<div class="space-y-2 max-h-[600px] overflow-y-auto">
					{#each standings as team}
						<button
							class="w-full p-3 text-left rounded-lg hover:bg-base-200 transition-colors {selectedTeam?.team.id === team.team.id ? 'bg-primary text-primary-content' : 'bg-base-100'}"
							on:click={() => selectTeam(team)}
						>
							<div class="flex items-center gap-3">
								{#if team.team.crest}
									<img src={team.team.crest} alt={team.team.name} class="team-badge" />
								{/if}
								<div class="flex-1">
									<div class="font-bold">{team.team.name}</div>
									<div class="text-sm opacity-70">Position: {team.position}</div>
								</div>
							</div>
						</button>
					{/each}
				</div>
			</div>
		</div>

		<!-- Team Details -->
		<div class="lg:col-span-2">
			{#if selectedTeam}
				<div class="space-y-6">
					<!-- Team Header -->
					<div class="card-laliga">
						<div class="flex items-center gap-4 mb-4">
							{#if selectedTeam.team.crest}
								<img src={selectedTeam.team.crest} alt={selectedTeam.team.name} class="w-20 h-20 rounded-lg" />
							{/if}
							<div>
								<h2 class="text-3xl font-bold">{selectedTeam.team.name}</h2>
								<p class="text-lg opacity-70">Position: #{selectedTeam.position}</p>
							</div>
						</div>

						<!-- Stats Grid -->
						<div class="grid grid-cols-2 md:grid-cols-4 gap-4">
							<div class="stat-card">
								<div class="text-xs opacity-70">Points</div>
								<div class="text-2xl font-bold">{selectedTeam.points}</div>
							</div>
							<div class="stat-card">
								<div class="text-xs opacity-70">Played</div>
								<div class="text-2xl font-bold">{selectedTeam.playedGames}</div>
							</div>
							<div class="stat-card">
								<div class="text-xs opacity-70">Goals For</div>
								<div class="text-2xl font-bold text-success">{selectedTeam.goalsFor}</div>
							</div>
							<div class="stat-card">
								<div class="text-xs opacity-70">Goals Against</div>
								<div class="text-2xl font-bold text-error">{selectedTeam.goalsAgainst}</div>
							</div>
						</div>
					</div>

					<!-- Form -->
					{#if teamForm}
						<div class="card-laliga">
							<h3 class="text-xl font-bold mb-4">Recent Form</h3>
							<div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
								<div class="stat-card">
									<div class="text-xs opacity-70">Wins</div>
									<div class="text-2xl font-bold text-success">{teamForm.wins}</div>
								</div>
								<div class="stat-card">
									<div class="text-xs opacity-70">Draws</div>
									<div class="text-2xl font-bold text-warning">{teamForm.draws}</div>
								</div>
								<div class="stat-card">
									<div class="text-xs opacity-70">Losses</div>
									<div class="text-2xl font-bold text-error">{teamForm.losses}</div>
								</div>
								<div class="stat-card">
									<div class="text-xs opacity-70">Form Rating</div>
									<div class="text-2xl font-bold">{teamForm.form_rating}%</div>
								</div>
							</div>
							<div class="flex gap-2 justify-center">
								{#each teamForm.form.split('') as result}
									<div class="w-10 h-10 rounded-lg flex items-center justify-center font-bold {result === 'W' ? 'bg-success text-success-content' : result === 'D' ? 'bg-warning text-warning-content' : 'bg-error text-error-content'}">
										{result}
									</div>
								{/each}
							</div>
						</div>
					{/if}

					<!-- Top Scorers for this team -->
					<div class="card-laliga">
						<h3 class="text-xl font-bold mb-4">Top Scorers</h3>
						{#each getTeamScorers(selectedTeam.team.name) as scorer}
							<div class="flex items-center justify-between p-3 bg-base-100 rounded-lg mb-2">
								<div>
									<div class="font-bold">{scorer.player.name}</div>
									<div class="text-sm opacity-70">{scorer.player.position}</div>
								</div>
								<div class="text-right">
									<div class="text-2xl font-bold">{scorer.goals}</div>
									<div class="text-xs opacity-70">goals</div>
								</div>
							</div>
						{:else}
							<div class="alert alert-info">
								<span>No top scorers data available</span>
							</div>
						{/each}
					</div>
				</div>
			{:else}
				<div class="card-laliga flex items-center justify-center" style="min-height: 400px;">
					<div class="text-center">
						<div class="text-6xl mb-4">⚽</div>
						<h3 class="text-2xl font-bold mb-2">Select a Team</h3>
						<p class="opacity-70">Click on a team to view detailed statistics</p>
					</div>
				</div>
			{/if}
		</div>
	</div>
{/if}
