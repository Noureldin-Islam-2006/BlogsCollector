"""
Fetches articles from Reddit.
"""
import requests
from urllib.parse import urlparse
from ..models import make_article

def fetch_reddit(url: str) -> list[dict]:
    """
    Fetches the top 10 articles from Reddit for a given URL's domain.
    """
    try:
        domain = urlparse(url).netloc
        api_url = "https://www.reddit.com/search.json"
        params = {"q": domain, "sort": "new", "limit": 10, "type": "link"}
        headers = {"User-Agent": "IntelligenceBot/1.0"}
        
        response = requests.get(api_url, params=params, headers=headers)
        
        if response.status_code != 200:
            print(f"❌ reddit failed: Status code {response.status_code}")
            return []

        data = response.json()
        articles = []
        for post in data["data"]["children"]:
            post_data = post["data"]
            article = make_article(
                title=post_data["title"],
                link=post_data["url"],
                source_name=f"r/{post_data['subreddit']}",
                source_type="forum",
                published=str(post_data["created_utc"]),
                origin_url=url,
                author=post_data.get("author", ""),
            )
            articles.append(article)
        return articles
    except Exception as e:
        print(f"❌ reddit failed: {e}")
        return []

if __name__ == '__main__':
    test_url = "https://openai.com"
    articles = fetch_reddit(test_url)
    print(f"Found {len(articles)} articles from Reddit for {test_url}")
    for art in articles:
        print(f"  - {art['title']}")
