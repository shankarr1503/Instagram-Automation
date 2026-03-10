# Weekly Multi-Topic Instagram Content Automation Engine

This Python project automatically generates and schedules Instagram posts based on a fixed weekly topic strategy.  It creates quotes, captions, hashtags, images (and optional reels) and publishes them via the Instagram Graph API.

---

## Topics Schedule

| Day       | Theme                             |
|-----------|-----------------------------------|
| Monday    | Love and relationship quotes      |
| Tuesday   | Politics and society thoughts    |
| Wednesday | Technology and AI insights       |
| Thursday  | Automobile and car culture       |
| Friday    | Random philosophy or life thoughts|
| Saturday  | No post (optional story content) |
| Sunday    | No post (optional story content) |

The schedule is defined in `config/topics_config.json` and consumed by the scheduler.

---

## Project Structure

```
/instagram_content_ai
├── config
│   └── topics_config.json
├── scheduler
│   └── weekly_topic_scheduler.py
├── content_engine
│   ├── quote_generator.py
│   ├── caption_generator.py
│   └── hashtag_generator.py
├── media_engine
│   ├── image_generator.py
│   └── reel_generator.py
├── poster
│   └── instagram_poster.py
└── main_runner.py
requirements.txt
README.md
```

Each module is responsible for a piece of the pipeline; modules are independent and replaceable.

---

## Setup Instructions

1. **Clone the repository**

   ```bash
   git clone <repo-url> instagram-automation
   cd instagram-automation
   ```

2. **Create and activate a Python environment**

   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/Mac
   venv\Scripts\activate       # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   - `OPENAI_API_KEY` &ndash; key for OpenAI or other LLM provider
   - `OPENAI_MODEL` &ndash; (optional) name of the model to use; defaults to `gpt-4` but you can set the "best" available LLM such as `gpt-4o-mini` or a future higher‑capacity model
   - `IG_ACCESS_TOKEN` &ndash; Instagram Graph API long-lived access token
   - `IG_USER_ID` &ndash; numeric Instagram business account ID
   - `BASE_UPLOAD_URL` &ndash; (optional) public base URL where generated media is hosted
   - `SD_API_TOKEN` &ndash; (optional) HuggingFace token for Stable Diffusion

   You can create a `.env` file and use `python-dotenv` to load it automatically.

5. **Obtain necessary API credentials**

   - Sign up for the [OpenAI API](https://platform.openai.com/) and create a key.
   - Create a Facebook app and connect an Instagram business account as described in the [Facebook Graph API docs](https://developers.facebook.com/docs/instagram-api/).
   - Ensure you have a public URL for uploaded media (S3, Cloudinary, etc.) or run a simple static file server.

6. **Optional: Prepare backend for media hosting**

   The Instagram Graph API requires media to be accessible via a public URL.  Upload your generated images/videos to a storage bucket and set `BASE_UPLOAD_URL` accordingly.  You can also extend `main_runner.upload_path` with your own uploader.

---

## Running the Pipeline

- **Manual run**:

  ```bash
  python instagram_content_ai/main_runner.py
  ```

  This will execute the pipeline once, then start a scheduler that triggers every day at 08:00 (local time).

- **Cron / Airflow**:

  You can bypass the Python scheduler by calling `main_runner.daily_pipeline()` from a cron job or an Airflow DAG.  Example crontab entry:

  ```cron
  0 8 * * * /path/to/venv/bin/python /path/to/instagram_content_ai/main_runner.py
  ```

---

## Example Output (Monday)

```text
Topic for Monday: Love and relationship quotes
Quote:
"Love doesn’t destroy ego. It simply shows how small it is." — Unknown
Caption:
Some feelings can’t be explained. Follow for words that hit deeper.
Hashtags:
#lovequotes #relationshipquotes #deepquotes #poetrycommunity
```

The image and reel are generated in `./outputs` and a post is created via the Graph API.

---

## Deployment

This system is suitable for deployment on any server or cloud environment that can run Python. Suggestions:

1. **Containerize** using Docker, install dependencies, copy code, and set environment variables.
2. **Use a scheduler** such as cron, systemd timers, or managed services (AWS Lambda + CloudWatch Events, Google Cloud Scheduler) to invoke `main_runner.daily_pipeline` daily.
3. **Ensure media hosting** is reliable and accessible by Instagram servers.
4. **Monitor logs** and handle errors / token refreshes as needed.


---

## Extensibility

- Add new topics by editing `topics_config.json`.
- Replace LLM or image generation engines by modifying the corresponding modules.
- Integrate additional social platforms by implementing new poster modules.

---

## License

MIT License (adjust as needed).
