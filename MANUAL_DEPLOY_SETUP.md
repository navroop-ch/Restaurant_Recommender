# Manual Deployment Setup - Render + Vercel

Due to large data files in git history, we'll deploy manually using the configuration files already created.

## 🚀 Quick Manual Deployment (15 minutes)

### Step 1: Deploy Frontend to Vercel

1. **Go to [vercel.com](https://vercel.com)**
2. **Click "New Project"**
3. **Import your GitHub repository** (`navroop-ch/Restaurant_Recommender`)
4. **Root Directory**: `phase2_filtering_service/frontend`
5. **Framework**: Next.js (should auto-detect)
6. **Click "Deploy"**

**Environment Variables in Vercel:**
- Go to Project → Settings → Environment Variables
- Add: `NEXT_PUBLIC_API_BASE_URL` = `https://your-phase2-api.onrender.com`

### Step 2: Deploy Phase 2 API to Render

1. **Go to [render.com](https://render.com)**
2. **Click "New +" → "Web Service"**
3. **Connect GitHub** → Select your repository
4. **Service Settings**:
   - **Name**: `phase2-filtering-api`
   - **Root Directory**: `phase2_filtering_service`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn src.phase2_filtering_service.app:app --host 0.0.0.0 --port $PORT`

5. **Environment Variables**:
   - `PHASE2_DATA_PATH`: `data/processed/zomato_processed_latest.parquet`
   - `PYTHON_VERSION`: `3.11.0`

6. **Click "Create Web Service"**

### Step 3: Deploy Phase 3 API to Render

1. **In Render, click "New +" → "Web Service"**
2. **Select same GitHub repository**
3. **Service Settings**:
   - **Name**: `phase3-llm-api`
   - **Root Directory**: `phase3_llm_orchestration`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn src.phase3_llm_orchestration.app:app --host 0.0.0.0 --port $PORT`

4. **Environment Variables**:
   - `OPENAI_API_KEY`: `your-openai-api-key`
   - `PHASE2_API_URL`: `https://phase2-filtering-api.onrender.com`
   - `PYTHON_VERSION`: `3.11.0`

5. **Click "Create Web Service"**

### Step 4: Update CORS Configuration

After deployment, you'll need to update CORS in both backend services:

#### For Phase 2 API:
1. In Render dashboard → Phase 2 service → Files
2. Edit: `src/phase2_filtering_service/app.py`
3. Update CORS origins:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-frontend-domain.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

#### For Phase 3 API:
1. In Render dashboard → Phase 3 service → Files
2. Edit: `src/phase3_llm_orchestration/app.py`
3. Update CORS origins with your Vercel domain

### Step 5: Update Frontend Environment

1. **In Vercel dashboard** → Your project → Settings → Environment Variables
2. **Update**: `NEXT_PUBLIC_API_BASE_URL` = `https://phase2-filtering-api.onrender.com`
3. **Redeploy** the frontend

---

## 📋 Data File Setup

Since the large data files aren't in git, you'll need to add them to Render:

### Option 1: GitHub Releases (Recommended)
1. **Create GitHub Release**:
   - Go to your repository → Releases → "Create a new release"
   - Upload your `zomato_processed_latest.parquet` file
   - Get the download URL

2. **Update Phase 2 Environment**:
   - In Render → Phase 2 service → Environment
   - Add: `DATA_DOWNLOAD_URL` = `your-github-release-url`
   - Update the app to download data on startup

### Option 2: Direct Upload
1. **In Render dashboard** → Phase 2 service → Shell
2. **Upload the parquet file** to the container
3. **Set correct path** in environment variables

---

## 🎯 Expected URLs After Deployment

```
Frontend:        https://your-app-name.vercel.app
Phase 2 API:      https://phase2-filtering-api.onrender.com
Phase 3 API:      https://phase3-llm-api.onrender.com
```

---

## 🔧 Testing Your Deployment

### 1. Test Individual Services
```bash
# Frontend
curl https://your-app-name.vercel.app

# Phase 2 API
curl https://phase2-filtering-api.onrender.com/health

# Phase 3 API  
curl https://phase3-llm-api.onrender.com/health
```

### 2. Test Full Flow
1. Visit your Vercel frontend URL
2. Fill recommendation form with sample data:
   - Location: "Bengaluru / Indiranagar"
   - Budget: "medium"
   - Cuisines: ["Italian", "Cafe"]
   - Rating: 4.0
3. Submit and check results

---

## 🚨 Troubleshooting

### Common Issues

**1. CORS Errors**
- Wait for services to fully restart after CORS changes
- Check exact domain names (no trailing slashes)

**2. Data File Not Found**
- Verify data file is accessible
- Check PHASE2_DATA_PATH environment variable
- Look at Render logs for specific errors

**3. Environment Variables Not Working**
- Check Render dashboard for exact variable names
- Restart services after adding variables
- Ensure OPENAI_API_KEY is valid

**4. Build Failures**
- Check Render logs for specific error messages
- Verify requirements.txt is correct
- Ensure Python version compatibility

---

## 💡 Pro Tips

1. **Use Render's logs** to debug issues
2. **Set up health checks** for automatic restarts
3. **Monitor free tier usage** to avoid suspensions
4. **Use custom domains** for professional appearance
5. **Set up monitoring** with UptimeRobot (free)

---

## 🎉 Success!

Once all services are deployed and CORS is configured, your Restaurant Recommender System will be fully functional on Render + Vercel!

The manual approach gives you more control and avoids git size issues while still providing a professional deployment setup.
