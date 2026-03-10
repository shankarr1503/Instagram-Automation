import os
from typing import Optional
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips


class ReelGenerator:
    """Creates short reels from quote images."""

    def __init__(self, output_dir: str = "./outputs"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_reel(self, image_path: str, music_path: Optional[str] = None) -> str:
        """Produce a vertical 9:16 reel with zoom effect and optional background music.

        Returns path to generated video file.
        """
        duration = 8  # seconds
        clip = ImageClip(image_path).set_duration(duration)
        # scale to 9:16 (e.g., 1080x1920)
        clip = clip.resize(height=1920)
        clip = clip.resize(lambda t: 1 + 0.01 * t)  # slow zoom
        clip = clip.set_position("center")

        if music_path and os.path.exists(music_path):
            audio = AudioFileClip(music_path).subclip(0, duration)
            clip = clip.set_audio(audio)

        output_file = os.path.join(self.output_dir, os.path.splitext(os.path.basename(image_path))[0] + "_reel.mp4")
        clip.write_videofile(output_file, fps=24)
        return output_file


if __name__ == "__main__":
    rg = ReelGenerator()
    # placeholder: user must supply an image path
    # print(rg.generate_reel("./outputs/quote.png", music_path="./music/emotional.mp3"))
