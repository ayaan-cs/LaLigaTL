<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$utils/api';

	let budget = 100;
	let formation = '4-3-3';
	let optimizing = false;
	let optimizedTeam: any = null;

	const formations = [
		{ value: '4-3-3', label: '4-3-3' },
		{ value: '4-4-2', label: '4-4-2' },
		{ value: '3-5-2', label: '3-5-2' },
		{ value: '3-4-3', label: '3-4-3' },
		{ value: '5-3-2', label: '5-3-2' }
	];

	async function optimizeTeam() {
		optimizing = true;
		try {
			optimizedTeam = await api.optimizeFantasyTeam(budget, formation);
		} catch (error) {
			console.error('Error optimizing team:', error);
		} finally {
			optimizing = false;
		}
	}

	function getPositionEmoji(position: string) {
		const emojis: Record<string, string> = {
			Goalkeeper: '🧤',
			Defender: '🛡️',
			Midfielder: '⚙️',
			Forward: '⚽'
		};
		return emojis[position] || '👤';
	}

	function groupPlayersByPosition(players: any[]) {
		return {
			Goalkeeper: players.filter((p) => p.position === 'Goalkeeper'),
			Defender: players.filter((p) => p.position === 'Defender'),
			Midfielder: players.filter((p) => p.position === 'Midfielder'),
			Forward: players.filter((p) => p.position === 'Forward')
		};
	}
</script>

<svelte:head>
	<title>Fantasy Assistant - LaLiga Analytics</title>
</svelte:head>

<div class="mb-8">
	<h1 class="text-4xl font-bold mb-2">⚽ Fantasy Team Assistant</h1>
	<p class="text-lg opacity-70">AI-powered fantasy team optimization</p>
</div>

<div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
	<!-- Controls -->
	<section class="lg:col-span-1">
		<div class="card-laliga sticky top-24">
			<h2 class="text-2xl font-bold mb-6">Team Builder</h2>

			<div class="space-y-4">
				<!-- Budget -->
				<div class="form-control">
					<label class="label">
						<span class="label-text font-semibold">Budget (€M)</span>
						<span class="label-text-alt">{budget}</span>
					</label>
					<input type="range" min="50" max="200" bind:value={budget} class="range range-primary" step="10" />
					<div class="flex justify-between text-xs px-2 mt-1">
						<span>€50M</span>
						<span>€200M</span>
					</div>
				</div>

				<!-- Formation -->
				<div class="form-control">
					<label class="label">
						<span class="label-text font-semibold">Formation</span>
					</label>
					<select class="select select-bordered w-full" bind:value={formation}>
						{#each formations as form}
							<option value={form.value}>{form.label}</option>
						{/each}
					</select>
				</div>

				<div class="divider"></div>

				<!-- Optimize Button -->
				<button class="btn btn-primary btn-block btn-lg" on:click={optimizeTeam} disabled={optimizing}>
					{#if optimizing}
						<span class="loading loading-spinner"></span>
						Optimizing...
					{:else}
						🤖 Optimize Team
					{/if}
				</button>

				{#if optimizedTeam}
					<div class="stat-card">
						<div class="flex justify-between mb-2">
							<span>Total Value:</span>
							<span class="font-bold">€{optimizedTeam.total_value}M</span>
						</div>
						<div class="flex justify-between mb-2">
							<span>Budget Left:</span>
							<span class="font-bold text-success">€{optimizedTeam.budget_remaining}M</span>
						</div>
						<div class="flex justify-between">
							<span>Predicted Points:</span>
							<span class="font-bold text-primary">{optimizedTeam.total_predicted_points}</span>
						</div>
					</div>
				{/if}
			</div>
		</div>
	</section>

	<!-- Team Display -->
	<section class="lg:col-span-2">
		{#if optimizedTeam}
			<div class="card-laliga">
				<h2 class="text-2xl font-bold mb-6">Your Optimized Team</h2>

				<!-- Formation Display -->
				<div class="bg-gradient-to-br from-green-700 to-green-900 rounded-lg p-8 mb-6">
					{#each Object.entries(groupPlayersByPosition(optimizedTeam.players)) as [position, players]}
						{#if players.length > 0}
							<div class="mb-4">
								<h3 class="text-white font-bold mb-2">{position}s</h3>
								<div class="flex flex-wrap gap-2 justify-center">
									{#each players as player}
										<div class="bg-white/90 backdrop-blur rounded-lg p-3 min-w-[120px] text-center">
											<div class="text-2xl mb-1">{getPositionEmoji(player.position)}</div>
											<div class="font-bold text-sm">{player.name}</div>
											<div class="text-xs opacity-70">{player.team}</div>
											<div class="text-xs font-semibold text-primary mt-1">
												{player.predicted_points} pts
											</div>
											{#if optimizedTeam.captain?.name === player.name}
												<div class="badge badge-sm badge-accent mt-1">Captain</div>
											{/if}
										</div>
									{/each}
								</div>
							</div>
						{/if}
					{/each}
				</div>

				<!-- Player List -->
				<div class="overflow-x-auto">
					<table class="table table-zebra">
						<thead>
							<tr>
								<th>Player</th>
								<th>Team</th>
								<th>Position</th>
								<th>Value</th>
								<th>Predicted Pts</th>
								<th>Efficiency</th>
							</tr>
						</thead>
						<tbody>
							{#each optimizedTeam.players as player}
								<tr class={player.name === optimizedTeam.captain?.name ? 'bg-accent/20' : ''}>
									<td>
										<div class="flex items-center gap-2">
											{player.name}
											{#if player.name === optimizedTeam.captain?.name}
												<span class="badge badge-accent badge-sm">C</span>
											{/if}
										</div>
									</td>
									<td>{player.team}</td>
									<td>
										<span class="badge badge-ghost">
											{getPositionEmoji(player.position)} {player.position}
										</span>
									</td>
									<td>€{player.value}M</td>
									<td class="font-bold">{player.predicted_points}</td>
									<td class="font-semibold text-success">
										{(player.predicted_points / player.value).toFixed(2)}
									</td>
								</tr>
							{/each}
						</tbody>
					</table>
				</div>
			</div>
		{:else}
			<div class="card-laliga flex items-center justify-center" style="min-height: 400px;">
				<div class="text-center">
					<div class="text-6xl mb-4">⚽</div>
					<h3 class="text-2xl font-bold mb-2">Build Your Dream Team</h3>
					<p class="opacity-70 mb-4">Set your budget and formation, then click optimize!</p>
					<button class="btn btn-primary" on:click={optimizeTeam} disabled={optimizing}>
						Get Started
					</button>
				</div>
			</div>
		{/if}
	</section>
</div>

<!-- How It Works -->
<section class="mt-8">
	<div class="card-laliga">
		<h2 class="text-2xl font-bold mb-4">How Fantasy Optimization Works</h2>
		<div class="grid grid-cols-1 md:grid-cols-4 gap-4">
			<div class="text-center p-4 bg-base-100 rounded-lg">
				<div class="text-3xl mb-2">📊</div>
				<h3 class="font-bold mb-2">Player Analysis</h3>
				<p class="text-sm opacity-70">Analyzes player stats and performance</p>
			</div>
			<div class="text-center p-4 bg-base-100 rounded-lg">
				<div class="text-3xl mb-2">🎯</div>
				<h3 class="font-bold mb-2">Predict Points</h3>
				<p class="text-sm opacity-70">ML predicts fantasy points per player</p>
			</div>
			<div class="text-center p-4 bg-base-100 rounded-lg">
				<div class="text-3xl mb-2">⚙️</div>
				<h3 class="font-bold mb-2">Optimize</h3>
				<p class="text-sm opacity-70">Greedy algorithm finds best value</p>
			</div>
			<div class="text-center p-4 bg-base-100 rounded-lg">
				<div class="text-3xl mb-2">👑</div>
				<h3 class="font-bold mb-2">Select Captain</h3>
				<p class="text-sm opacity-70">Highest predicted points player</p>
			</div>
		</div>
	</div>
</section>
