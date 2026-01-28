# Deployment Guide: Running 24/7

To run this bot **automatically even when your computer is off**, you must host it on a Cloud Server.
We have prepared a `Dockerfile` so this project is ready for almost any platform.

## Recommended Cloud Platforms

### 1. Render (Easiest & Free/Cheap)
1.  Push your code to a **GitHub Repository**.
2.  Go to [Render.com](https://render.com).
3.  Click **New +** -> **Background Worker**.
    *   *Note: Choose "Background Worker", NOT "Web Service".*
4.  Connect your GitHub repo.
5.  **Build Command**: `pip install -r requirements.txt`
6.  **Start Command**: `python scheduler.py`
7.  **Environment Variables**:
    *   Add your Keys here (Render keeps them safe).
    *   `INSTAGRAM_ACCESS_TOKEN`
    *   `INSTAGRAM_PAGE_ID`
    *   `ELEVENLABS_API_KEY`

### 2. Railway.app
1.  Push code to GitHub.
2.  Go to [Railway.app](https://railway.app).
3.  "New Project" -> Deploy from GitHub.
4.  Railway will verify the `Dockerfile` and build it automatically.
5.  Go to "Variables" to paste your API Keys.

### 3. VPS (DigitalOcean / AWS)
1.  Rent a server (Ubuntu).
2.  Install Docker.
3.  Run:
    ```bash
    docker build -t insta-bot .
    docker run -d --restart always insta-bot
    ```

## Notes
-   **Config**: I have updated `config.py` to automatically read from Environment Variables (`os.getenv()`) so it works seamlessly on the cloud.
-   **Cost**: "Background Workers" usually cost ~$5-7/month on platforms like Render or Railway. This is the cost of running a computer 24/7.
