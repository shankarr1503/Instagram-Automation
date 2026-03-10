import datetime
import json
import os

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "..", "config", "topics_config.json")


def load_topics(config_path: str = CONFIG_PATH) -> dict:
    """Load the topic configuration from JSON."""
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


def get_today_topic() -> str:
    """Return the topic string for today based on the weekday name.

    Returns:
        A human readable description of the topic (or "No post" for weekends).
    """
    topics = load_topics()
    weekday = datetime.datetime.now().strftime("%A")
    return topics.get(weekday, "No post")


def is_post_day() -> bool:
    """Determine whether a post should be created today.

    Saturday and Sunday are considered optional/no post days.
    """
    today_topic = get_today_topic()
    return today_topic.lower() != "no post"


if __name__ == "__main__":
    print(f"Today ({datetime.datetime.now().strftime('%A')}): {get_today_topic()}")
