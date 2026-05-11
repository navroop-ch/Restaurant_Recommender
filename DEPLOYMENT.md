# Restaurant Recommender System - Free Deployment Guide

This guide will help you deploy the complete Restaurant Recommender System using free hosting platforms.

## 🏗️ Architecture Overview

The system consists of:
- **Frontend**: Next.js application (React)
- **Phase 2 API**: FastAPI filtering service
- **Phase 3 API**: FastAPI LLM orchestration service
- **Data**: Processed restaurant dataset (Parquet file)

## 🆓 Free Hosting Platforms

### Frontend
- **Vercel** (Recommended): Free Next.js hosting with automatic deployments
- **Netlify**: Alternative static site hosting

### Backend APIs
- **Railway**: Free tier for Python APIs (500 hours/month)
- **Render**: Free tier for web services (750 hours/month)
- **Fly.io**: Free shared CPU hours

### Data Storage
- **GitHub**: Store processed data files
- **Cloudflare R2**: Free object storage (10GB/month)
- **Supabase Storage**: Free database/storage

## 📋 Deployment Steps

### Step 1: Prepare for Production

#### 1.1 Update CORS Configuration
```python
# In both backend apps, update CORS origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-frontend-domain.vercel.app",
        "https://your-frontend-domain.netlify.app"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

#### 1.2 Create Production Environment Files
```bash
# Frontend: .env.production
NEXT_PUBLIC_API_BASE_URL=https://your-phase2-api.railway.app
NEXT_PUBLIC_RECOMMEND_PATH=/shortlist
```

#### 1.3 Add Requirements Files
```python
# requirements.txt for each backend service
fastapi==0.136.0
uvicorn==0.44.0
pandas==3.0.2
pyarrow==23.0.1
pydantic==2.13.2
openai==2.36.0
python-dotenv==1.2.2
```

### Step 2: Deploy Frontend on Vercel

#### 2.1 Install Vercel CLI
```bash
npm i -g vercel
```

#### 2.2 Deploy Frontend
```bash
cd phase2_filtering_service/frontend
vercel --prod
```

#### 2.3 Configure Environment Variables in Vercel Dashboard
- Go to Vercel dashboard → Project Settings → Environment Variables
- Add: `NEXT_PUBLIC_API_BASE_URL` = `https://your-phase2-api.railway.app`

### Step 3: Deploy Phase 2 API on Railway

#### 3.1 Create Railway Account
- Sign up at [railway.app](https://railway.app)
- Connect your GitHub account

#### 3.2 Create Dockerfile for Phase 2
```dockerfile
# phase2_filtering_service/Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Create data directory and copy processed data
RUN mkdir -p data/processed
COPY ../phase1_data_pipeline/data/processed/zomato_processed_latest.parquet data/processed/

EXPOSE 8000

CMD ["uvicorn", "src.phase2_filtering_service.app:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 3.3 Deploy to Railway
```bash
cd phase2_filtering_service
railway login
railway init
railway up
```

### Step 4: Deploy Phase 3 API on Railway

#### 4.1 Create Dockerfile for Phase 3
```dockerfile
# phase3_llm_orchestration/Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.phase3_llm_orchestration.app:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 4.2 Set Environment Variables
- `OPENAI_API_KEY`: Your OpenAI API key
- `PHASE2_API_URL`: URL of Phase 2 API

#### 4.3 Deploy to Railway
```bash
cd phase3_llm_orchestration
railway init
railway up
```

### Step 5: Handle Data Storage

#### Option A: GitHub (Simplest)
1. Upload processed data to GitHub Releases
2. Download at startup

#### Option B: Cloudflare R2 (Recommended)
1. Create R2 bucket
2. Upload processed parquet file
3. Generate presigned URL or use R2 API

#### Option C: Supabase Storage
1. Create Supabase project
2. Upload file to storage
3. Use Supabase client to download

### Step 6: Update API URLs

After deployment, update all references:
1. Frontend environment variables
2. CORS configuration in backends
3. Phase 3 API to call Phase 2 API

## 🔧 Configuration Files

### Railway Configuration (railway.toml)
```toml
[build]
builder = "nixpacks"

[deploy]
startCommand = "uvicorn src.phase2_filtering_service.app:app --host 0.0.0.0 --port $PORT"
healthcheckPath = "/health"
healthcheckTimeout = 100
restartPolicyType = "on_failure"
```

### Vercel Configuration (vercel.json)
```json
{
  "buildCommand": "cd frontend && npm run build",
  "outputDirectory": "frontend/.next",
  "installCommand": "cd frontend && npm install",
  "framework": "nextjs"
}
```

## 🚀 Alternative Deployment Options

### Render.com
1. Create `render.yaml` configuration
2. Connect GitHub repository
3. Deploy as web services

### Fly.io
1. Install Fly CLI
2. Create `fly.toml` configuration
3. Deploy using `fly deploy`

### Docker + Free VPS
1. Use Oracle Cloud Free Tier
2. Run Docker containers
3. Use Nginx as reverse proxy

## 📊 Monitoring and Logs

### Free Monitoring Tools
- **Railway**: Built-in logs and metrics
- **Vercel**: Analytics and error tracking
- **UptimeRobot**: Free uptime monitoring
- **Logtail**: Free log management

## 🔒 Security Considerations

1. **API Keys**: Store in environment variables, never in code
2. **Rate Limiting**: Implement in production APIs
3. **HTTPS**: All platforms provide free SSL certificates
4. **CORS**: Restrict to specific domains in production

## 💰 Cost Optimization

### Free Tier Limits
- **Vercel**: 100GB bandwidth/month
- **Railway**: 500 hours/month (resets monthly)
- **Render**: 750 hours/month
- **Cloudflare R2**: 10GB storage + 10M downloads/month

### Tips to Stay Free
1. Implement caching to reduce API calls
2. Optimize data file size
3. Use CDN for static assets
4. Monitor usage to avoid overages

## 🔄 CI/CD Pipeline

### GitHub Actions (Free)
```yaml
name: Deploy
on:
  push:
    branches: [main]

jobs:
  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
```

## 🐛 Troubleshooting

### Common Issues
1. **CORS Errors**: Update allowed origins
2. **Environment Variables**: Check platform-specific naming
3. **Data Loading**: Ensure file paths are correct
4. **Port Issues**: Use platform-provided PORT environment variable

### Debugging Tips
1. Check platform logs
2. Test APIs locally first
3. Use curl to test endpoints
4. Monitor free tier usage

## 📝 Maintenance

### Regular Tasks
1. Update dependencies
2. Monitor free tier usage
3. Backup data
4. Renew free tiers (if required)

### Scaling Considerations
1. When to upgrade to paid plans
2. Database migration strategies
3. Performance optimization

---

This deployment guide provides multiple options for free hosting. Choose the combination that works best for your needs. The Railway + Vercel combination is recommended for ease of use and good free tier limits.
