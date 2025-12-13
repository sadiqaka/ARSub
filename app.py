import streamlit as st
import tempfile
import os
from pathlib import Path
import shutil

# Import download_youtube_video as well
from audio_utils import download_youtube_audio, convert_uploaded_video_to_audio, download_youtube_video
from transcribe import transcribe_audio
from translate import translate_segments_to_arabic
from srt_generator import generate_srt_files
from vtt_generator import generate_vtt_files

st.set_page_config(page_title="ARSub - Arabic Subtitles Generator", layout="centered")
st.title("🎥 ARSub: Arabic Subtitles Generator")
st.markdown("Generate Arabic subtitles from YouTube or local videos using Whisper + Google Translate.")

# Check for FFmpeg at startup
if not shutil.which("ffmpeg"):
    st.error("⚠️ **FFmpeg is not found!** Please install FFmpeg and add it to your system PATH to use this app. Check the README for instructions.")

st.sidebar.header("_Settings_")
model_size = st.sidebar.selectbox(
    "Whisper Model Size",
    ("base", "tiny", "small", "medium", "large"),
    index=0,
    help="Larger models are more accurate but slower."
)

st.sidebar.header("_Subtitle Options_")
merge_hardcoded = st.sidebar.checkbox(" Burn subtitles into video (hardcoded)")
embed_softsubs = st.sidebar.checkbox(" Embed subtitles in MKV (soft, selectable)")

youtube_url = st.text_input("Enter YouTube URL (English audio recommended):")
uploaded_file = st.file_uploader("Or upload a video file (.mp4, .mkv):", type=["mp4", "mkv"])

if st.button("Generate Subtitles"):
    if not youtube_url and not uploaded_file:
        st.error("Please provide a YouTube URL or upload a video file.")
    else:
        with st.spinner("Processing... This may take a few minutes."):
            try:
                with tempfile.TemporaryDirectory() as temp_dir:
                    temp_path = Path(temp_dir)

                    # 1. Audio Extraction
                    if youtube_url:
                        audio_path = download_youtube_audio(youtube_url, temp_path)
                    else:
                        audio_path = convert_uploaded_video_to_audio(uploaded_file, temp_path)

                    if not audio_path or not os.path.exists(audio_path):
                        st.error("Failed to extract audio. Please check the video has an audio track.")
                        st.stop()

                    # 2. Transcription
                    segments, detected_lang = transcribe_audio(str(audio_path), model_name=model_size)
                    if not segments:
                        st.error("Transcription failed. No speech detected.")
                        st.stop()

                    # 3. Translation
                    if detected_lang != "ar":
                        translated_segments = translate_segments_to_arabic(segments)
                    else:
                        st.info("✅ Audio is already in Arabic — skipping translation.")
                        translated_segments = [seg["text"].strip() for seg in segments]

                    # 4. SRT/VTT Generation
                    ar_srt_path, bilingual_srt_path = generate_srt_files(segments, translated_segments, temp_path)
                    ar_vtt_path, bilingual_vtt_path = generate_vtt_files(segments, translated_segments, temp_path)

                    st.success("✅ Subtitles generated successfully!")

                    # SRT Downloads
                    with open(ar_srt_path, "rb") as f:
                        st.download_button("⬇️ Download Arabic Subtitles (.srt)", f, "subtitles_ar.srt", "text/plain")
                    with open(bilingual_srt_path, "rb") as f:
                        st.download_button("⬇️ Download Bilingual Subtitles (.srt)", f, "subtitles_bilingual.srt", "text/plain")

                    # VTT Downloads
                    with open(ar_vtt_path, "rb") as f:
                        st.download_button("⬇️ Download Arabic Subtitles (.vtt)", f, "subtitles_ar.vtt", "text/vtt")
                    with open(bilingual_vtt_path, "rb") as f:
                        st.download_button("⬇️ Download Bilingual Subtitles (.vtt)", f, "subtitles_bilingual.vtt", "text/vtt")

                    # 5. Optional: Video Merging
                    # Helper function to get original video path
                    original_video_path = None
                    if merge_hardcoded or embed_softsubs:
                        if youtube_url:
                            # Use new yt-dlp helper
                            original_video_path = Path(download_youtube_video(youtube_url, temp_path, "original_video.mp4"))
                        else:
                            original_video_path = temp_path / uploaded_file.name
                            if not original_video_path.exists():
                                with open(original_video_path, "wb") as f:
                                    f.write(uploaded_file.getbuffer())

                    # Hardcoded MP4
                    if merge_hardcoded and original_video_path:
                        try:
                            from merge_subs import merge_subtitles_into_video
                            merged_path = temp_path / "ARSub_hardcoded.mp4"
                            merge_subtitles_into_video(str(original_video_path), ar_srt_path, str(merged_path))
                            with open(merged_path, "rb") as f:
                                st.download_button("⬇️ Download Hardcoded Video (.mp4)", f, "ARSub_hardcoded.mp4", "video/mp4")
                        except Exception as e:
                            st.warning(f"⚠️ Hardcoded video failed: {e}")

                    # Embedded MKV
                    if embed_softsubs and original_video_path:
                        try:
                            from embed_subs import embed_subtitles_into_mkv
                            srt_tracks = {"ar": ar_srt_path}
                            if bilingual_srt_path and os.path.exists(bilingual_srt_path):
                                srt_tracks["bilingual"] = bilingual_srt_path
                            mkv_path = temp_path / "ARSub_softsubs.mkv"

                            embed_subtitles_into_mkv(str(original_video_path), srt_tracks, str(mkv_path))

                            with open(mkv_path, "rb") as f:
                                st.download_button("⬇️ Download Embedded Subtitles (.mkv)", f, "ARSub_softsubs.mkv", "video/x-matroska")
                        except Exception as e:
                            st.warning(f"⚠️ Embedded MKV failed: {e}")

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                # st.exception(e)  # Uncomment for debugging

st.markdown("---")
st.caption("ARSub v2.1 • Whisper + Google Translate • Supports RTL Arabic & WebVTT")
