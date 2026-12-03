import os
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
import requests


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"Instagram Bot Service Running")

    def log_message(self, format, *args):
        return


def start_health_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()


def fetch_hashtag_media(hashtag: str, access_token: str, ig_user_id: str):
    """
    Official Instagram Graph API / Business Discovery endpoint example.
    Note: Direct automated password login, mass liking, commenting, and
    following via unofficial scripts frequently trigger blocks or fail.
    """
    if not access_token or not ig_user_id:
        print("[INFO] IG_ACCESS_TOKEN or IG_USER_ID set nahi hai. Bot idle mode me chal raha hai.")
        return

    url = f"https://graph.facebook.com/v21.0/ig_hashtag_search"
    params = {
        "user_id": ig_user_id,
        "q": hashtag,
        "access_token": access_token,
    }
    try:
        response = requests.get(url, params=params, timeout=15)
        print(f"[API] Tag '{hashtag}' status: {response.status_code}")
    except requests.RequestException as exc:
        print(f"[ERROR] Request failed for '{hashtag}': {exc}")


def run_bot_loop():
    insta_username = os.environ.get("INSTA_USERNAME", "")
    insta_password = os.environ.get("INSTA_PASSWORD", "")
    access_token = os.environ.get("IG_ACCESS_TOKEN", "")
    ig_user_id = os.environ.get("IG_USER_ID", "")

    tags = ["python3", "javascript"]
    dont_include = {"friend1", "friend2", "friend3"}
    comments = [
        "hi {}, have a look",
        "Great content {} have a look",
        "Awesome post {}",
    ]

    print(f"[START] Bot initialized. Username configured: {bool(insta_username)} | Password set: {bool(insta_password)}")
    print(f"[CONFIG] Tags: {tags} | Excluded: {sorted(dont_include)} | Comments count: {len(comments)}")

    while True:
        for tag in tags:
            fetch_hashtag_media(tag, access_token, ig_user_id)
            time.sleep(10)
        time.sleep(60)


if __name__ == "__main__":
    threading.Thread(target=start_health_server, daemon=True).start()
    run_bot_loop()
