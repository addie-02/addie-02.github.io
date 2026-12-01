#!/usr/bin/env python3
"""Fetch recent Instagram posts and store them in the repo for Jekyll.

For one account this writes:
  _data/instagram/<account>.json       list of posts (read by _pages/posts.md)
  images/instagram/<account>/<id>.jpg  resized copies of each post image

Images are served from this site, so visitors' browsers never contact
Instagram or any third-party widget.

Usage:
  IG_TOKEN=... python fetch_instagram.py --account behindtheresearch [--count 12]

Uses the official "Instagram API with Instagram Login" (Business/Creator
accounts). If IG_TOKEN is empty the account is skipped with a warning, so
accounts can be set up one at a time.
"""

import argparse
import io
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

API_VERSION = "v23.0"
API_ROOT = f"https://graph.instagram.com/{API_VERSION}"
FIELDS = "id,caption,media_type,media_url,thumbnail_url,permalink,timestamp"
IMAGE_WIDTH = 640
REPO_ROOT = Path(__file__).resolve().parents[2]


def api_get(url: str) -> dict:
    """GET a Graph API URL. Errors never echo the URL, which contains the token."""
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as err:
        try:
            detail = json.load(err).get("error", {})
            msg = f"{detail.get('code')} {detail.get('type')}: {detail.get('message')}"
        except Exception:
            msg = f"HTTP {err.code}"
        sys.exit(f"Instagram API error: {msg}")


def download_resized(url: str, dest: Path) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=60) as resp:
            data = resp.read()
        img = Image.open(io.BytesIO(data)).convert("RGB")
        if img.width > IMAGE_WIDTH:
            img = img.resize((IMAGE_WIDTH, round(img.height * IMAGE_WIDTH / img.width)), Image.LANCZOS)
        dest.parent.mkdir(parents=True, exist_ok=True)
        img.save(dest, "JPEG", quality=82, optimize=True, progressive=True)
        return True
    except Exception as exc:  # one bad image shouldn't break the whole feed
        print(f"  ! could not fetch image for {dest.stem}: {exc}")
        return False


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--account", required=True, help="short name used for file paths")
    parser.add_argument("--count", type=int, default=12)
    args = parser.parse_args()

    token = os.environ.get("IG_TOKEN", "").strip()
    if not token:
        print(f"::warning::No token set for {args.account}; skipping.")
        return

    query = urllib.parse.urlencode({"fields": FIELDS, "limit": args.count, "access_token": token})
    media = api_get(f"{API_ROOT}/me/media?{query}").get("data", [])

    data_file = REPO_ROOT / "_data" / "instagram" / f"{args.account}.json"
    image_dir = REPO_ROOT / "images" / "instagram" / args.account

    posts = []
    for item in media[: args.count]:
        # Videos/reels use their cover image; images and carousels use the media itself.
        src = item.get("thumbnail_url") if item.get("media_type") == "VIDEO" else item.get("media_url")
        if not src:
            continue
        dest = image_dir / f"{item['id']}.jpg"
        if not dest.exists() and not download_resized(src, dest):
            continue
        posts.append({
            "id": item["id"],
            "caption": (item.get("caption") or "").strip(),
            "permalink": item.get("permalink"),
            "timestamp": item.get("timestamp"),
            "type": item.get("media_type"),
            "image": f"/images/instagram/{args.account}/{item['id']}.jpg",
        })

    # Remove images for posts that have dropped out of the feed.
    keep = {p["id"] for p in posts}
    if image_dir.exists():
        for old in image_dir.glob("*.jpg"):
            if old.stem not in keep:
                old.unlink()

    data_file.parent.mkdir(parents=True, exist_ok=True)
    data_file.write_text(json.dumps(posts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{args.account}: {len(posts)} posts saved")


if __name__ == "__main__":
    main()
