# 🚀 Deployment Guide

## Prerequisites

- GitHub account
- Netlify account (free)
- football-data.org API key (free)

## Step-by-Step Deployment

### 1. Get API Key

1. Visit https://www.football-data.org/client/register
2. Sign up for free tier
3. Verify your email
4. Copy your API key

### 2. Push to GitHub

```bash
git add .
git commit -m "Complete LaLiga Analytics Platform"
git push -u origin claude/complete-roadmap-implementation-011CUsciXJFnKWrqD5g9LmS3
```

### 3. Deploy to Netlify

#### Option A: Netlify CLI (Fastest)

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Login to Netlify
netlify login

# Initialize and deploy
netlify init

# Follow prompts:
# - Create & configure a new site
# - Choose your team
# - Site name: laliga-analytics (or your choice)
# - Build command: (leave default, uses netlify.toml)
# - Publish directory: (leave default)

# Set environment variables
netlify env:set FOOTBALL_DATA_API_KEY your_api_key_here

# Deploy
netlify deploy --prod
```

#### Option B: Netlify Dashboard

1. **Connect Repository**
   - Go to https://app.netlify.com
   - Click "Add new site" → "Import an existing project"
   - Connect to GitHub
   - Select your repository

2. **Configure Build Settings**
   - Netlify auto-detects `netlify.toml`
   - Build command: (auto-filled from netlify.toml)
   - Publish directory: `frontend/build`
   - Click "Show advanced" → "New variable"

3. **Add Environment Variables**
   - `FOOTBALL_DATA_API_KEY`: Your API key
   - `HUGGINGFACE_API_KEY`: (Optional) Your HF key

4. **Deploy**
   - Click "Deploy site"
   - Wait for build to complete (5-10 minutes)
   - Your site will be live!

### 4. Custom Domain (Optional)

1. In Netlify dashboard, go to "Domain settings"
2. Click "Add custom domain"
3. Follow DNS configuration instructions

## Environment Variables

### Required
- `FOOTBALL_DATA_API_KEY` - Get from football-data.org

### Optional
- `HUGGINGFACE_API_KEY` - For enhanced AI features
- `VITE_API_URL` - Only needed for custom backend URL

## Troubleshooting

### Build Fails
- Check Node.js version (requires 20+)
- Check Python version (requires 3.11+)
- Verify all dependencies in package.json
- Check Netlify build logs

### API Not Working
- Verify `FOOTBALL_DATA_API_KEY` is set correctly
- Check API rate limits (free tier: 10 calls/min)
- Check network tab for API errors

### Frontend Issues
- Clear browser cache
- Check console for errors
- Verify API endpoint configuration

## Performance Tips

1. **Enable Netlify Analytics** (paid)
   - Track real-time visitors
   - Monitor performance

2. **Asset Optimization**
   - Images are already optimized
   - Lazy loading implemented
   - Code splitting enabled

3. **Caching**
   - Backend responses cached
   - Static assets cached by CDN

## Monitoring

### Netlify Dashboard
- Build history
- Deploy logs
- Function logs
- Analytics

### API Monitoring
- Check `/api/v1/health` endpoint
- Monitor function execution time
- Track API rate limits

## Costs

**Total Cost: $0/month** 🎉

- Netlify Free Tier:
  - ✅ 100 GB bandwidth
  - ✅ 300 build minutes
  - ✅ Serverless functions (125k requests)
  - ✅ Continuous deployment

- football-data.org Free Tier:
  - ✅ 10 requests per minute
  - ✅ LaLiga coverage
  - ✅ All features

## Scaling

If you exceed free limits:

1. **Netlify Pro** ($19/month)
   - Unlimited builds
   - More bandwidth
   - Better analytics

2. **football-data.org Paid** (€20-70/month)
   - Higher rate limits
   - More data
   - Additional leagues

## Security

- ✅ API keys in environment variables
- ✅ HTTPS enforced
- ✅ CORS configured
- ✅ Security headers set
- ✅ No sensitive data in code

## Continuous Deployment

Every push to your branch automatically:
1. Triggers Netlify build
2. Runs tests
3. Builds frontend & backend
4. Deploys to production
5. Invalidates CDN cache

## Rollback

If something goes wrong:
```bash
# Via CLI
netlify rollback

# Or via dashboard:
# Deploys → Previous deploy → "Publish deploy"
```

## Support

- Netlify Docs: https://docs.netlify.com
- football-data.org Docs: https://www.football-data.org/documentation
- Open an issue: https://github.com/ayaan-cs/LaLigaTL/issues

---

🎉 **Your LaLiga Analytics Platform is now LIVE!**
