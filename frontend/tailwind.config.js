/** @type {import('tailwindcss').Config} */
export default {
	content: ['./src/**/*.{html,js,svelte,ts}'],
	theme: {
		extend: {
			colors: {
				laliga: {
					primary: '#FF6900',
					secondary: '#1E1E1E',
					accent: '#FFD700'
				}
			}
		}
	},
	plugins: [require('daisyui'), require('@tailwindcss/typography')],
	daisyui: {
		themes: [
			{
				light: {
					primary: '#FF6900',
					secondary: '#1E1E1E',
					accent: '#FFD700',
					neutral: '#3D4451',
					'base-100': '#FFFFFF',
					info: '#3ABFF8',
					success: '#36D399',
					warning: '#FBBD23',
					error: '#F87272'
				},
				dark: {
					primary: '#FF6900',
					secondary: '#FFD700',
					accent: '#1E1E1E',
					neutral: '#2A2E37',
					'base-100': '#1A1A1A',
					info: '#3ABFF8',
					success: '#36D399',
					warning: '#FBBD23',
					error: '#F87272'
				}
			}
		],
		darkTheme: 'dark'
	}
};
