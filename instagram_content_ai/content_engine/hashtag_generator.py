import os
import random
from typing import List

import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

DEFAULT_OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")


class HashtagGenerator:
    """Creates a list of relevant and optimized hashtags."""

    def __init__(self, model: str = DEFAULT_OPENAI_MODEL):
        self.model = model

    def generate_hashtags(self, topic: str, count: int = 12) -> List[str]:
        """Return a list of hashtags related to the topic.

        The implementation attempts a call to an LLM; if unavailable it returns a
        simple hard-coded set.
        """
        prompt = (
            f"Generate {count} Instagram-optimized hashtags for the topic '{topic}'. "
            "Separate them with spaces and include the leading #."
        )
        if openai.api_key:
            try:
                response = openai.ChatCompletion.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=100,
                    temperature=0.7,
                )
                text = response.choices[0].message.content.strip()
                tags = text.replace("\n", " ").split()
                return tags[:count]
            except Exception as e:
                print(f"OpenAI error generating hashtags: {e}")

        # fallback generic hashtags
        sample = [
            "#lovequotes", "#relationshipquotes", "#deepquotes", "#poetrycommunity",
            "#technology", "#AI", "#philosophy", "#lifequotes", "#cars", "#auto",
        ]
        return random.sample(sample, min(count, len(sample)))


if __name__ == "__main__":
    hg = HashtagGenerator()
    print(hg.generate_hashtags("love and relationships"))
