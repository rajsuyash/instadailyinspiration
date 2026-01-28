import os
import config
from modules import research, audio_gen, video_editor, instagram_client
import time

def main():
    print("=== Instagram Automation Bot Started ===")
    
    # 1. Research / Content Gen
    print("\n1. Generating Content Script...")
    script_text = research.get_viral_script(config.DEFAULT_NICHE)
    print(f"Script: {script_text}")
    
    # 2. Audio Gen
    print("\n2. Generating Audio...")
    audio_filename = f"audio_{int(time.time())}.mp3" 
    # Use .aiff if on mac system tts and ffmpeg issues, but mp3 is standard container
    audio_path = os.path.join(config.TEMP_DIR, audio_filename)
    
    if not os.path.exists(config.TEMP_DIR):
        os.makedirs(config.TEMP_DIR)
        
    audio_path = audio_gen.generate_audio(script_text, audio_path)
    
    # 3. Video Assembly
    print("\n3. Assembling Video...")
    video_filename = f"reel_{int(time.time())}.mp4"
    if not os.path.exists(config.OUTPUT_DIR):
        os.makedirs(config.OUTPUT_DIR)
        
    try:
        final_video_path = video_editor.create_reel(audio_path, script_text, video_filename)
        print(f"\nSUCCESS: Reel created at: {final_video_path}")
    except Exception as e:
        print(f"\nERROR during video assembly: {e}")
        return

    # 4. Instagram Post
    print("\n4. Posting to Instagram...")
    if config.INSTAGRAM_ACCESS_TOKEN:
        caption = f"{script_text}\n\n#LordKrishna #Motivation #Spirituality #HareKrishna"
        
        # Verify video exists
        if os.path.exists(final_video_path):
             media_id = instagram_client.upload_reel(final_video_path, caption)
             if media_id:
                 print(f"Video Published Successfully! Media ID: {media_id}")
             else:
                 print("Failed to publish video.")
        else:
             print("Error: Video file not found for upload.")
    else:
        print("Instagram keys missing. Skipping upload.")
        
    print("\n=== Workflow Completed ===")

if __name__ == "__main__":
    main()
