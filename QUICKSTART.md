# 🚀 Quick Start Guide

## Get Your LaLiga Analytics Platform Running in 5 Minutes!

### Step 1: Get Your Free API Key (2 minutes)

1. Visit https://www.football-data.org/client/register
2. Fill in the form with your email
3. Check your email and verify
4. Copy your API key from the dashboard

### Step 2: Local Development (3 minutes)

```bash
# 1. Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 2. Create .env file
cp .env.example .env
# Edit .env and paste your API key:
# FOOTBALL_DATA_API_KEY=your_key_here

# 3. Run backend
uvicorn app.main:app --reload --port 8000
```

**In a new terminal:**

```bash
# 4. Frontend setup
cd frontend
npm install

# 5. Run frontend
npm run dev
```

**Open http://localhost:5173** - Your app is live! 🎉

### Step 3: Deploy to Netlify (FREE!)

#### Option A: CLI (Fastest)

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Login and deploy
netlify login
netlify init

# Set API key
netlify env:set FOOTBALL_DATA_API_KEY your_key_here

# Deploy!
netlify deploy --prod
```

#### Option B: Dashboard

1. Go to https://app.netlify.com
2. Click "Add new site" → "Import from Git"
3. Select your GitHub repo
4. Add environment variable:
   - Key: `FOOTBALL_DATA_API_KEY`
   - Value: your API key
5. Click "Deploy site"

**That's it!** Your site will be live at `https://your-site.netlify.app`

## 🎯 What You Get

- ⚡ **Live Matches** - Real-time scores
- 📊 **Standings** - Current LaLiga table
- 🏆 **Teams** - Detailed stats and form
- 🤖 **Predictions** - AI match forecasts
- ⚽ **Fantasy** - Optimized team builder

## 💡 Pro Tips

1. **Enable Live Updates**: The app auto-refreshes live matches every 30 seconds
2. **Dark Mode**: Click the moon icon in the navbar
3. **Mobile**: Fully responsive, works great on phones
4. **API Limits**: Free tier = 10 calls/min (plenty for personal use)

## 🆘 Troubleshooting

**Backend won't start?**
```bash
# Make sure you're in venv
source venv/bin/activate
# Check Python version (needs 3.11+)
python --version
```

**Frontend errors?**
```bash
# Clear node_modules and reinstall
rm -rf node_modules
npm install
```

**API not working?**
- Check your API key in `.env`
- Verify key is active at football-data.org
- Check rate limits (max 10 calls/min)

## 📚 Next Steps

- Read [README.md](README.md) for full documentation
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for advanced deployment
- Explore the API at `http://localhost:8000/api/v1/docs`

## 🎉 You're All Set!

Enjoy your LaLiga Analytics Platform!

Questions? Open an issue on GitHub.

---

**Built with ❤️ for football fans** ⚽
