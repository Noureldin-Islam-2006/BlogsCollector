"""
This module extracts the main text content from a given URL.
"""
import requests
from bs4 import BeautifulSoup


def extract_text(url: str) -> str:
    """
    Fetches a URL and extracts the main text content from the HTML.
    Returns empty string on any failure — never crashes.
    """
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/91.0.4472.124 Safari/537.36"
            )
        }
        # allow_redirects=True is critical for Google News and other redirect URLs
        response = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
        response.raise_for_status()  # Raise an exception for bad status codes

        soup = BeautifulSoup(response.content, "lxml")

        # Remove script and style tags — they add noise
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        # Join all paragraph texts — avoids sidebars and menus
        paragraphs = soup.find_all("p")
        full_text = "\n".join(p.get_text() for p in paragraphs)

        return full_text.strip()

    except requests.RequestException as e:
        print(f"⚠️  Could not fetch {url}: {e}")
        return ""
    except Exception as e:
        print(f"⚠️  Failed to extract text from {url}: {e}")
        return ""


if __name__ == "__main__":
    test_url = "https://www.theverge.com/2024/5/13/24155445/openai-gpt-4o-new-model-launch-features"
    print(f"Extracting text from: {test_url}\n")
    text = extract_text(test_url)
    print(text[:500] + "...")