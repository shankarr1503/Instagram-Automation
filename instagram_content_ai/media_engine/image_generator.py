import os
from typing import Optional

from PIL import Image, ImageDraw, ImageFont

# For Stable Diffusion; import if available
try:
    from diffusers import StableDiffusionPipeline
except ImportError:
    StableDiffusionPipeline = None


class ImageGenerator:
    """Generates an Instagram-ready quote image."""

    def __init__(self, output_dir: str = "./outputs"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        # If diffusers is available, initialize pipeline (user must set SD_API_TOKEN)
        if StableDiffusionPipeline and os.getenv("SD_API_TOKEN"):
            self.pipeline = StableDiffusionPipeline.from_pretrained(
                "runwayml/stable-diffusion-v1-5",
                use_auth_token=os.getenv("SD_API_TOKEN"),
            )
        else:
            self.pipeline = None

    def generate_image(self, quote: str, file_name: Optional[str] = None) -> str:
        """Create a 1:1 image with the quote text overlaid.

        Returns the path to the saved image file.
        """
        if not file_name:
            file_name = f"quote_{quote[:10].strip().replace(' ', '_')}.png"
        path = os.path.join(self.output_dir, file_name)

        # if we have a diffusion pipeline generate a background
        if self.pipeline:
            try:
                prompt = "a minimal aesthetic book page or paper background, soft lighting"
                img = self.pipeline(prompt, height=512, width=512).images[0]
                img.save(path)
            except Exception as e:
                print(f"Stable Diffusion error: {e}")
                self._fallback_image(path, quote)
        else:
            self._fallback_image(path, quote)
        return path

    def _fallback_image(self, path: str, quote: str):
        # create a plain paper-like background and overlay text using PIL
        img = Image.new("RGB", (1080, 1080), color=(245, 240, 230))
        draw = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("arial.ttf", size=40)
        except IOError:
            font = ImageFont.load_default()

        # draw the quote, splitting lines
        lines = quote.split("\n")
        y_text = 500
        for line in lines:
            w, h = draw.textsize(line, font=font)
            draw.text(((1080 - w) / 2, y_text), line, font=font, fill="black")
            y_text += h + 10
        img.save(path)


if __name__ == "__main__":
    ig = ImageGenerator()
    quote = "Love doesn\'t destroy ego. It simply shows how small it is. — Unknown"
    print(ig.generate_image(quote))
