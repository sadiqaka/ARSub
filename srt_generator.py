import re
from pathlib import Path

def _wrap_rtl(text: str) -> str:
    if not text.strip():
        return text
    if re.search(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]', text):
        return f"\u202B{text}\u202C"
    return text

def _format_timestamp(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

def generate_srt_files(segments, arabic_texts, output_dir: Path):
    ar_srt = output_dir / "subtitles_ar.srt"
    bilingual_srt = output_dir / "subtitles_bilingual.srt"

    with open(ar_srt, "w", encoding="utf-8-sig") as f_ar, \
         open(bilingual_srt, "w", encoding="utf-8-sig") as f_bi:

        for i, (seg, ar_text) in enumerate(zip(segments, arabic_texts), 1):
            start = _format_timestamp(seg["start"])
            end = _format_timestamp(seg["end"])
            ar_wrapped = _wrap_rtl(ar_text)
            f_ar.write(f"{i}\n{start} --> {end}\n{ar_wrapped}\n\n")
            en_text = seg["text"].strip()
            f_bi.write(f"{i}\n{start} --> {end}\n{en_text}\n{ar_wrapped}\n\n")

    return str(ar_srt), str(bilingual_srt)