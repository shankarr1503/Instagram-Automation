import os
from typing import Optional

import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

DEFAULT_OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")


class CaptionGenerator:
    """Produces engaging captions for Instagram posts."""

    def __init__(self, model: str = DEFAULT_OPENAI_MODEL):
        self.model = model

    def generate_caption(self, quote: str, topic: str) -> str:
        """Generate a short, engaging caption referencing the quote and topic."""
        prompt = (
            f"Write an Instagram caption that relates to the following quote and "
            f"encourages engagement (likes/comments/follows). Quote: '{quote}'. "
            f"Topic: {topic}. Keep it under 30 words."
        )
        if openai.api_key:
            try:
                response = openai.ChatCompletion.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=60,
                    temperature=0.7,
                )
                return response.choices[0].message.content.strip()
            except Exception as e:
                print(f"OpenAI error generating caption: {e}")

        # simple fallback
        return "Some words just hit different. Follow for more quotes."


if __name__ == "__main__":
    cg = CaptionGenerator()
    print(cg.generate_caption("Love is blind. — Unknown", "love"))
