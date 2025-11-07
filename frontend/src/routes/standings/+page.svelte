<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$utils/api';

	let standings: any[] = [];
	let loading = true;
	let error = '';

	onMount(async () => {
		try {
			const data = await api.getStandings();
			standings = data.standings?.[0]?.table || [];
		} catch (err) {
			error = 'Failed to load standings';
			console.error(err);
		} finally {
			loading = false;
		}
	});

	function getPositionColor(position: number) {
		if (position <= 4) return 'bg-green-500';
		if (position <= 6) return 'bg-blue-500';
		if (position >= 18) return 'bg-red-500';
		return 'bg-gray-400';
	}

	function getQualificationBadge(position: number) {
		if (position <= 4) return 'Champions League';
		if (position === 5) return 'Europa League';
		if (position === 6) return 'Conference League';
		if (position >= 18) return 'Relegation';
		return '';
	}
</script>

<svelte:head>
	<title>LaLiga Standings - LaLiga Analytics</title>
</svelte:head>

<div class="mb-8">
	<h1 class="text-4xl font-bold mb-2">LaLiga Standings 2024-25</h1>
	<p class="text-lg opacity-70">Current league table and positions</p>
</div>

{#if loading}
	<div class="flex justify-center py-20">
		<span class="loading loading-spinner loading-lg"></span>
	</div>
{:else if error}
	<div class="alert alert-error">
		<span>{error}</span>
	</div>
{:else}
	<div class="card-laliga">
		<div class="overflow-x-auto">
			<table class="table table-zebra table-pin-rows">
				<thead>
					<tr>
						<th></th>
						<th>Position</th>
						<th>Team</th>
						<th>P</th>
						<th>W</th>
						<th>D</th>
						<th>L</th>
						<th>GF</th>
						<th>GA</th>
						<th>GD</th>
						<th>Pts</th>
						<th>Form</th>
					</tr>
				</thead>
				<tbody>
					{#each standings as team}
						<tr class="hover">
							<td>
								<div class="w-2 h-8 rounded {getPositionColor(team.position)}"></div>
							</td>
							<td class="font-bold text-lg">{team.position}</td>
							<td>
								<div class="flex items-center gap-3">
									{#if team.team.crest}
										<img src={team.team.crest} alt={team.team.name} class="team-badge" />
									{/if}
									<div>
										<div class="font-bold">{team.team.name}</div>
										{#if getQualificationBadge(team.position)}
											<span class="badge badge-sm {team.position <= 6 ? 'badge-success' : 'badge-error'}">
												{getQualificationBadge(team.position)}
											</span>
										{/if}
									</div>
								</div>
							</td>
							<td>{team.playedGames}</td>
							<td class="text-green-600 font-semibold">{team.won}</td>
							<td class="text-yellow-600 font-semibold">{team.draw}</td>
							<td class="text-red-600 font-semibold">{team.lost}</td>
							<td>{team.goalsFor}</td>
							<td>{team.goalsAgainst}</td>
							<td class="font-semibold {team.goalDifference > 0 ? 'text-green-600' : team.goalDifference < 0 ? 'text-red-600' : ''}">
								{team.goalDifference > 0 ? '+' : ''}{team.goalDifference}
							</td>
							<td class="font-bold text-lg">{team.points}</td>
							<td>
								<div class="flex gap-1">
									{#each (team.form || '').split('') as result}
										<div
											class="badge badge-sm {result === 'W' ? 'badge-success' : result === 'D' ? 'badge-warning' : 'badge-error'}"
										>
											{result}
										</div>
									{/each}
								</div>
							</td>
						</tr>
					{/each}
				</tbody>
			</table>
		</div>
	</div>

	<!-- Legend -->
	<div class="mt-6 flex flex-wrap gap-4 justify-center">
		<div class="flex items-center gap-2">
			<div class="w-4 h-4 bg-green-500 rounded"></div>
			<span class="text-sm">Champions League</span>
		</div>
		<div class="flex items-center gap-2">
			<div class="w-4 h-4 bg-blue-500 rounded"></div>
			<span class="text-sm">European Competition</span>
		</div>
		<div class="flex items-center gap-2">
			<div class="w-4 h-4 bg-red-500 rounded"></div>
			<span class="text-sm">Relegation</span>
		</div>
	</div>
{/if}
