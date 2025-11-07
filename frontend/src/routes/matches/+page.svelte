<script lang="ts">
	import { onMount, onDestroy } from 'svelte';
	import { api } from '$utils/api';

	let liveMatches: any[] = [];
	let upcomingMatches: any[] = [];
	let loading = true;
	let activeTab: 'live' | 'upcoming' = 'live';
	let refreshInterval: any;

	async function loadMatches() {
		try {
			const [liveData, upcomingData] = await Promise.all([
				api.getLiveMatches(),
				api.getUpcomingMatches(7)
			]);

			liveMatches = liveData.matches || [];
			upcomingMatches = upcomingData.matches || [];
		} catch (error) {
			console.error('Error loading matches:', error);
		} finally {
			loading = false;
		}
	}

	onMount(() => {
		loadMatches();
		// Auto-refresh live matches every 30 seconds
		refreshInterval = setInterval(() => {
			if (activeTab === 'live') {
				loadMatches();
			}
		}, 30000);
	});

	onDestroy(() => {
		if (refreshInterval) clearInterval(refreshInterval);
	});

	function formatDate(dateString: string) {
		const date = new Date(dateString);
		return date.toLocaleDateString('en-US', {
			weekday: 'short',
			month: 'short',
			day: 'numeric',
			hour: '2-digit',
			minute: '2-digit'
		});
	}

	function getStatusBadge(status: string) {
		const badges: Record<string, string> = {
			IN_PLAY: 'badge-error',
			PAUSED: 'badge-warning',
			FINISHED: 'badge-success',
			SCHEDULED: 'badge-info'
		};
		return badges[status] || 'badge-ghost';
	}
</script>

<svelte:head>
	<title>Matches - LaLiga Analytics</title>
</svelte:head>

<div class="mb-8">
	<h1 class="text-4xl font-bold mb-2">LaLiga Matches</h1>
	<p class="text-lg opacity-70">Live scores and upcoming fixtures</p>
</div>

<!-- Tabs -->
<div class="tabs tabs-boxed mb-6">
	<button class="tab {activeTab === 'live' ? 'tab-active' : ''}" on:click={() => (activeTab = 'live')}>
		<span class="live-indicator mr-2"></span>
		Live Matches ({liveMatches.length})
	</button>
	<button class="tab {activeTab === 'upcoming' ? 'tab-active' : ''}" on:click={() => (activeTab = 'upcoming')}>
		📅 Upcoming ({upcomingMatches.length})
	</button>
</div>

{#if loading}
	<div class="flex justify-center py-20">
		<span class="loading loading-spinner loading-lg"></span>
	</div>
{:else}
	{#if activeTab === 'live'}
		{#if liveMatches.length === 0}
			<div class="alert alert-info">
				<span>No live matches at the moment</span>
			</div>
		{:else}
			<div class="grid grid-cols-1 md:grid-cols-2 gap-4">
				{#each liveMatches as match}
					<div class="match-card border-2 border-error">
						<div class="flex justify-between items-center mb-2">
							<span class="badge {getStatusBadge(match.status)}">{match.status}</span>
							<span class="text-sm opacity-70">Matchday {match.matchday}</span>
						</div>
						<div class="flex justify-between items-center">
							<div class="flex-1 text-right pr-4">
								<p class="font-bold text-lg">{match.homeTeam.name}</p>
							</div>
							<div class="px-6 text-center">
								<div class="text-4xl font-bold text-primary">
									{match.score.fullTime.home ?? 0} - {match.score.fullTime.away ?? 0}
								</div>
							</div>
							<div class="flex-1 pl-4">
								<p class="font-bold text-lg">{match.awayTeam.name}</p>
							</div>
						</div>
					</div>
				{/each}
			</div>
		{/if}
	{:else}
		{#if upcomingMatches.length === 0}
			<div class="alert alert-info">
				<span>No upcoming matches in the next 7 days</span>
			</div>
		{:else}
			<div class="grid grid-cols-1 md:grid-cols-2 gap-4">
				{#each upcomingMatches as match}
					<div class="match-card">
						<div class="flex justify-between items-center mb-3">
							<span class="badge badge-info">{match.status}</span>
							<span class="text-sm opacity-70">{formatDate(match.utcDate)}</span>
						</div>
						<div class="flex justify-between items-center">
							<div class="flex-1">
								<p class="font-bold text-lg">{match.homeTeam.name}</p>
							</div>
							<div class="px-6">
								<p class="text-2xl font-bold">VS</p>
							</div>
							<div class="flex-1 text-right">
								<p class="font-bold text-lg">{match.awayTeam.name}</p>
							</div>
						</div>
						<div class="mt-3 flex justify-between text-sm opacity-70">
							<span>Matchday {match.matchday}</span>
							{#if match.venue}
								<span>📍 {match.venue}</span>
							{/if}
						</div>
					</div>
				{/each}
			</div>
		{/if}
	{/if}
{/if}
