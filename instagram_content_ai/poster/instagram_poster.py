import os
import requests
import time

IG_ACCESS_TOKEN = os.getenv("IG_ACCESS_TOKEN")
IG_USER_ID = os.getenv("IG_USER_ID")  # numeric Instagram business account id
GRAPH_API_BASE = "https://graph.facebook.com/v16.0"


class InstagramPoster:
    """Handles Instagram Graph API interactions for publishing content."""

    def __init__(self, access_token: str = IG_ACCESS_TOKEN, user_id: str = IG_USER_ID):
        if not access_token or not user_id:
            raise ValueError("Instagram access token and user ID must be set in environment")
        self.access_token = access_token
        self.user_id = user_id

    def _post(self, endpoint: str, data: dict) -> dict:
        url = f"{GRAPH_API_BASE}/{endpoint}"
        data["access_token"] = self.access_token
        resp = requests.post(url, data=data)
        resp.raise_for_status()
        return resp.json()

    def publish_image(self, image_url: str, caption: str) -> dict:
        """Publish an image post given a publicly accessible image_url."""
        # create media container
        data = {
            "image_url": image_url,
            "caption": caption,
        }
        creation = self._post(f"{self.user_id}/media", data)
        container_id = creation.get("id")
        if not container_id:
            raise RuntimeError("Failed to create media container")

        # publish
        publish = self._post(f"{self.user_id}/media_publish", {"creation_id": container_id})
        return publish

    def publish_video(self, video_url: str, caption: str) -> dict:
        """Publish a video (reel) given a publicly accessible video_url."""
        data = {
            "media_type": "VIDEO",
            "video_url": video_url,
            "caption": caption,
        }
        creation = self._post(f"{self.user_id}/media", data)
        container_id = creation.get("id")
        publish = self._post(f"{self.user_id}/media_publish", {"creation_id": container_id})
        return publish


if __name__ == "__main__":
    # simple test stub
    poster = InstagramPoster()
    print(poster.publish_image("https://example.com/test.jpg", "Test caption"))
