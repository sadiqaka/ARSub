import os
from pathlib import Path
import yt_dlp
from pydub import AudioSegment
import streamlit as st

def download_youtube_audio(url: str, output_dir: Path) -> str:
    """
    Downloads audio from YouTube using yt-dlp and converts it to WAV (16kHz mono).
    """
    try:
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': str(output_dir / 'audio_download'),
            'nocheckcertificate': True,
            'extract_flat': False,
            # Use Android client to bypass 403
            'extractor_args': {
                'youtube': {
                    'player_client': ['android', 'web'],
                },
            },
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            },
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
            
        # Find the downloaded file (yt-dlp might append extension)
        downloaded_file = None
        for file in os.listdir(output_dir):
            if file.startswith('audio_download'):
                downloaded_file = output_dir / file
                break
                
        if not downloaded_file:
            raise Exception("Download failed: Audio file not found.")

        # Convert to WAV for Whisper
        wav_path = output_dir / "audio.wav"
        audio = AudioSegment.from_file(str(downloaded_file))
        audio = audio.set_frame_rate(16000).set_channels(1)
        audio.export(wav_path, format="wav")
        
        # Cleanup original download
        if os.path.exists(downloaded_file):
            os.remove(downloaded_file)
            
        return str(wav_path)
    except Exception as e:
        st.error(f"YouTube audio extraction failed: {e}")
        raise

def download_youtube_video(url: str, output_dir: Path, filename: str = "video.mp4") -> str:
    """
    Downloads video from YouTube using yt-dlp (best MP4 format).
    """
    try:
        output_path = output_dir / filename
        ydl_opts = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'outtmpl': str(output_path),
            'nocheckcertificate': True,
            'extractor_args': {
                'youtube': {
                    'player_client': ['android', 'web'],
                },
            },
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            },
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
            
        return str(output_path)
    except Exception as e:
        st.error(f"YouTube video download failed: {e}")
        raise

def convert_uploaded_video_to_audio(uploaded_file, output_dir: Path) -> str:
    try:
        input_path = output_dir / uploaded_file.name
        with open(input_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        wav_path = output_dir / "audio.wav"
        audio = AudioSegment.from_file(str(input_path))
        audio = audio.set_frame_rate(16000).set_channels(1)
        audio.export(wav_path, format="wav")
        return str(wav_path)
    except Exception as e:
        st.error(f"Video-to-audio conversion failed: {e}")
        raise