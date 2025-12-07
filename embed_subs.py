# embed_subs.py
import ffmpeg
import os
import streamlit as st

def embed_subtitles_into_mkv(video_path: str, srt_paths: dict, output_path: str):
    """
    Embed SRT subtitles into MKV container using ffmpeg-python.
    Works with videos that have audio or not.
    """
    try:
        # Probe input to check streams
        probe = ffmpeg.probe(video_path)
        has_audio = any(s['codec_type'] == 'audio' for s in probe['streams'])

        # Prepare inputs: [video, srt1, srt2, ...]
        inputs = [ffmpeg.input(video_path)]
        srt_inputs = []
        for srt_file in srt_paths.values():
            if os.path.exists(srt_file):
                srt_inputs.append(ffmpeg.input(srt_file))
                inputs.append(ffmpeg.input(srt_file))

        # Build map list
        map_args = ["0:v"]  # Always map video from input 0
        if has_audio:
            map_args.append("0:a")  # Map audio from input 0

        # Map each subtitle: input 1 = first SRT, input 2 = second SRT, etc.
        for i in range(len(srt_inputs)):
            map_args.append(f"{i + 1}:s")

        # Build output
        output = ffmpeg.output(
            *inputs,
            output_path,
            vcodec='copy',
            acodec='copy' if has_audio else None,
            scodec='copy',
            map=map_args,
            **({'metadata:s:0': 'language=ara', 'metadata:s:0': 'title=Arabic'} if len(srt_inputs) >= 1 else {}),
            **({'metadata:s:1': 'language=eng', 'metadata:s:1': 'title=Bilingual'} if len(srt_inputs) > 1 else {})
        ).overwrite_output()

        ffmpeg.run(output, capture_stdout=True, capture_stderr=True)
        return output_path

    except ffmpeg.Error as e:
        stderr = e.stderr.decode('utf8') if e.stderr else "Unknown FFmpeg error"
        st.error(f"FFmpeg embedding failed:\n{stderr}")
        raise RuntimeError(stderr) from e
    except Exception as e:
        st.error(f"Embedding error: {str(e)}")
        raise