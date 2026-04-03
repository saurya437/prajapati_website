"""
news_fetcher.py — Prajapati Foundation
========================================
Sirf India ki Hindi news fetch karta hai:
  • Prajapati / Kumhar samaj
  • Mitti Kala / pottery
  • Kumhar community events

Features:
  - Concurrent image extraction (ThreadPoolExecutor)
  - og:image + twitter:image + first <img> fallback
  - Duplicate check via source_link
  - Per-entry error handling (ek fail ho toh baaki chale)
  - Auto-categorize by keywords
"""

import re
import logging
import feedparser
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

from .models import News

logger = logging.getLogger(__name__)

# ── FALLBACK IMAGE ────────────────────────────────────────────
FALLBACK_IMAGE = ""   # blank → template mein emoji show hoga

# ── USER AGENT (news sites bots ko block karte hain) ─────────
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Linux; Android 11; Pixel 5) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Mobile Safari/537.36"
    ),
    "Accept-Language": "hi-IN,hi;q=0.9,en-IN;q=0.8",
}

# ── NEWS SOURCES ──────────────────────────────────────────────
# Google News RSS — India, Hindi (ceid=IN:hi)
# Har query ke saath category bhi define hai
RSS_SOURCES = [
    {
        "url": "https://news.google.com/rss/search?q=प्रजापति+समाज&hl=hi&gl=IN&ceid=IN:hi",
        "category": "प्रजापति समाज",
        "limit": 12,
    },
    {
        "url": "https://news.google.com/rss/search?q=कुम्हार+समाज+भारत&hl=hi&gl=IN&ceid=IN:hi",
        "category": "कुम्हार समाज",
        "limit": 12,
    },
    {
        "url": "https://news.google.com/rss/search?q=मिट्टी+कला+भारत&hl=hi&gl=IN&ceid=IN:hi",
        "category": "मिट्टी कला",
        "limit": 10,
    },
    {
        "url": "https://news.google.com/rss/search?q=कुम्हार+मिट्टी+बर्तन&hl=hi&gl=IN&ceid=IN:hi",
        "category": "मिट्टी शिल्प",
        "limit": 10,
    },
    {
        "url": "https://news.google.com/rss/search?q=pottery+kumhar+india&hl=hi&gl=IN&ceid=IN:hi",
        "category": "मिट्टी कला",
        "limit": 8,
    },
    {
        "url": "https://news.google.com/rss/search?q=प्रजापति+कुम्हार+उत्तर+प्रदेश&hl=hi&gl=IN&ceid=IN:hi",
        "category": "प्रजापति समाज",
        "limit": 8,
    },
]

# ── KEYWORD FILTER — sirf relevant news ──────────────────────
RELEVANT_KEYWORDS = [
    "प्रजापति", "कुम्हार", "मिट्टी", "कुमार", "pottery",
    "मटका", "दीया", "दीपक", "कुलाल", "kumbhar", "kumhar",
    "prajapati", "मूर्ति", "शिल्प", "clay", "earthen",
    "बर्तन", "घड़ा", "कलश", "मृदभांड",
]


def _is_relevant(title: str, description: str) -> bool:
    """Check karo ki news actually relevant hai ya nahi."""
    text = (title + " " + description).lower()
    return any(kw.lower() in text for kw in RELEVANT_KEYWORDS)


def _clean_html(text: str) -> str:
    """HTML tags hataao."""
    if not text:
        return ""
    clean = re.compile(r"<[^>]+>")
    text = re.sub(clean, "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _extract_image(url: str) -> str:
    """
    Article URL se best image extract karo.
    Priority: og:image > twitter:image > pehli badi img > fallback
    """
    try:
        resp = requests.get(url, timeout=6, headers=HEADERS, allow_redirects=True)
        if resp.status_code != 200:
            return FALLBACK_IMAGE

        soup = BeautifulSoup(resp.text, "html.parser")

        # 1. og:image
        og = soup.find("meta", property="og:image")
        if og and og.get("content", "").startswith("http"):
            return og["content"]

        # 2. twitter:image
        tw = soup.find("meta", attrs={"name": "twitter:image"})
        if tw and tw.get("content", "").startswith("http"):
            return tw["content"]

        # 3. Pehli badi image (>200px)
        for img in soup.find_all("img", src=True):
            src = img["src"]
            if not src.startswith("http"):
                continue
            w = img.get("width", "0")
            try:
                if int(str(w).replace("px", "")) >= 200:
                    return src
            except (ValueError, TypeError):
                # width attribute nahi hai ya parse nahi hua
                if any(x in src for x in [".jpg", ".jpeg", ".png", ".webp"]):
                    return src

    except Exception as exc:
        logger.debug("Image extract failed for %s: %s", url, exc)

    return FALLBACK_IMAGE


def _parse_date(entry) -> datetime:
    """published_parsed se datetime banao, fallback: now."""
    try:
        if hasattr(entry, "published_parsed") and entry.published_parsed:
            return datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
    except Exception:
        pass
    return datetime.now(tz=timezone.utc)


def _process_entry(entry, category: str):
    """
    Single RSS entry ko process karo.
    Returns dict ya None (agar duplicate/irrelevant).
    """
    try:
        link  = entry.get("link", "")
        title = _clean_html(entry.get("title", ""))
        desc  = _clean_html(entry.get("summary", ""))

        if not link or not title:
            return None

        # Duplicate check
        if News.objects.filter(source_link=link).exists():
            return None

        # Relevance filter
        if not _is_relevant(title, desc):
            logger.debug("Skipping irrelevant: %s", title[:60])
            return None

        return {
            "link":     link,
            "title":    title,
            "desc":     desc,
            "category": category,
            "date":     _parse_date(entry),
        }

    except Exception as exc:
        logger.warning("Entry parse error: %s", exc)
        return None


def fetch_news(max_workers: int = 8) -> dict:
    """
    Main function — sab sources se news fetch karo.
    Returns: {"added": int, "skipped": int, "errors": int}
    """
    stats = {"added": 0, "skipped": 0, "errors": 0}

    # Step 1: RSS parse karo, valid entries collect karo
    pending = []   # list of dicts without image
    for source in RSS_SOURCES:
        try:
            feed = feedparser.parse(source["url"])
            logger.info(
                "RSS: %s — %d entries fetched",
                source["category"],
                len(feed.entries),
            )
            for entry in feed.entries[: source["limit"]]:
                result = _process_entry(entry, source["category"])
                if result:
                    pending.append(result)
                else:
                    stats["skipped"] += 1
        except Exception as exc:
            logger.error("RSS fetch error for %s: %s", source["url"], exc)
            stats["errors"] += 1

    if not pending:
        logger.info("No new entries to process.")
        return stats

    logger.info("Fetching images for %d new articles...", len(pending))

    # Step 2: Concurrent image extraction
    def _fetch_with_image(item):
        item["image"] = _extract_image(item["link"])
        return item

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(_fetch_with_image, item): item for item in pending}
        for future in as_completed(futures):
            try:
                item = future.result()
                News.objects.create(
                    title=item["title"],
                    description=item["desc"],
                    source_link=item["link"],
                    category=item["category"],
                    image=item["image"],
                    published_date=item["date"],
                )
                stats["added"] += 1
                logger.info("✓ Added: %s", item["title"][:60])
            except Exception as exc:
                logger.error("DB save error: %s", exc)
                stats["errors"] += 1

    logger.info(
        "fetch_news done — added: %d, skipped: %d, errors: %d",
        stats["added"], stats["skipped"], stats["errors"],
    )
    return stats
