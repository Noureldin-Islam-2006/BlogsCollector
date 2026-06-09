"""
This module routes URLs to different news and blog sources and collects articles.
"""
from .sources import google_news, newsapi, reddit, hackernews
from .extractor import extract_text
import time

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
                articles_from_source = fetch_func(url)
                if articles_from_source:
                    print(f"✅ {name}: {len(articles_from_source)} articles")
                    # Now, extract the text for each article
                    for article in articles_from_source:
                        print(f"    - Extracting text from: {article['link'][:70]}...")
                        article['summary'] = extract_text(article['link'])
                        # Be a polite scraper: wait a little between requests
                        time.sleep(0.5)
                    all_articles.extend(articles_from_source)
                # If no articles, we don't print a success message.
                # The fetch function itself should print an error if it fails.
            except Exception as e:
                print(f"❌ {name} failed: {e}")
    
    return all_articles

if __name__ == "__main__":
    test_urls = ["https://openai.com", "https://deepmind.google"]
    articles = route(test_urls)
    print(f"\n📦 Total: {len(articles)} articles")
    for a in articles[:5]:
        print(f"\n  Title: {a['title']}")
        print(f"  Source: {a['source_name']} ({a['source_type']})")
        print(f"  Link: {a['link']}")
        summary_preview = (a['summary'][:200].strip() + '...') if a['summary'] else 'No summary available.'
        print(f"  Summary: {summary_preview}")
