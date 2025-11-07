# ⚽ LaLiga Analytics Platform

> Real-time LaLiga statistics, AI-powered predictions, and fantasy football optimization

[![Built with SvelteKit](https://img.shields.io/badge/SvelteKit-FF3E00?style=for-the-badge&logo=svelte&logoColor=white)](https://kit.svelte.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![Deploy to Netlify](https://img.shields.io/badge/Netlify-00C7B7?style=for-the-badge&logo=netlify&logoColor=white)](https://www.netlify.com/)

## 🌟 Features

### Core Features
- ⚡ **Live Match Tracking** - Real-time scores and match updates
- 📊 **League Standings** - Current LaLiga table with detailed stats
- 🏆 **Team Analytics** - Comprehensive team statistics and form analysis
- 👥 **Player Statistics** - Top scorers, assists, and individual performance
- 📈 **Historical Data** - Season-long trends and comparisons

### AI-Powered Features
- 🤖 **Match Predictions** - ML-based outcome probability predictions
- 🎯 **Fantasy Optimization** - AI-optimized fantasy team selection
- 📉 **Form Analysis** - Team performance trends
- 🔮 **Season Projections** - End-of-season position predictions
- ⚔️ **Head-to-Head Stats** - Historical matchup analysis

### UI/UX
- 🌓 **Dark/Light Mode** - Theme toggle with persistent preference
- 📱 **Fully Responsive** - Mobile-first design
- 🎨 **Modern UI** - Clean interface with Tailwind CSS + DaisyUI
- ⚡ **Fast Performance** - SvelteKit with optimized builds

## 🏗️ Tech Stack

### Frontend
- **Framework:** SvelteKit with TypeScript
- **Styling:** Tailwind CSS + DaisyUI
- **Charts:** Chart.js
- **Deployment:** Netlify

### Backend
- **Framework:** FastAPI (Python)
- **Data Source:** football-data.org API
- **ML/AI:** Scikit-learn, Hugging Face
- **Deployment:** Netlify Functions

## 🚀 Getting Started

### Prerequisites
- Node.js 20+
- Python 3.11+
- npm or yarn
- football-data.org API key (free tier)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ayaan-cs/LaLigaTL.git
   cd LaLigaTL
   ```

2. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt

   # Create .env file
   cp .env.example .env
   # Edit .env and add your FOOTBALL_DATA_API_KEY
   ```

3. **Frontend Setup**
   ```bash
   cd ../frontend
   npm install

   # Create .env file (optional for local dev)
   cp .env.example .env
   ```

### Development

**Run Backend:**
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

**Run Frontend:**
```bash
cd frontend
npm run dev
```

Visit `http://localhost:5173` to see the app!

API docs available at `http://localhost:8000/api/v1/docs`

## 📦 Deployment

### Netlify Deployment (Recommended)

1. **Connect to Netlify**
   - Push code to GitHub
   - Import repository in Netlify
   - Netlify will auto-detect the `netlify.toml` configuration

2. **Set Environment Variables**
   In Netlify dashboard, set:
   - `FOOTBALL_DATA_API_KEY` - Your football-data.org API key
   - `HUGGINGFACE_API_KEY` - Your Hugging Face API key (optional)

3. **Deploy**
   - Netlify will automatically build and deploy
   - Frontend will be on CDN
   - Backend will run as serverless functions

### Get API Keys (Free!)

1. **football-data.org**
   - Visit https://www.football-data.org/client/register
   - Sign up for free tier (10 calls/minute)
   - Use API key in backend `.env`

2. **Hugging Face** (Optional for enhanced AI)
   - Visit https://huggingface.co/settings/tokens
   - Create free account and token

## 📖 API Documentation

### Backend Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/standings` | GET | Get league standings |
| `/api/v1/matches` | GET | Get matches (filterable) |
| `/api/v1/matches/live` | GET | Get live matches |
| `/api/v1/teams/{id}` | GET | Get team details |
| `/api/v1/teams/{id}/form` | GET | Get team form |
| `/api/v1/head-to-head/{id1}/{id2}` | GET | Get H2H stats |
| `/api/v1/scorers` | GET | Get top scorers |
| `/api/v1/predict/match` | POST | Predict match outcome |
| `/api/v1/predict/season` | GET | Predict final standings |
| `/api/v1/fantasy/optimize` | POST | Optimize fantasy team |

Full API docs at `/api/v1/docs` when running locally

## 🎯 Roadmap Completion

✅ **Phase 1: Skeleton App** - Complete
- Data processing + basic visualization

✅ **Phase 2: API Integration** - Complete
- Live data + real-time tracking
- football-data.org API integration
- Auto-refresh for live matches

✅ **Phase 3: AI Insights** - Complete
- ML predictions for match outcomes
- Fantasy team optimization
- Season projections
- Form analysis

✅ **Bonus Features** - Complete
- Modern SvelteKit frontend
- Dark mode support
- Mobile responsive design
- Head-to-head analysis
- Team insights

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **football-data.org** for providing free LaLiga API
- **SvelteKit** team for the amazing framework
- **FastAPI** for the backend framework
- **DaisyUI** for beautiful UI components
- **Hugging Face** for AI/ML tools

## 📧 Contact

Project Link: [https://github.com/ayaan-cs/LaLigaTL](https://github.com/ayaan-cs/LaLigaTL)

---

**Built with ❤️ for LaLiga fans** ⚽