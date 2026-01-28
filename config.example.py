import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# --- API KEYS ---
# Values should be set via Environment Variables in production
INSTAGRAM_ACCESS_TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN", "")
INSTAGRAM_PAGE_ID = os.getenv("INSTAGRAM_PAGE_ID", "")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# --- PATHS ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
BACKGROUND_VIDEOS_DIR = os.path.join(ASSETS_DIR, "background_videos")
TEMP_DIR = os.path.join(ASSETS_DIR, "temp")
OUTPUT_DIR = os.path.join(ASSETS_DIR, "output")

# --- SETTINGS ---
VIDEO_WIDTH = 1080
VIDEO_HEIGHT = 1920
VIDEO_FPS = 30
MAX_DURATION_SECONDS = 60
MIN_DURATION_SECONDS = 15

# --- CONTENT ---
DEFAULT_NICHE = "Motivational Quotes by Lord Krishna (Hindu Mythology) - Inspirational and Hopeful"
