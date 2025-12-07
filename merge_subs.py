import ffmpeg
import os
import streamlit as st

def merge_subtitles_into_video(video_path: str, srt_path: str, output_path: str):
    try:
        video_path = os.path.abspath(video_path)
        srt_path = os.path.abspath(srt_path)
        output_path = os.path.abspath(output_path)

        subtitle_filter = (
            f"subtitles={srt_path}:"
            f"force_style='FontName=DejaVu Sans,Bold=1,FontSize=24,"
            f"PrimaryColour=&H00FFFFFF,BackColour=&H80000000,"
            f"BorderStyle=4,OutlineColour=&H80000000'"
        )

        (
            ffmpeg
            .input(video_path)
            .output(
                output_path,
                vf=subtitle_filter,
                acodec='copy',
                vcodec='libx264',
                crf=23,
                preset='fast',
                map_metadata=-1
            )
            .overwrite_output()
            .run(capture_stdout=True, capture_stderr=True)
        )
        return output_path

    except ffmpeg.Error as e:
        stderr = e.stderr.decode('utf8') if e.stderr else "Unknown ffmpeg error"
        error_msg = f"FFmpeg merge failed:\n{stderr}"
        st.error(error_msg)
        raise RuntimeError(error_msg) from e
    except Exception as e:
        st.error(f"Merge error: {e}")
        raise