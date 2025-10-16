# 🌐 Deployment Guide - Equipment Disposition Analysis

## 🎯 Overview

This guide covers how to deploy your Streamlit app to the cloud so users can access it from anywhere without installing anything.

---

## ☁️ Option 1: Streamlit Cloud (FREE & Easiest)

### Prerequisites
- GitHub account (free)
- Your code in a GitHub repository

### Step-by-Step Deployment

#### 1. Push to GitHub

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Equipment Disposition Analysis Streamlit App"

# Add your GitHub repository
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Push to GitHub
git push -u origin main
```

#### 2. Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click **"New app"**
4. Fill in the details:
   - **Repository:** `YOUR_USERNAME/YOUR_REPO_NAME`
   - **Branch:** `main`
   - **Main file path:** `app.py`
5. Click **"Deploy!"**

#### 3. Your App is Live! 🎉

Your app will be available at:
```
https://YOUR_USERNAME-YOUR_REPO_NAME.streamlit.app
```

**Features:**
- ✅ Free hosting
- ✅ Automatic HTTPS
- ✅ Auto-deploys when you push to GitHub
- ✅ Built-in analytics
- ✅ Resource limits: 1GB RAM, 1 CPU core

### Adding Secrets (Optional - for Google API)

If you're using Google API:

1. In Streamlit Cloud dashboard, click your app
2. Go to **Settings** → **Secrets**
3. Add your secrets in TOML format:

```toml
GOOGLE_API_KEY = "your_google_api_key"
GOOGLE_CSE_ID = "your_custom_search_engine_id"
```

---

## 🐳 Option 2: Docker Deployment

### Create Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run the app
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build and Run

```bash
# Build the image
docker build -t equipment-disposition-app .

# Run the container
docker run -p 8501:8501 equipment-disposition-app
```

### Deploy to Docker Hub

```bash
# Tag the image
docker tag equipment-disposition-app YOUR_USERNAME/equipment-disposition-app:latest

# Push to Docker Hub
docker push YOUR_USERNAME/equipment-disposition-app:latest
```

---

## 🚀 Option 3: Heroku Deployment

### Prerequisites
- Heroku account (free tier available)
- Heroku CLI installed

### Setup Files

**1. Create `setup.sh`:**

```bash
mkdir -p ~/.streamlit/

echo "\
[server]\n\
headless = true\n\
port = \$PORT\n\
enableCORS = false\n\
\n\
" > ~/.streamlit/config.toml
```

**2. Create `Procfile`:**

```
web: sh setup.sh && streamlit run app.py
```

### Deploy

```bash
# Login to Heroku
heroku login

# Create a new app
heroku create your-app-name

# Set environment variables (if needed)
heroku config:set GOOGLE_API_KEY=your_key
heroku config:set GOOGLE_CSE_ID=your_id

# Push to Heroku
git push heroku main

# Open your app
heroku open
```

Your app will be at: `https://your-app-name.herokuapp.com`

---

## ☁️ Option 4: AWS Deployment

### Using AWS Elastic Beanstalk

**1. Install AWS CLI and EB CLI**

```bash
pip install awsebcli
```

**2. Initialize EB**

```bash
eb init -p python-3.11 equipment-disposition-app
```

**3. Create environment and deploy**

```bash
eb create equipment-disposition-env
eb deploy
```

**4. Open your app**

```bash
eb open
```

### Using AWS ECS (More scalable)

1. Create ECR repository
2. Push Docker image to ECR
3. Create ECS task definition
4. Create ECS service
5. Configure load balancer

---

## 🌊 Option 5: Azure Deployment

### Using Azure App Service

```bash
# Login to Azure
az login

# Create resource group
az group create --name equipment-disposition-rg --location eastus

# Create App Service plan
az appservice plan create --name equipment-disposition-plan \
  --resource-group equipment-disposition-rg --sku FREE

# Create web app
az webapp create --name equipment-disposition-app \
  --resource-group equipment-disposition-rg \
  --plan equipment-disposition-plan \
  --runtime "PYTHON:3.11"

# Deploy code
az webapp up --name equipment-disposition-app \
  --resource-group equipment-disposition-rg
```

---

## 🔧 Post-Deployment Configuration

### Custom Domain (Streamlit Cloud)

1. Go to app settings
2. Click **"Custom domain"**
3. Add your domain
4. Update DNS records

### SSL/HTTPS

- **Streamlit Cloud:** Automatic HTTPS ✅
- **Heroku:** Free automatic SSL ✅
- **AWS/Azure:** Configure through load balancer

### Environment Variables

**Streamlit Cloud:**
- Use Secrets management (see above)

**Heroku:**
```bash
heroku config:set VAR_NAME=value
```

**AWS:**
- Use Systems Manager Parameter Store
- Or environment variables in task definition

**Azure:**
- Use Application Settings in App Service

---

## 📊 Monitoring & Analytics

### Streamlit Cloud
- Built-in analytics dashboard
- View unique visitors, sessions, etc.

### Google Analytics (Optional)

Add to `app.py`:

```python
# Add Google Analytics tracking code
GA_TRACKING_ID = "UA-XXXXXXXXX-X"

st.markdown(f"""
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_TRACKING_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA_TRACKING_ID}');
</script>
""", unsafe_allow_html=True)
```

---

## 🔐 Security Best Practices

1. **Never commit `.env` files** - Added to `.gitignore` ✅
2. **Use secrets management** for API keys
3. **Enable HTTPS** (automatic on Streamlit Cloud)
4. **Limit file upload size** (configured in `config.toml`)
5. **Sanitize user inputs** (handled in app.py)
6. **Regular updates** - Keep dependencies updated

---

## 💰 Cost Comparison

| Platform | Free Tier | Paid Plans | Best For |
|----------|-----------|------------|----------|
| **Streamlit Cloud** | ✅ 1 app | $20/mo for more apps | Quick deployment |
| **Heroku** | ✅ Limited hours | From $7/mo | Simple apps |
| **AWS** | ✅ 12 months | Pay-as-you-go | Scalability |
| **Azure** | ✅ $200 credit | Pay-as-you-go | Enterprise |
| **Docker + VPS** | From $5/mo | From $5/mo | Full control |

---

## 🎯 Recommended Deployment Path

### For Testing/Demo
➡️ **Streamlit Cloud** (Free, 5 minutes setup)

### For Production
➡️ **AWS/Azure** (Scalable, enterprise-ready)

### For Full Control
➡️ **Docker + VPS** (Complete control, cost-effective)

---

## 🆘 Troubleshooting

### App Won't Start
- Check `requirements.txt` is complete
- Verify Python version compatibility
- Check deployment logs

### Memory Issues
- Reduce file upload size limit
- Optimize data processing
- Upgrade to paid tier

### Slow Performance
- Enable caching in Streamlit
- Optimize data loading
- Use CDN for static assets

---

## 📞 Support Resources

- [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-cloud)
- [Heroku Python Guide](https://devcenter.heroku.com/articles/getting-started-with-python)
- [AWS Elastic Beanstalk](https://docs.aws.amazon.com/elasticbeanstalk/)
- [Azure App Service](https://docs.microsoft.com/en-us/azure/app-service/)

---

## ✅ Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] `requirements.txt` is complete
- [ ] `.gitignore` configured
- [ ] Secrets/API keys configured (if needed)
- [ ] Deployment platform chosen
- [ ] App deployed and tested
- [ ] Custom domain configured (optional)
- [ ] Analytics set up (optional)
- [ ] Documentation updated with live URL

---

🎉 **Your app is ready to share with the world!**

