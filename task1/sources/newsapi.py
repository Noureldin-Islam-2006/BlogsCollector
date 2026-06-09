"""
Fetches articles from NewsAPI.
"""
import os
import requests
from urllib.parse import urlparse
from dotenv import load_dotenv
from ..models import make_article

load_dotenv()

def fetch_newsapi(url: str) -> list[dict]:
    """
    Fetches the top 10 articles from NewsAPI for a given URL's domain.
    """
    try:
        api_key = os.getenv("NEWSAPI_KEY")
        if not api_key:
            print("❌ newsapi failed: NEWSAPI_KEY not found in .env")
            return []

        domain = urlparse(url).netloc
        api_url = "https://newsapi.org/v2/everything"
        params = {
            "domains": domain,
            "sortBy": "publishedAt",
            "language": "en",
            "pageSize": 10,
            "apiKey": api_key,
        }
        response = requests.get(api_url, params=params)
        data = response.json()

        if data.get("status") != "ok":
            print(f"❌ newsapi failed: {data.get('message')}")
            return []

        articles = []
        for entry in data.get("articles", []):
            article = make_article(
                title=entry["title"],
                link=entry["url"],
                source_name=entry["source"]["name"],
                source_type="news",
                published=entry["publishedAt"],
                origin_url=url,
                summary=entry.get("description", ""),
                author=entry.get("author", ""),
            )
            articles.append(article)
        return articles
    except Exception as e:
        print(f"❌ newsapi failed: {e}")
        return []

if __name__ == '__main__':
    test_url = "https://openai.com"
    articles = fetch_newsapi(test_url)
    print(f"Found {len(articles)} articles from NewsAPI for {test_url}")
    for art in articles:
        print(f"  - {art['title']}")
