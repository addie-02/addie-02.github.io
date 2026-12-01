#!/usr/bin/env python3
"""Fetch recent Instagram posts and store them in the repo for Jekyll.

For one account this writes:
  _data/instagram/<account>.json       list of posts (read by _pages/posts.md)
  images/instagram/<account>/<id>.jpg  resized copies of each post image

Images are served from this site, so visitors' browsers never contact
Instagram or any third-party widget.

Usage:
  IG_TOKEN=... python fetch_instagram.py --account behindtheresearch [--count 12]

Works with either kind of token from Meta's App Dashboard (Business/Creator
accounts only):
  * "API setup with Instagram login" tokens (start with "IG") use
    graph.instagram.com/me/media.
  * "API setup with Unified login" system-user tokens (start with "EAA") use
    graph.facebook.com: the Instagram account whose username matches
    --account is looked up in /me/assigned_instagram_accounts, then its
    /{ig-user-id}/media is read. One such token can serve several accounts.

If IG_TOKEN is empty the account is skipped with a warning, so accounts can be
set up one at a time.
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

API_VERSION = "v27.0"
INSTAGRAM_ROOT = f"https://graph.instagram.com/{API_VERSION}"
FACEBOOK_ROOT = f"https://graph.facebook.com/{API_VERSION}"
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
        sys.exit(f"::error::Instagram API error: {msg}")


def fetch_media(token: str, account: str, count: int) -> list:
    media_query = urllib.parse.urlencode({"fields": FIELDS, "limit": count, "access_token": token})

    if token.startswith("IG"):  # Instagram-login token: /me is the Instagram account
        return api_get(f"{INSTAGRAM_ROOT}/me/media?{media_query}").get("data", [])

    # Unified-login (Facebook) token: /me is a system user; find the IG account by username.
    query = urllib.parse.urlencode({"fields": "id,username", "access_token": token})
    accounts = api_get(f"{FACEBOOK_ROOT}/me/assigned_instagram_accounts?{query}").get("data", [])
    match = next((a for a in accounts if a.get("username", "").lower() == account.lower()), None)
    if not match:
        names = ", ".join("@" + a.get("username", "?") for a in accounts) or "none"
        sys.exit(f"::error::This token can't see @{account} (accounts it can see: {names}). "
                 "Assign the account to the token's configuration in the App Dashboard.")
    return api_get(f"{FACEBOOK_ROOT}/{match['id']}/media?{media_query}").get("data", [])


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

    media = fetch_media(token, args.account, args.count)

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
