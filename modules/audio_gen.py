import os
import subprocess
import requests
import config

def slow_down_audio(input_path, speed=0.85):
    """
    Slows down audio using FFmpeg 'atempo' filter to preserve pitch.
    """
    print(f"Slowing down audio to {speed}x speed...")
    base, ext = os.path.splitext(input_path)
    output_path = f"{base}_slow{ext}"
    
    # Filter: atempo=0.85
    # Command: ffmpeg -y -i input -filter:a "atempo=0.85" output
    # We use imageio_ffmpeg to get the binary path if possible, or just 'ffmpeg' system command
    try:
        cmd = [
            "ffmpeg", "-y",
            "-i", input_path,
            "-filter:a", f"atempo={speed}",
            "-vn", # No video
            output_path
        ]
        
        # Suppress verbose output
        subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        
        # Replace original with slow version
        os.replace(output_path, input_path)
        print("Audio slowed down successfully.")
    except Exception as e:
        print(f"Warning: Could not slow down audio (FFmpeg error?): {e}")

    return input_path

def generate_audio(text, output_path):
    """
    Generates audio from text.
    Priority 1: ElevenLabs API (High Quality)
    Priority 2: System TTS (MacOS 'say') (Fallback)
    """
    
    final_output = output_path
    
    if config.ELEVENLABS_API_KEY:
        try:
            print("Attempting to generate audio via ElevenLabs...")
            # ElevenLabs API endpoint (v1/text-to-speech/{voice_id})
            # Using user-provided Voice ID
            VOICE_ID = "nPczCjzI2devNBz1zQrb" 
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"
            
            headers = {
                "Accept": "audio/mpeg",
                "Content-Type": "application/json",
                "xi-api-key": config.ELEVENLABS_API_KEY
            }
            
            data = {
                "text": text,
                "model_id": "eleven_monolingual_v1",
                "voice_settings": {
                    "stability": 0.5,
                    "similarity_boost": 0.5
                }
            }
            
            response = requests.post(url, json=data, headers=headers)
            
            if response.status_code == 200:
                with open(output_path, 'wb') as f:
                    f.write(response.content)
                print(f"ElevenLabs audio saved to {output_path}")
                # Apply Slow Down
                slow_down_audio(output_path)
                return output_path
            else:
                print(f"ElevenLabs API Error: {response.status_code} - {response.text}")
                print("Falling back to System TTS...")
        except Exception as e:
            print(f"ElevenLabs Exception: {e}")
            print("Falling back to System TTS...")
            
    # Fallback: MacOS System TTS
    # We use 'Daniel' or 'Samantha' for better quality if available, or default
    print("Generating audio via MacOS System TTS...")
    
    # MacOS 'say' produces AIFF by default or if specified. It cannot write MP3 directly without LAME.
    # We'll force AIFF extension for the fallback to ensure FFmpeg (MoviePy) can read it.
    base, ext = os.path.splitext(output_path)
    if ext.lower() == ".mp3":
        output_path = base + ".aiff"
    
    # Clean text for shell command
    clean_text = text.replace('"', '\\"').replace("'", "\\'")
    
    # Create AIFF temp file
    # Switching to 'Daniel' (British Male) for a deeper/male voice as requested.
    # We can also use -r here directly! default is ~175. Let's try 150.
    cmd = f'say -v "Daniel" -r 150 "{clean_text}" -o "{output_path}"'
    ret = os.system(cmd)
    
    if ret != 0:
        # Try default voice if Daniel fails
        cmd = f'say "{clean_text}" -o "{output_path}"'
        os.system(cmd)
        
    return output_path

if __name__ == "__main__":
    test_path = os.path.join(config.TEMP_DIR, "test_gen.aiff")
    if not os.path.exists(config.TEMP_DIR):
        os.makedirs(config.TEMP_DIR)
    generate_audio("This is a test of the emergency broadcast system.", test_path)
