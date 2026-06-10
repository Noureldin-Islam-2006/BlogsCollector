"""
Fetches articles from Hacker News (via Algolia API).
"""
import requests
from urllib.parse import urlparse
from ..models import make_article


def fetch_hackernews(url: str) -> list[dict]:
    """
    Fetches the top 10 stories from Hacker News for a given URL's domain.
    """
    try:
        domain = urlparse(url).netloc
        api_url = "https://hn.algolia.com/api/v1/search"
        params = {"query": domain, "tags": "story", "hitsPerPage": 10}

        response = requests.get(api_url, params=params)

        if response.status_code != 200:
            print(f"❌ hackernews failed: Status code {response.status_code}")
            return []

        data = response.json()
        articles = []
        for hit in data.get("hits", []):
            title = hit.get("title") or ""
            if not title:
                continue
            
            link = hit.get("url") or f"https://news.ycombinator.com/item?id={hit['objectID']}"
            article = make_article(
                title=title,
                link=link,
                source_name="HackerNews",
                source_type="forum",
                published=str(hit.get("created_at_i", "")),
                origin_url=url,
                author=hit.get("author", ""),
            )
            articles.append(article)
        return articles

    except Exception as e:
        print(f"❌ hackernews failed: {e}")
        return []


if __name__ == "__main__":
    test_url = "https://openai.com"
    articles = fetch_hackernews(test_url)
    print(f"Found {len(articles)} articles from Hacker News for {test_url}")
    for art in articles:
        print(f"  - {art['title']}")