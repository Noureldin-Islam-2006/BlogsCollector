"""
This module defines the data model for a unified article representation.
"""
from datetime import datetime


def make_article(
    title: str,
    link: str,
    source_name: str,
    source_type: str,
    published: str,
    origin_url: str,
    summary: str = "",
    author: str = ""
) -> dict:
    """
    Creates a unified article dictionary.
    All sources must use this function — never create article dicts manually.
    """
    return {
        "title": title,
        "link": link,
        "source_name": source_name,
        "source_type": source_type,   # "news" | "forum" | "blog"
        "published": published,
        "collected_at": datetime.now().isoformat(),
        "origin_url": origin_url,
        "summary": summary,           # short description (original from source)
        "full_text": "",              # populated by router after scraping
        "author": author,
    }