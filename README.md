# Video Search App

A web app that searches videos across YouTube, Vimeo, Dailymotion, and more using the Bing Video Search API.

## Features
- Search videos across multiple platforms
- Filter by sort order, duration, freshness, and resolution
- Save favorites (stored in browser)
- Click any video to open it on its platform

## Deploy to Render

### 1. Get a Bing API Key
1. Go to [portal.azure.com](https://portal.azure.com) and sign in (or create a free account)
2. Click **Create a resource** → search for **Bing Search v7**
3. Select the **Free tier** (1,000 calls/month at no cost)
4. After creation, go to **Keys and Endpoint** and copy **Key 1**

### 2. Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/video-search.git
git push -u origin main
```

### 3. Deploy on Render
1. Go to [dashboard.render.com](https://dashboard.render.com) and click **New → Web Service**
2. Connect your GitHub repo
3. Render will auto-detect the settings from `render.yaml`
4. Under **Environment Variables**, add:
   - Key: `BING_API_KEY`
   - Value: your Bing API key from Step 1
5. Click **Deploy**

Your app will be live at `https://video-search.onrender.com` (or similar).

## Run Locally

```bash
pip install -r requirements.txt
export BING_API_KEY=your_key_here
python app.py
```

Then open http://localhost:5000
