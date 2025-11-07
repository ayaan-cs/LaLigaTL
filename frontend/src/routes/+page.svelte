<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$utils/api';

	let liveMatches: any[] = [];
	let standings: any[] = [];
	let topScorers: any[] = [];
	let loading = true;

	onMount(async () => {
		try {
			// Fetch data in parallel
			const [liveData, standingsData, scorersData] = await Promise.all([
				api.getLiveMatches(),
				api.getStandings(),
				api.getTopScorers()
			]);

			liveMatches = liveData.matches || [];
			standings = standingsData.standings?.[0]?.table?.slice(0, 5) || [];
			topScorers = scorersData.scorers?.slice(0, 5) || [];
		} catch (error) {
			console.error('Error loading data:', error);
		} finally {
			loading = false;
		}
	});
</script>

<svelte:head>
	<title>LaLiga Analytics - Home</title>
</svelte:head>

<!-- Hero Section -->
<div class="hero min-h-[60vh] gradient-laliga rounded-lg shadow-2xl mb-8">
	<div class="hero-content text-center text-white">
		<div class="max-w-md">
			<h1 class="text-5xl font-bold mb-4">LaLiga Analytics</h1>
			<p class="text-xl mb-6">Real-time stats, AI predictions & fantasy insights</p>
			<div class="flex gap-4 justify-center">
				<a href="/standings" class="btn btn-secondary btn-lg">View Standings</a>
				<a href="/predictions" class="btn btn-accent btn-lg">AI Predictions</a>
			</div>
		</div>
	</div>
</div>

{#if loading}
	<div class="flex justify-center py-20">
		<span class="loading loading-spinner loading-lg"></span>
	</div>
{:else}
	<!-- Live Matches -->
	{#if liveMatches.length > 0}
		<section class="mb-12">
			<h2 class="text-3xl font-bold mb-6 flex items-center gap-2">
				<span class="live-indicator"></span>
				Live Matches
			</h2>
			<div class="grid grid-cols-1 md:grid-cols-2 gap-4">
				{#each liveMatches as match}
					<div class="match-card">
						<div class="flex justify-between items-center">
							<div class="flex-1 text-right">
								<p class="font-bold">{match.homeTeam.name}</p>
							</div>
							<div class="px-6">
								<div class="text-3xl font-bold">
									{match.score.fullTime.home ?? 0} - {match.score.fullTime.away ?? 0}
								</div>
								<div class="text-xs text-center badge badge-error">LIVE</div>
							</div>
							<div class="flex-1">
								<p class="font-bold">{match.awayTeam.name}</p>
							</div>
						</div>
					</div>
				{/each}
			</div>
		</section>
	{/if}

	<div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
		<!-- Top 5 Standings -->
		<section>
			<h2 class="text-3xl font-bold mb-6">Top 5 Standings</h2>
			<div class="card-laliga">
				<div class="overflow-x-auto">
					<table class="table table-zebra">
						<thead>
							<tr>
								<th>Pos</th>
								<th>Team</th>
								<th>P</th>
								<th>W</th>
								<th>D</th>
								<th>L</th>
								<th>Pts</th>
							</tr>
						</thead>
						<tbody>
							{#each standings as team}
								<tr>
									<td class="font-bold">{team.position}</td>
									<td>{team.team.name}</td>
									<td>{team.playedGames}</td>
									<td>{team.won}</td>
									<td>{team.draw}</td>
									<td>{team.lost}</td>
									<td class="font-bold">{team.points}</td>
								</tr>
							{/each}
						</tbody>
					</table>
				</div>
				<div class="mt-4">
					<a href="/standings" class="btn btn-primary btn-block">View Full Standings</a>
				</div>
			</div>
		</section>

		<!-- Top Scorers -->
		<section>
			<h2 class="text-3xl font-bold mb-6">Top Scorers</h2>
			<div class="card-laliga">
				<div class="space-y-4">
					{#each topScorers as scorer, i}
						<div class="flex items-center gap-4 p-3 bg-base-100 rounded-lg">
							<div class="text-2xl font-bold text-primary">#{i + 1}</div>
							<div class="flex-1">
								<p class="font-bold">{scorer.player.name}</p>
								<p class="text-sm opacity-70">{scorer.team.name}</p>
							</div>
							<div class="text-right">
								<p class="text-2xl font-bold">{scorer.goals}</p>
								<p class="text-xs opacity-70">goals</p>
							</div>
						</div>
					{/each}
				</div>
				<div class="mt-4">
					<a href="/teams" class="btn btn-primary btn-block">View All Players</a>
				</div>
			</div>
		</section>
	</div>

	<!-- Features Section -->
	<section class="mt-12">
		<h2 class="text-3xl font-bold mb-6 text-center">Platform Features</h2>
		<div class="grid grid-cols-1 md:grid-cols-3 gap-6">
			<div class="stat-card text-center">
				<div class="text-4xl mb-2">📊</div>
				<h3 class="text-xl font-bold mb-2">Live Stats</h3>
				<p>Real-time match tracking and team statistics</p>
			</div>
			<div class="stat-card text-center">
				<div class="text-4xl mb-2">🤖</div>
				<h3 class="text-xl font-bold mb-2">AI Predictions</h3>
				<p>Machine learning powered match outcome predictions</p>
			</div>
			<div class="stat-card text-center">
				<div class="text-4xl mb-2">⚽</div>
				<h3 class="text-xl font-bold mb-2">Fantasy Assistant</h3>
				<p>Optimize your fantasy team with AI insights</p>
			</div>
		</div>
	</section>
{/if}
