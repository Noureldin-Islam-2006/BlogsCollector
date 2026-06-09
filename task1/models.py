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
    """
    return {
        "title": title,
        "link": link,
        "source_name": source_name,
        "source_type": source_type,
        "published": published,
        "collected_at": datetime.now().isoformat(),
        "origin_url": origin_url,
        "summary": summary,
        "author": author,
    }
