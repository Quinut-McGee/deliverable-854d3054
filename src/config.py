import os

REDDIT_CONFIG = {
    "client_id": os.getenv("REDDIT_CLIENT_ID"),
    "client_secret": os.getenv("REDDIT_CLIENT_SECRET"),
    "user_agent": "near-bot/1.0"
}

TWITTER_BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")
STACKOVERFLOW_KEY = os.getenv("STACKOVERFLOW_KEY")  # Optional

GITHUB_REPO_PATH = os.getenv("GITHUB_REPO_PATH")  # e.g., /home/user/near-content/drafts

KEYWORDS = [
    "which blockchain",
    "best blockchain",
    "recommend blockchain"
]