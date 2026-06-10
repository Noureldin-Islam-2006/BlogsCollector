"""
This module routes URLs to different news and blog sources and collects articles.
"""
import time
from .sources import google_news, newsapi, reddit, hackernews
from .extractor import extract_text


def route(urls: list[str]) -> list[dict]:
    """
    Routes a list of URLs to all available sources and returns a unified list of articles.
    """
    all_articles = []
    seen_links = set()
    for url in urls:
        print(f"\n🔎 Searching for {url}...")
        sources = {
            "Google News": google_news.fetch_google_news,
            "NewsAPI":     newsapi.fetch_newsapi,
            "Reddit":      reddit.fetch_reddit,
            "HackerNews":  hackernews.fetch_hackernews,
        }

        for name, fetch_func in sources.items():
            try:
                articles_from_source = fetch_func(url)
                if articles_from_source:
                    print(f"✅ {name}: {len(articles_from_source)} articles")
                    # Now, extract the text for each article
                    for article in articles_from_source:
                        if article.get("link", "") in seen_links:
                            continue
                        seen_links.add(article["link"])

                        print(f"    - Extracting text from: {article['link'][:70]}...")
                        article['full_text'] = extract_text(article['link'])
                        # Be a polite scraper: wait a little between requests
                        time.sleep(0.5)
                    all_articles.extend(articles_from_source)
                # If no articles, we don't print a success message.
            except Exception as e:
                print(f"  ❌ {name} failed: {e}")

    return all_articles


if __name__ == "__main__":
    test_urls = ["https://openai.com", "https://deepmind.google"]
    articles = route(test_urls)
    print(f"\n📦 Total: {len(articles)} articles")

    # Verification checks
    for a in articles:
        for key, val in a.items():
            assert val is not None, f"None found in {key} for article {a['link']}"

    print("\n✅ Verification complete: No None values found in articles.")

    unique_links = set()
    duplicate_links = set()
    for a in articles:
        if a['link'] in unique_links:
            duplicate_links.add(a['link'])
        unique_links.add(a['link'])

    if not duplicate_links:
        print("✅ Verification complete: No duplicate links found.")
    else:
        print(f"❌ Verification failed: Found {len(duplicate_links)} duplicate links.")
        for link in duplicate_links:
            print(f"  - {link}")


    for a in articles[:5]:
        print(f"\n  Title: {a['title']}")
        print(f"  Source: {a['source_name']} ({a['source_type']})")
        print(f"  Link: {a['link']}")
        summary_preview = (a['summary'][:200].strip() + '...') if a['summary'] else 'No summary available.'
        print(f"  Summary: {summary_preview}")
        full_text_preview = (a['full_text'][:200].strip() + '...') if a['full_text'] else 'No full text available.'
        print(f"  Full Text: {full_text_preview}")