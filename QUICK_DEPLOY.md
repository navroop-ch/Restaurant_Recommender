# Quick Deployment Guide - Restaurant Recommender System

## 🚀 Fastest Way to Deploy (15 minutes)

This guide gets your application live using free platforms in the shortest time possible.

### Prerequisites
- GitHub account
- Vercel account (free)
- Railway account (free)

---

## Step 1: Push to GitHub (5 minutes)

```bash
# If not already done
git add .
git commit -m "Ready for deployment"
git push origin main
```

---

## Step 2: Deploy Frontend to Vercel (2 minutes)

1. Go to [vercel.com](https://vercel.com)
2. Click "New Project"
3. Import your GitHub repository
4. Select: `phase2_filtering_service/frontend`
5. Click "Deploy"

**Environment Variables:**
- In Vercel dashboard → Project → Settings → Environment Variables
- Add: `NEXT_PUBLIC_API_BASE_URL` (will fill in Step 3)

---

## Step 3: Deploy Phase 2 API to Railway (5 minutes)

1. Go to [railway.app](https://railway.app)
2. Click "New Project"
3. Connect GitHub
4. Select repository
5. Set root directory: `phase2_filtering_service`
6. Add environment variable: `PHASE2_DATA_PATH` = `data/processed/zomato_processed_latest.parquet`
7. Click "Deploy"

**Get your API URL:** After deployment, click on your project → Settings → Domains

---

## Step 4: Deploy Phase 3 API to Railway (3 minutes)

1. In Railway, click "New Project"
2. Select same repository
3. Set root directory: `phase3_llm_orchestration`
4. Add environment variables:
   - `OPENAI_API_KEY` = (your OpenAI API key)
   - `PHASE2_API_URL` = (your Phase 2 Railway URL from Step 3)
5. Click "Deploy"

---

## Step 5: Update Environment Variables (2 minutes)

### In Vercel Dashboard:
1. Go to your frontend project
2. Settings → Environment Variables
3. Add: `NEXT_PUBLIC_API_BASE_URL` = `https://your-phase2-api.railway.app`

### Update CORS in Railway:
1. Phase 2 project → Settings → Variables
2. Add: `FRONTEND_URL` = `https://your-frontend.vercel.app`
3. Phase 3 project → Settings → Variables  
4. Add: `FRONTEND_URL` = `https://your-frontend.vercel.app`

---

## Step 6: Test Everything (2 minutes)

1. **Frontend**: Visit your Vercel URL
2. **Phase 2 Health**: `https://your-phase2-api.railway.app/health`
3. **Phase 3 Health**: `https://your-phase3-api.railway.app/health`
4. **Test API**: Try the recommendation form

---

## 🎯 Expected URLs After Deployment

```
Frontend:     https://restaurant-recommender.vercel.app
Phase 2 API:  https://phase2-filtering-api.railway.app
Phase 3 API:  https://phase3-llm-api.railway.app
```

---

## 🔧 If Something Goes Wrong

### Common Issues:

**1. CORS Errors**
```python
# In both backend apps, update app.py:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend.vercel.app"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

**2. Data File Not Found**
- Make sure `zomato_processed_latest.parquet` is in the repository
- Or upload to GitHub Releases and download at startup

**3. Environment Variables Not Working**
- Check Railway/Vercel dashboards
- Restart services after adding variables
- Use exact variable names (case-sensitive)

**4. OpenAI API Key Issues**
- Verify key is valid and has credits
- Check Phase 3 logs in Railway dashboard
- Make sure key is set in Railway environment variables

---

## 📊 Free Tier Limits (What You Get)

| Platform | Free Tier | What's Included |
|----------|-----------|-----------------|
| Vercel | Forever | 100GB bandwidth, SSL, CI/CD |
| Railway | 500 hrs/month | 2 services, databases, storage |
| OpenAI | Pay-as-you-go | $5 free credit for new users |

---

## 🔄 Next Steps After Deployment

1. **Set up custom domain** (optional)
2. **Add monitoring** (UptimeRobot - free)
3. **Set up alerts** for API usage
4. **Create CI/CD** pipeline (GitHub Actions)

---

## 🆘 Need Help?

- **Vercel Docs**: https://vercel.com/docs
- **Railway Docs**: https://docs.railway.app
- **GitHub Issues**: Check repository issues page
- **Community**: Discord/Reddit for platform-specific help

---

**🎉 Congratulations! Your Restaurant Recommender System is now live!**

The entire deployment should take less than 15 minutes if everything goes smoothly.
