import os
import random
from typing import Optional

# We'll use OpenAI; users must set OPENAI_API_KEY in environment
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

# allow configuration of the best available model via environment
DEFAULT_OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")


class QuoteGenerator:
    """Generates short, viral quotes based on a topic.

    This implementation uses OpenAI's text completion API. In a production
    deployment you could swap this out for another LLM provider or a locally
    hosted model.
    """

    def __init__(self, model: str = DEFAULT_OPENAI_MODEL):
        self.model = model

    def generate_quote(self, topic: str) -> str:
        """Return a quote string optimized for virality on Instagram.

        The returned string should be short, emotional, shareable, minimal
        words, and end with "— Unknown".
        """
        prompt = (
            f"Write a very short, emotional, shareable quote about {topic}. "
            "Keep it under 15 words and sign it with \"— Unknown\"."
        )

        if openai.api_key:
            try:
                response = openai.ChatCompletion.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=50,
                    temperature=0.8,
                )
                text = response.choices[0].message.content.strip()
                return text
            except Exception as e:
                print(f"OpenAI error generating quote: {e}")

        # fallback simple rule based quote
        templates = [
            "Love is not what you feel, it's what you do. — Unknown",
            "Technology moves fast; stay curious. — Unknown",
            "Change starts with a single thought. — Unknown",
        ]
        return random.choice(templates)


if __name__ == "__main__":
    gen = QuoteGenerator()
    print(gen.generate_quote("love"))
