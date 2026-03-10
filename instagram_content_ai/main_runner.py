import os
import datetime

from scheduler.weekly_topic_scheduler import get_today_topic, is_post_day
from content_engine.quote_generator import QuoteGenerator
from content_engine.caption_generator import CaptionGenerator
from content_engine.hashtag_generator import HashtagGenerator
from media_engine.image_generator import ImageGenerator
from media_engine.reel_generator import ReelGenerator
from poster.instagram_poster import InstagramPoster

# optional base URL where generated media will be accessible (e.g. an S3 bucket)
BASE_UPLOAD_URL = os.getenv("BASE_UPLOAD_URL")


def upload_path(file_path: str) -> str:
    """Return a public URL corresponding to a local file path.

    This is a lightweight helper assuming that the file is placed under a
    directory served by a static server or that BASE_UPLOAD_URL is set.
    In real deployments you would upload to S3, Cloudinary, etc. and return the
    resulting CDN URL.
    """
    if BASE_UPLOAD_URL:
        fname = os.path.basename(file_path)
        return f"{BASE_UPLOAD_URL.rstrip('/')}/{fname}"
    # fall back to file:// URL (won't work with IG API, but useful for testing)
    return f"file://{os.path.abspath(file_path)}"


def daily_pipeline():
    today = datetime.datetime.now().strftime("%A")
    if not is_post_day():
        print(f"{today} is a rest day, skipping post.")
        return

    topic = get_today_topic()
    print(f"Topic for {today}: {topic}")

    quote_gen = QuoteGenerator()
    caption_gen = CaptionGenerator()
    hashtag_gen = HashtagGenerator()
    image_gen = ImageGenerator()
    reel_gen = ReelGenerator()
    poster = InstagramPoster()

    quote = quote_gen.generate_quote(topic)
    caption = caption_gen.generate_caption(quote, topic)
    hashtags = hashtag_gen.generate_hashtags(topic, count=12)
    full_caption = f"{caption}\n\n{' '.join(hashtags)}"

    print(f"Quote:\n{quote}\nCaption:\n{caption}\nHashtags:\n{' '.join(hashtags)}")

    image_path = image_gen.generate_image(quote)
    public_image_url = upload_path(image_path)

    try:
        post_result = poster.publish_image(public_image_url, full_caption)
        print(f"Posted image: {post_result}")
    except Exception as exc:
        print(f"Failed to publish image: {exc}")

    # optional reel generation
    try:
        reel_path = reel_gen.generate_reel(image_path)
        public_reel_url = upload_path(reel_path)
        post_result = poster.publish_video(public_reel_url, full_caption)
        print(f"Posted reel: {post_result}")
    except Exception as exc:
        print(f"Reel generation or posting failed: {exc}")


if __name__ == "__main__":
    # choose between one-time run or scheduling
    import schedule
    import time

    # run immediately for demonstration
    daily_pipeline()

    # schedule future runs at 08:00 every day
    schedule.every().day.at("08:00").do(daily_pipeline)
    print("Scheduler started, press Ctrl-C to exit.")
    while True:
        schedule.run_pending()
        time.sleep(30)
