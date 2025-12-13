import whisper
import streamlit as st

@st.cache_resource
def load_whisper_model(model_name: str):
    """
    Loads the Whisper model and caches it to avoid reloading on every run.
    """
    return whisper.load_model(model_name)

def transcribe_audio(audio_path: str, model_name: str = "base"):
    try:
        model = load_whisper_model(model_name)
        audio = whisper.load_audio(audio_path)
        audio = whisper.pad_or_trim(audio)
        mel = whisper.log_mel_spectrogram(audio).to(model.device)
        _, probs = model.detect_language(mel)
        detected_lang = max(probs, key=probs.get)
        st.info(f"🗣️ Detected language: {detected_lang.upper()}")
        result = model.transcribe(audio_path, language=detected_lang, word_timestamps=True)
        return result["segments"], detected_lang
    except Exception as e:
        st.error(f"Whisper transcription failed: {e}")
        raise