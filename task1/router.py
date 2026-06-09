"""
This module routes URLs to different news and blog sources and collects articles.
"""
from sources import google_news, newsapi, reddit, hackernews

def route(urls: list[str]) -> list[dict]:
    """
    Routes a list of URLs to all available sources and returns a unified list of articles.
    """
    all_articles = []
    for url in urls:
        print(f"\\n🔎 Searching for {url}...")
        sources = {
            "google_news": google_news.fetch_google_news,
            "newsapi": newsapi.fetch_newsapi,
            "reddit": reddit.fetch_reddit,
            "hackernews": hackernews.fetch_hackernews,
        }

        for name, fetch_func in sources.items():
            try:
                articles = fetch_func(url)
                if articles:
                    print(f"✅ {name}: {len(articles)} articles")
                    all_articles.extend(articles)
                # If no articles, we don't print a success message.
                # The fetch function itself should print an error if it fails.
            except Exception as e:
                print(f"❌ {name} failed: {e}")
    
    return all_articles

if __name__ == "__main__":
    test_urls = ["https://openai.com", "https://deepmind.google"]
    articles = route(test_urls)
    print(f"\\n📦 Total: {len(articles)} articles")
    for a in articles[:5]:
        print(f"\\n  Title: {a['title']}")
        print(f"  Source: {a['source_name']} ({a['source_type']})")
        print(f"  Link: {a['link']}")
