# 🎥 ARSub: Arabic Subtitles Generator

ARSub is a powerful Streamlit application that generates Arabic subtitles for videos. It leverages OpenAI's Whisper model for accurate transcription and Google Translate for translating content into Arabic. It supports processing both YouTube URLs and local video files.

## ✨ Features

- **Audio Extraction**: Automatically extracts audio from YouTube videos or uploaded video files.
- **Accurate Transcription**: Uses OpenAI's Whisper model to transcribe speech to text.
- **Automatic Translation**: Translates non-Arabic speech to Arabic using Google Translate.
- **Subtitle Generation**: Creates both `.srt` and `.vtt` subtitle files.
    - **Arabic Only**: Subtitles in Arabic.
    - **Bilingual**: Subtitles with both original and translated text (time-synced).
- **Video Output Options**:
    - **Hardcoded Subtitles**: Burn subtitles directly into the video (MP4).
    - **Soft Subtitles**: Embed subtitles as selectable tracks in an MKV container.

## 🛠️ Prerequisites

Before running the application, ensure you have the following installed:

1.  **Python 3.8+**
2.  **FFmpeg**: Required for audio processing and video manipulation.
    -   Download and install from [ffmpeg.org](https://ffmpeg.org/download.html).
    -   Ensure `ffmpeg` is added to your system's PATH.

## 📦 Installation

1.  **Clone the repository** (or download the source code):
    ```bash
    git clone https://github.com/yourusername/ARSub.git
    cd ARSub
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🚀 Usage

1.  **Run the Streamlit app**:
    ```bash
    streamlit run app.py
    ```

2.  **Open your browser**: The app will launch automatically (usually at `http://localhost:8501`).

3.  **Generate Subtitles**:
    -   **Option A**: Paste a YouTube URL.
    -   **Option B**: Upload a video file (`.mp4`, `.mkv`).
    -   Select your desired output options from the sidebar (**Burn subtitles** or **Embed subtitles**).
    -   Click **Generate Subtitles**.

4.  **Download Results**: Once processing is complete, download the generated subtitle files (`.srt`, `.vtt`) or the video with subtitles.

## 📂 Project Structure

-   `app.py`: Main Streamlit application file.
-   `audio_utils.py`: Helper functions for downloading and converting audio.
-   `transcribe.py`: Handles audio transcription using Whisper.
-   `translate.py`: Handles text translation using Google Translate.
-   `srt_generator.py`: Generates SRT format subtitles.
-   `vtt_generator.py`: Generates WebVTT format subtitles.
-   `merge_subs.py`: Helper for burning subtitles into video.
-   `embed_subs.py`: Helper for embedding soft subtitles into MKV.
-   `requirements.txt`: Python package dependencies.
