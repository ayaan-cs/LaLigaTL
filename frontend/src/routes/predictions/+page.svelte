<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$utils/api';

	let standings: any[] = [];
	let seasonPredictions: any = null;
	let selectedHomeTeam = 0;
	let selectedAwayTeam = 0;
	let matchPrediction: any = null;
	let loading = false;
	let predicting = false;

	onMount(async () => {
		loading = true;
		try {
			const [standingsData, predData] = await Promise.all([
				api.getStandings(),
				api.predictSeason()
			]);
			standings = standingsData.standings?.[0]?.table || [];
			seasonPredictions = predData;
		} catch (error) {
			console.error('Error loading data:', error);
		} finally {
			loading = false;
		}
	});

	async function predictMatch() {
		if (!selectedHomeTeam || !selectedAwayTeam || selectedHomeTeam === selectedAwayTeam) {
			return;
		}

		predicting = true;
		try {
			matchPrediction = await api.predictMatch(selectedHomeTeam, selectedAwayTeam);
		} catch (error) {
			console.error('Error predicting match:', error);
		} finally {
			predicting = false;
		}
	}

	function getProbabilityColor(prob: number) {
		if (prob >= 0.5) return 'text-green-600';
		if (prob >= 0.3) return 'text-yellow-600';
		return 'text-red-600';
	}
</script>

<svelte:head>
	<title>AI Predictions - LaLiga Analytics</title>
</svelte:head>

<div class="mb-8">
	<h1 class="text-4xl font-bold mb-2">🤖 AI Predictions</h1>
	<p class="text-lg opacity-70">Machine learning powered match outcome predictions</p>
</div>

{#if loading}
	<div class="flex justify-center py-20">
		<span class="loading loading-spinner loading-lg"></span>
	</div>
{:else}
	<div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
		<!-- Match Predictor -->
		<section>
			<div class="card-laliga">
				<h2 class="text-2xl font-bold mb-6">Match Outcome Predictor</h2>

				<div class="space-y-4">
					<!-- Home Team Selection -->
					<div class="form-control">
						<label class="label">
							<span class="label-text font-semibold">Home Team</span>
						</label>
						<select class="select select-bordered w-full" bind:value={selectedHomeTeam}>
							<option value={0}>Select home team...</option>
							{#each standings as team}
								<option value={team.team.id}>{team.team.name}</option>
							{/each}
						</select>
					</div>

					<!-- Away Team Selection -->
					<div class="form-control">
						<label class="label">
							<span class="label-text font-semibold">Away Team</span>
						</label>
						<select class="select select-bordered w-full" bind:value={selectedAwayTeam}>
							<option value={0}>Select away team...</option>
							{#each standings as team}
								<option value={team.team.id}>{team.team.name}</option>
							{/each}
						</select>
					</div>

					<button
						class="btn btn-primary btn-block"
						on:click={predictMatch}
						disabled={!selectedHomeTeam || !selectedAwayTeam || selectedHomeTeam === selectedAwayTeam || predicting}
					>
						{#if predicting}
							<span class="loading loading-spinner"></span>
							Predicting...
						{:else}
							Predict Match
						{/if}
					</button>
				</div>

				{#if matchPrediction}
					<div class="divider"></div>
					<div class="space-y-4">
						<h3 class="text-xl font-bold">Prediction Results</h3>

						<!-- Predicted Score -->
						<div class="text-center p-4 bg-base-200 rounded-lg">
							<p class="text-sm opacity-70 mb-2">Predicted Score</p>
							<p class="text-3xl font-bold">{matchPrediction.predicted_score}</p>
						</div>

						<!-- Probabilities -->
						<div class="grid grid-cols-3 gap-2">
							<div class="stat-card text-center">
								<p class="text-xs opacity-70 mb-1">Home Win</p>
								<p class="text-2xl font-bold {getProbabilityColor(matchPrediction.home_win_probability)}">
									{(matchPrediction.home_win_probability * 100).toFixed(1)}%
								</p>
							</div>
							<div class="stat-card text-center">
								<p class="text-xs opacity-70 mb-1">Draw</p>
								<p class="text-2xl font-bold {getProbabilityColor(matchPrediction.draw_probability)}">
									{(matchPrediction.draw_probability * 100).toFixed(1)}%
								</p>
							</div>
							<div class="stat-card text-center">
								<p class="text-xs opacity-70 mb-1">Away Win</p>
								<p class="text-2xl font-bold {getProbabilityColor(matchPrediction.away_win_probability)}">
									{(matchPrediction.away_win_probability * 100).toFixed(1)}%
								</p>
							</div>
						</div>

						<!-- Confidence -->
						<div class="flex items-center gap-2">
							<span class="text-sm">Confidence:</span>
							<progress class="progress progress-primary w-full" value={matchPrediction.confidence * 100} max="100"></progress>
							<span class="text-sm font-bold">{(matchPrediction.confidence * 100).toFixed(0)}%</span>
						</div>
					</div>
				{/if}
			</div>
		</section>

		<!-- Season Predictions -->
		<section>
			<div class="card-laliga">
				<h2 class="text-2xl font-bold mb-6">Season Outcome Predictions</h2>

				{#if seasonPredictions?.predictions}
					<div class="overflow-x-auto">
						<table class="table table-sm">
							<thead>
								<tr>
									<th>Projected</th>
									<th>Team</th>
									<th>Current</th>
									<th>Projected Pts</th>
									<th>Change</th>
								</tr>
							</thead>
							<tbody>
								{#each seasonPredictions.predictions.slice(0, 10) as pred}
									<tr>
										<td class="font-bold">{pred.projected_position}</td>
										<td>{pred.team.name}</td>
										<td class="opacity-70">{pred.current_position}</td>
										<td class="font-semibold">{pred.projected_points}</td>
										<td>
											{#if pred.position_change > 0}
												<span class="text-green-600">↑{pred.position_change}</span>
											{:else if pred.position_change < 0}
												<span class="text-red-600">↓{Math.abs(pred.position_change)}</span>
											{:else}
												<span class="opacity-50">-</span>
											{/if}
										</td>
									</tr>
								{/each}
							</tbody>
						</table>
					</div>

					<div class="mt-4 text-sm opacity-70">
						<p>* Predictions based on current form and remaining fixtures</p>
					</div>
				{:else}
					<div class="alert alert-info">
						<span>Season predictions will be available during the season</span>
					</div>
				{/if}
			</div>
		</section>
	</div>

	<!-- How It Works -->
	<section class="mt-8">
		<div class="card-laliga">
			<h2 class="text-2xl font-bold mb-4">How AI Predictions Work</h2>
			<div class="grid grid-cols-1 md:grid-cols-3 gap-4">
				<div class="p-4 bg-base-100 rounded-lg">
					<div class="text-3xl mb-2">📊</div>
					<h3 class="font-bold mb-2">Data Analysis</h3>
					<p class="text-sm opacity-70">Analyzes team stats, form, goals, and league position</p>
				</div>
				<div class="p-4 bg-base-100 rounded-lg">
					<div class="text-3xl mb-2">🧮</div>
					<h3 class="font-bold mb-2">ML Algorithm</h3>
					<p class="text-sm opacity-70">Uses weighted scoring with home advantage factors</p>
				</div>
				<div class="p-4 bg-base-100 rounded-lg">
					<div class="text-3xl mb-2">🎯</div>
					<h3 class="font-bold mb-2">Probability Calculation</h3>
					<p class="text-sm opacity-70">Generates win/draw/loss probabilities and score predictions</p>
				</div>
			</div>
		</div>
	</section>
{/if}
