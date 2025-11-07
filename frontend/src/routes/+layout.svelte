<script lang="ts">
	import '../app.css';
	import { theme } from '$stores/theme';
	import { onMount } from 'svelte';

	onMount(() => {
		// Initialize theme
		const currentTheme = localStorage.getItem('theme') || 'light';
		document.documentElement.setAttribute('data-theme', currentTheme);
	});
</script>

<div class="min-h-screen bg-base-100">
	<!-- Navigation -->
	<nav class="navbar bg-base-200 shadow-lg sticky top-0 z-50">
		<div class="container mx-auto">
			<div class="flex-1">
				<a href="/" class="btn btn-ghost text-xl font-bold gradient-laliga text-white px-6">
					⚽ LaLiga Analytics
				</a>
			</div>
			<div class="flex-none">
				<ul class="menu menu-horizontal px-1">
					<li><a href="/">Home</a></li>
					<li><a href="/standings">Standings</a></li>
					<li><a href="/matches">Matches</a></li>
					<li><a href="/teams">Teams</a></li>
					<li><a href="/predictions">Predictions</a></li>
					<li><a href="/fantasy">Fantasy</a></li>
				</ul>
				<button class="btn btn-ghost btn-circle" on:click={() => theme.toggle()}>
					<svg
						class="w-6 h-6"
						fill="none"
						stroke="currentColor"
						viewBox="0 0 24 24"
						xmlns="http://www.w3.org/2000/svg"
					>
						<path
							stroke-linecap="round"
							stroke-linejoin="round"
							stroke-width="2"
							d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"
						/>
					</svg>
				</button>
			</div>
		</div>
	</nav>

	<!-- Main Content -->
	<main class="container mx-auto px-4 py-8">
		<slot />
	</main>

	<!-- Footer -->
	<footer class="footer footer-center p-10 bg-base-200 text-base-content mt-auto">
		<aside>
			<p class="font-bold text-lg">LaLiga Analytics Platform</p>
			<p>Real-time analytics with AI-powered insights</p>
			<p>© 2024 - Built with SvelteKit & FastAPI</p>
		</aside>
		<nav>
			<div class="grid grid-flow-col gap-4">
				<a href="https://github.com" class="link link-hover">GitHub</a>
				<a href="/about" class="link link-hover">About</a>
				<a href="/api" class="link link-hover">API Docs</a>
			</div>
		</nav>
	</footer>
</div>
