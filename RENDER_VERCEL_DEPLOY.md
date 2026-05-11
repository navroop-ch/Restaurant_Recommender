# Restaurant Recommender System - Render + Vercel Deployment Guide

This guide deploys the Restaurant Recommender System using:
- **Render**: For backend APIs (Phase 2 & Phase 3)
- **Vercel**: For frontend (Next.js)

## 🏗️ Architecture Overview

```
Frontend (Vercel) → Phase 2 API (Render) → Phase 3 API (Render)
     ↓                    ↓                       ↓
  Next.js           Filtering Service        LLM Orchestration
```

## 🚀 Deployment Steps (20 minutes)

### Step 1: Prepare Repository (5 minutes)

Ensure your code is pushed to GitHub with latest changes.

```bash
git add .
git commit -m "Ready for Render + Vercel deployment"
git push origin main
```

### Step 2: Deploy Frontend to Vercel (5 minutes)

1. Go to [vercel.com](https://vercel.com)
2. Click "New Project"
3. Import your GitHub repository
4. **Root Directory**: `phase2_filtering_service/frontend`
5. Click "Deploy"

**Environment Variables in Vercel:**
- Go to Project → Settings → Environment Variables
- Add: `NEXT_PUBLIC_API_BASE_URL` = `https://your-phase2-api.onrender.com`

### Step 3: Deploy Phase 2 API to Render (5 minutes)

1. Go to [render.com](https://render.com)
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. **Name**: `phase2-filtering-api`
5. **Root Directory**: `phase2_filtering_service`
6. **Runtime**: `Python 3`
7. **Build Command**: `pip install -r requirements.txt`
8. **Start Command**: `uvicorn src.phase2_filtering_service.app:app --host 0.0.0.0 --port $PORT`

**Environment Variables:**
- `PHASE2_DATA_PATH`: `data/processed/zomato_processed_latest.parquet`
- `PYTHON_VERSION`: `3.11.0`

### Step 4: Deploy Phase 3 API to Render (5 minutes)

1. In Render, click "New +" → "Web Service"
2. Connect same GitHub repository
3. **Name**: `phase3-llm-api`
4. **Root Directory**: `phase3_llm_orchestration`
5. **Runtime**: `Python 3`
6. **Build Command**: `pip install -r requirements.txt`
7. **Start Command**: `uvicorn src.phase3_llm_orchestration.app:app --host 0.0.0.0 --port $PORT`

**Environment Variables:**
- `OPENAI_API_KEY`: `your-openai-api-key`
- `PHASE2_API_URL`: `https://your-phase2-api.onrender.com`
- `PYTHON_VERSION`: `3.11.0`

---

## 📋 Configuration Files

### Render Configuration Files

Create `render.yaml` for each service:

#### Phase 2: `phase2_filtering_service/render.yaml`
```yaml
services:
  - type: web
    name: phase2-filtering-api
    runtime: python
    plan: free
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn src.phase2_filtering_service.app:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: PHASE2_DATA_PATH
        value: data/processed/zomato_processed_latest.parquet
      - key: PYTHON_VERSION
        value: 3.11.0
```

#### Phase 3: `phase3_llm_orchestration/render.yaml`
```yaml
services:
  - type: web
    name: phase3-llm-api
    runtime: python
    plan: free
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn src.phase3_llm_orchestration.app:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: OPENAI_API_KEY
        sync: false
      - key: PHASE2_API_URL
        value: https://your-phase2-api.onrender.com
      - key: PYTHON_VERSION
        value: 3.11.0
```

### Vercel Configuration

Update `phase2_filtering_service/frontend/.env`:
```env
NEXT_PUBLIC_API_BASE_URL=https://your-phase2-api.onrender.com
NEXT_PUBLIC_RECOMMEND_PATH=/shortlist
```

---

## 🔧 Production Configuration

### CORS Updates

Update both backend services to allow your Vercel domain:

#### Phase 2: `phase2_filtering_service/src/phase2_filtering_service/app.py`
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-app.vercel.app",
        "https://your-app.onrender.com"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

#### Phase 3: `phase3_llm_orchestration/src/phase3_llm_orchestration/app.py`
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-app.vercel.app",
        "https://your-app.onrender.com"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

---

## 📊 Free Tier Limits

| Platform | Free Tier | What You Get |
|----------|-----------|--------------|
| Vercel | Forever | 100GB bandwidth, SSL, CI/CD |
| Render | 750 hours/month | 2 services, databases, storage |

---

## 🔄 Testing Your Deployment

### 1. Test Individual Services
```bash
# Frontend
curl https://your-app.vercel.app

# Phase 2 API
curl https://your-phase2-api.onrender.com/health

# Phase 3 API  
curl https://your-phase3-llm-api.onrender.com/health
```

### 2. Test Full Flow
1. Visit your Vercel frontend URL
2. Fill recommendation form
3. Submit and check results
4. Check browser console for errors

---

## 🚨 Troubleshooting

### Common Issues

**1. CORS Errors**
- Update CORS origins in both backend services
- Restart services after CORS changes

**2. Environment Variables Not Working**
- Check Render dashboard for exact variable names
- Ensure sensitive keys are marked as "sync: false"

**3. Build Failures**
- Verify requirements.txt paths
- Check Python version compatibility

**4. Data File Not Found**
- Ensure parquet file is included in repository
- Check PHASE2_DATA_PATH environment variable

**5. Port Issues**
- Render automatically provides PORT environment variable
- Use `$PORT` in start command

---

## 📱 Expected URLs After Deployment

```
Frontend:        https://restaurant-recommender.vercel.app
Phase 2 API:      https://phase2-filtering-api.onrender.com
Phase 3 API:      https://phase3-llm-api.onrender.com
```

---

## 🎯 Next Steps After Deployment

1. **Set up custom domains** (optional)
2. **Add monitoring** (UptimeRobot - free)
3. **Set up alerts** for API usage
4. **Create CI/CD pipeline** (GitHub Actions)

---

## 💡 Pro Tips

1. **Use Render's preview environments** for testing
2. **Set up Vercel Analytics** for frontend insights
3. **Monitor free tier usage** to avoid suspensions
4. **Use Render's auto-deploy** for automatic updates
5. **Set up health checks** for automatic restarts

---

## 🆘 Support

- **Vercel Docs**: https://vercel.com/docs
- **Render Docs**: https://render.com/docs
- **GitHub Issues**: Check repository issues page

---

**🎉 Your Restaurant Recommender System is now live on Render + Vercel!**

This deployment provides excellent free tier limits and professional reliability for your application.
