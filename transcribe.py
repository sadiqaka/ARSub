import whisper
import streamlit as st

def transcribe_audio(audio_path: str):
    try:
        model = whisper.load_model("base")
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