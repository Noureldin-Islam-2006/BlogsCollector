"""
Fetches articles from Google News RSS feeds.
"""
import feedparser
from urllib.parse import urlparse, unquote, parse_qs
from ..models import make_article
import re

def unwrap_google_news_url(url: str) -> str:
    """
    Extracts the real article URL from a Google News redirect URL.
    """
    # The real URL is often in the 'url' query parameter
    parsed_url = urlparse(url)
    if parsed_url.hostname == 'news.google.com':
        # A common pattern is a long, encoded path segment
        match = re.search(r'articles/(.*?)\?.*', url)
        if match:
            try:
                # This part is tricky and can change, but often involves base64-like decoding
                # or simply finding a URL within the mess. A simpler regex is more robust.
                # A more direct approach is often needed if the format is complex.
                # For now, we look for a simpler pattern if available.
                # Let's try to find a URL encoded inside another URL.
                if 'url=' in url:
                     return url.split('url=')[1]
            except Exception:
                pass # Fallback to the original url if unwrapping fails
    return url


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
            article = make_article(
                title=entry.title,
                link=unwrapped_link,
                source_name=entry.source.title,
                source_type="news",
                published=entry.published,
                origin_url=url,
                summary=entry.get('summary', '')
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
