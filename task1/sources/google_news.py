"""
Fetches articles from Google News RSS feeds.
"""
import feedparser
from urllib.parse import urlparse
from models import make_article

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
            article = make_article(
                title=entry.title,
                link=entry.link,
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
        print(f"  - {art['title']}")
