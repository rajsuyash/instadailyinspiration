import os
import time
from modules.video_editor import create_reel
import config

def test_generation():
    # Ensure output dir exists
    if not os.path.exists(config.OUTPUT_DIR):
        os.makedirs(config.OUTPUT_DIR)
        
    # Create a dummy audio file using macOS 'say' command
    test_audio_path = os.path.join(config.TEMP_DIR, "test_audio.aiff")
    mp3_audio_path = os.path.join(config.TEMP_DIR, "test_audio.mp3")
    
    if not os.path.exists(config.TEMP_DIR):
        os.makedirs(config.TEMP_DIR)
    
    print("Generating test audio...")
    os.system(f'say "This is a test of the Instagram Automation Bot video assembly module." -o "{test_audio_path}"')
    
    # Convert AIFF (default mac 'say' output) to MP3 using ffmpeg (moviepy dependency)
    # Actually MoviePy handles AIFF fine typically, but let's be safe or just use the AIFF directly as input to moviepy
    
    print("Assembling video...")
    try:
        output = create_reel(test_audio_path, "Test Script: Instagram Automation")
        print(f"SUCCESS: Video generated at {output}")
    except Exception as e:
        print(f"FAILURE: {e}")

if __name__ == "__main__":
    test_generation()
