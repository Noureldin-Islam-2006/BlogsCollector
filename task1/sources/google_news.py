"""
Fetches articles from Google News RSS feeds.
"""
import feedparser
import requests
from urllib.parse import urlparse
from ..models import make_article


def unwrap_google_news_url(google_url: str) -> str:
    """
    Resolves a Google News redirect URL to the real article URL.

    FIX: The old regex approach almost never worked because Google News
    uses encoded redirect URLs (e.g. CBMi...) with no readable 'url=' param.
    The correct approach is to simply follow the redirect — requests does
    this automatically with allow_redirects=True, and response.url gives
    us the final destination.
    """
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        response = requests.get(
            google_url,
            headers=headers,
            timeout=5,
            allow_redirects=True  # follow the redirect chain
        )
        return response.url  # final URL after all redirects
    except Exception:
        return google_url  # fallback: return original if anything fails


def fetch_google_news(url: str) -> list[dict]:
    """
    Fetches the top 10 articles from Google News for a given URL's domain.
    """
    try:
        domain = urlparse(url).netloc
        rss_url = f"https://news.google.com/rss/search?q=site:{domain}&hl=en&gl=US"
        feed = feedparser.parse(rss_url)

        articles = []
        for entry in feed.entries[:10]:
            # Unwrap the URL before creating the article object
            unwrapped_link = unwrap_google_news_url(entry.link)

            # FIX: entry.source.title crashes if the entry has no source field.
            # Use safe attribute access with a fallback instead.
            source_obj = getattr(entry, "source", None)
            source_name = getattr(source_obj, "title", "Google News") if source_obj else "Google News"

            article = make_article(
                title=entry.title,
                link=unwrapped_link,
                source_name=source_name,
                source_type="news",
                published=entry.published,
                origin_url=url,
                summary=entry.get('summary', ''),
            )
            articles.append(article)
        return articles

    except Exception as e:
        print(f"❌ google_news failed: {e}")
        return []


if __name__ == '__main__':
    test_url = "https://openai.com"
    articles = fetch_google_news(test_url)
    print(f"Found {len(articles)} articles from Google News for {test_url}")
    for art in articles:
        print(f"  - {art['title']} -> {art['link']}")