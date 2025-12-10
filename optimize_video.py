import ffmpeg
import os

def optimize_video(input_path, output_path, resolution="1280x720", crf=28):
    """
    Compress and resize a video using FFmpeg.
    - resolution: e.g. '1920x1080', '1280x720'
    - crf: quality level (18 = very high quality, 28 = smaller file)
    """
    (
        ffmpeg
        .input(input_path)
        .output(
            output_path,
            vf=f"scale={resolution}",
            vcodec='libx264',
            crf=crf,
            preset='medium',  # can be 'ultrafast', 'fast', 'slow', 'veryslow'
            acodec='aac',
            strict='experimental'
        )
        .run(overwrite_output=True)
    )
    print(f"✅ Optimized video saved at: {output_path}")

# Example usage:
optimize_video("input.mp4", "output_optimized.mp4", resolution="1280x720", crf=26)
