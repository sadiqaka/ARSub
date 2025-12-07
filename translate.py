from googletrans import Translator
import streamlit as st

def translate_segments_to_arabic(segments):
    try:
        translator = Translator()
        translated = []
        for seg in segments:
            text = seg["text"].strip()
            if not text:
                translated.append("")
                continue
            try:
                ar_text = translator.translate(text, src='en', dest='ar').text
                translated.append(ar_text)
            except Exception:
                translated.append("[ترجمة فاشلة]")
        return translated
    except Exception as e:
        st.error(f"Translation failed: {e}")
        raise