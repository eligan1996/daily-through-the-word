from atproto import Client
from mastodon import Mastodon
from dotenv import load_dotenv
import os

# Load credentials from .env file
load_dotenv()

# Bluesky credentials
BLUESKY_HANDLE = os.getenv("BLUESKY_HANDLE")
BLUESKY_APP_PASSWORD = os.getenv("BLUESKY_APP_PASSWORD")

# Mastodon credentials
MASTODON_ACCESS_TOKEN = os.getenv("MASTODON_ACCESS_TOKEN")
MASTODON_API_BASE_URL = os.getenv("MASTODON_API_BASE_URL")

def post_to_bluesky(message):
    client = Client()
    client.login(BLUESKY_HANDLE, BLUESKY_APP_PASSWORD)
    client.send_post(text=message)
    print("✅ Posted to Bluesky!")

def post_to_mastodon(message):
    mastodon = Mastodon(
        access_token=MASTODON_ACCESS_TOKEN,
        api_base_url=MASTODON_API_BASE_URL
    )
    mastodon.status_post(message)
    print("✅ Posted to Mastodon!")

def main():
    message = input("Enter your post: ")
    post_to_bluesky(message)
    post_to_mastodon(message)
    print("🙏 Done! Posted to all platforms.")

if __name__ == "__main__":
    main()