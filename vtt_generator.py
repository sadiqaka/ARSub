import re
from pathlib import Path

def _wrap_rtl_vtt(text: str) -> str:
    if re.search(r'[\u0600-\u06FF]', text):
        return f'<v.AR>\u202B{text}\u202C</v.AR>'
    return text

def _format_vtt_timestamp(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02}.{millis:03}"

def generate_vtt_files(segments, arabic_texts, output_dir: Path):
    ar_vtt = output_dir / "subtitles_ar.vtt"
    bilingual_vtt = output_dir / "subtitles_bilingual.vtt"
    header = "WEBVTT\n\n"

    with open(ar_vtt, "w", encoding="utf-8-sig") as f_ar, \
         open(bilingual_vtt, "w", encoding="utf-8-sig") as f_bi:

        f_ar.write(header)
        f_bi.write(header)

        for seg, ar_text in zip(segments, arabic_texts):
            start = _format_vtt_timestamp(seg["start"])
            end = _format_vtt_timestamp(seg["end"])
            ar_line = _wrap_rtl_vtt(ar_text)
            en_line = seg["text"].strip()
            f_ar.write(f"{start} --> {end}\n{ar_line}\n\n")
            f_bi.write(f"{start} --> {end}\n{en_line}\n{ar_line}\n\n")

    return str(ar_vtt), str(bilingual_vtt)