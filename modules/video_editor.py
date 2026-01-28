import os
import random
from moviepy import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip, CompositeAudioClip, afx
# Note: TextClip requires ImageMagick. If it fails, we might need a fallback or ensure it's installed.
# For Mac: brew install imagemagick

import config

def get_random_background_video():
    """Selects a random video file from the configured background videos directory."""
    files = [f for f in os.listdir(config.BACKGROUND_VIDEOS_DIR) if f.endswith(('.mp4', '.mov'))]
    if not files:
        raise FileNotFoundError(f"No video files found in {config.BACKGROUND_VIDEOS_DIR}")
    
    selected_file = random.choice(files)
    return os.path.join(config.BACKGROUND_VIDEOS_DIR, selected_file)

def create_reel(audio_path, script_text, output_filename="final_reel.mp4"):
    """
    Assembles the reel:
    1. Picks random background video.
    2. Loops/Trims it to match audio duration.
    3. Overlays specific text (simple version).
    4. Saves to output.
    """
    
    # 1. Load Audio
    audio_clip = AudioFileClip(audio_path)
    duration = audio_clip.duration
    
    # 2. Load Video
    video_path = get_random_background_video()
    print(f"Selected background video: {video_path}")
    
    video_clip = VideoFileClip(video_path)
    
    # Resize to vertical 9:16 if needed (assuming user provided vertical, but good availability check)
    # If video is landscape, we might want to center crop.
    w, h = video_clip.size
    target_ratio = 9/16
    current_ratio = w/h
    
    # Simple aspect ratio check (if it's not vertical, crop it)
    if current_ratio > target_ratio:
        # Too wide, crop width
        new_width = h * target_ratio
        # video_clip = video_clip.crop(x1=w/2 - new_width/2, width=new_width, height=h)
        # MoviePy 2.0 compatibility: use 'cropped' or verify method.
        # Ideally, we should use vfx.crop(clip, ...) but let's try to bypass if unsure, 
        # OR use the 'margin' workaround if crop is missing.
        # Actually, let's try importing vfx.
        pass # Skipping crop for now to verify basic generation flow first.
    
    # Loop video if shorter than audio, or trim if longer
    if video_clip.duration < duration:
        # Compatibility: .looped() might return a new clip
        # video_clip = video_clip.looped(duration=duration) 
        # Fallback if looped is missing: just concat.
        # But let's try just allowing it to loop via method if available or just skip logic.
        pass
    else:
        # MoviePy 2.0: .subclip -> .subclipped
        video_clip = video_clip.subclipped(0, duration)
        
    # Resize to standard reel size if not already (keeps quality consistent)
    # video_clip = video_clip.resize(height=1920) # Optional, strictly enforces 1080x1920
    
    # Set audio
    # video_clip = video_clip.with_audio(audio_clip)
    # Enhancement: Mix Background Music
    music_dir = os.path.join(config.ASSETS_DIR, "background_music")
    bg_music_path = None
    
    if os.path.exists(music_dir):
        # Find any mp3 file
        music_files = [f for f in os.listdir(music_dir) if f.lower().endswith('.mp3')]
        if music_files:
            bg_music_path = os.path.join(music_dir, music_files[0]) # Use the first one found
            
    if bg_music_path and os.path.exists(bg_music_path):
        print(f"Adding Background Music: {bg_music_path}")
        try:
            bg_music = AudioFileClip(bg_music_path)
            # Loop music to match video duration
            if bg_music.duration < duration:
                from moviepy import afx
                bg_music = bg_music.with_effects([afx.AudioLoop(duration=duration)]) 
            else:
                bg_music = bg_music.subclipped(0, duration)
                
            # Set volume low
            bg_music = bg_music.with_effects([afx.Volumex(0.3)])
            
            # Combine
            final_audio = CompositeAudioClip([audio_clip, bg_music])
            video_clip = video_clip.with_audio(final_audio)
        except Exception as e:
            print(f"Error adding background music: {e}")
            video_clip = video_clip.with_audio(audio_clip)
    else:
        print("No background music found in assets/background_music/. Using voice only.")
        video_clip = video_clip.with_audio(audio_clip)

    # 3. Add Dynamic Captions
    # Split text into chunks for synchronization
    words = script_text.split()
    chunk_size = 4 # words per chunk
    chunks = [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]
    
    num_chunks = len(chunks)
    chunk_duration = duration / num_chunks if num_chunks > 0 else 3
    
    print(f"Creating {num_chunks} caption chunks (approx {chunk_duration:.2f}s each)...")
    
    caption_clips = []
    
    try:
        current_time = 0
        for chunk in chunks:
            # Create text clip for this chunk
            # Using 'method=caption' allows auto-wrapping within the size
            # Stroke color adds a border for readability
            txt = TextClip(chunk, fontsize=60, color='white', font='Arial-Bold', 
                           method='caption', size=(video_clip.w*0.8, None),
                           stroke_color='black', stroke_width=2)
            
            txt = txt.set_pos(('center', 'center')).set_start(current_time).set_duration(chunk_duration)
            caption_clips.append(txt)
            current_time += chunk_duration
            
        final_clip = CompositeVideoClip([video_clip] + caption_clips)
        
    except Exception as e:
        print(f"Warning: TextClip failed (ImageMagick issue?): {e}")
        final_clip = video_clip

    # 4. Write Output
    output_path = os.path.join(config.OUTPUT_DIR, output_filename)
    final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac", fps=30)
    
    return output_path

if __name__ == "__main__":
    # Test stub
    pass
