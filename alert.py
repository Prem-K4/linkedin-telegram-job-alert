"""
Automated LinkedIn Job Alert Pipeline.

Fetches new LinkedIn job postings from configured Google Alert RSS feeds,
filters out previously notified listings, and dispatches instant alerts
to a designated Telegram chat.
"""

import os
import feedparser
import requests

# Google Alert RSS feeds targeting Tamil/Indic Leadership, AI Safety, and RLHF/SFT roles
RSS_FEEDS = [
    "https://www.google.com/alerts/feeds/10497295283716181467/11776276987698695031",
    "https://www.google.com/alerts/feeds/10497295283716181467/11776276987698695714"
]

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
SEEN_FILE = "seen_jobs.txt"


def send_telegram(message: str) -> None:
    """Send an HTML-formatted notification message via the Telegram Bot API."""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }
    requests.post(url, data=payload)


def clean_html(text: str) -> str:
    """Strip basic HTML tags and entities from RSS entry titles."""
    return text.replace("<b>", "").replace("</b>", "").replace("&amp;", "&")


def main() -> None:
    """Parse RSS feeds, notify on unseen job postings, and persist seen job IDs."""
    if os.path.exists(SEEN_FILE):
        with open(SEEN_FILE, "r", encoding="utf-8") as f:
            seen = set(f.read().splitlines())
    else:
        seen = set()

    new_seen = set(seen)

    for feed_url in RSS_FEEDS:
        if not feed_url.startswith("http"):
            continue
        feed = feedparser.parse(feed_url)
        for entry in feed.entries:
            job_id = entry.id
            if job_id not in seen:
                title = clean_html(entry.title)
                link = entry.link
                msg = (
                    f"🚨 <b>New LinkedIn Role Match!</b>\n\n"
                    f"📌 <b>{title}</b>\n"
                    f"🔗 <a href='{link}'>View & Apply on LinkedIn</a>"
                )
                send_telegram(msg)
                new_seen.add(job_id)

    # Persist updated job IDs to prevent duplicate alerts on subsequent runs
    with open(SEEN_FILE, "w", encoding="utf-8") as f:
        for jid in new_seen:
            f.write(jid + "\n")


if __name__ == "__main__":
    main()
