# 🎥 ARSub: Arabic Subtitles Generator (v2.1)

ARSub is a powerful Streamlit application that generates Arabic subtitles for videos. It leverages OpenAI's Whisper model for accurate transcription and Google Translate for translating content into Arabic. It supports processing both YouTube URLs and local video files.

## ✨ Features

- **Audio Extraction**: Automatically extracts audio from YouTube videos or uploaded video files.
- **Robust YouTube Support**: Uses `yt-dlp` with advanced settings to bypass common restrictions (e.g., 403 Forbidden).
- **Accurate Transcription**: Uses OpenAI's **Whisper** (base model) to transcribe speech to text with high accuracy.
- **Automatic Translation**: Translates non-Arabic speech to Arabic using **Google Translate**.
- **RTL Support**: Full support for Right-to-Left (RTL) Arabic text rendering in subtitles.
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
    -   **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html), unzip, and add the `bin` folder to your System PATH.
    -   **macOS**: `brew install ffmpeg`
    -   **Ubuntu/Debian**: `sudo apt install ffmpeg`

    *Verify installation by running `ffmpeg -version` in your terminal.*

## 📦 Installation

1.  **Clone the repository** (or download the source code):
    ```bash
    git clone https://github.com/yourusername/ARSub.git
    cd ARSub
    ```

2.  **Set up a Virtual Environment (Recommended)**:
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *Note: This installs specific versions of `googletrans` and `yt-dlp` to ensure compatibility.*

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
-   `audio_utils.py`: Helper functions for downloading and converting audio using `yt-dlp` and `pydub`.
-   `transcribe.py`: Handles audio transcription using OpenAI Whisper.
-   `translate.py`: Handles text translation using Google Translate.
-   `srt_generator.py`: Generates SRT format subtitles.
-   `vtt_generator.py`: Generates WebVTT format subtitles.
-   `merge_subs.py`: Helper for burning subtitles into video.
-   `embed_subs.py`: Helper for embedding soft subtitles into MKV.
-   `requirements.txt`: Python package dependencies.

## ❓ Troubleshooting

-   **"FFmpeg not found"**: Ensure FFmpeg is installed and added to your system's PATH. Restart your terminal after installing.
-   **"403 Forbidden" on YouTube**: We use a specific client configuration in `audio_utils.py` to mitigate this. If it persists, try updating `yt-dlp`: `pip install -U yt-dlp`.
-   **Translation Errors**: This app uses `googletrans` which hits the public Google Translate API. If you get timeout errors, try again later or check your internet connection.
-   **Slow Transcription**: Whisper runs on your CPU by default if no GPU is found. It may take some time for long videos.
