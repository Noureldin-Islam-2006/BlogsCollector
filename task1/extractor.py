"""
This module extracts the main text content from a given URL.
"""
import requests
from bs4 import BeautifulSoup

def extract_text(url: str) -> str:
    """
    Fetches a URL and extracts the main text content from the HTML.
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        # Allow requests to follow redirects, which is crucial for Google News links
        response = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
        response.raise_for_status()  # Raise an exception for bad status codes

        # After potential redirects, we need the final URL
        final_url = response.url

        soup = BeautifulSoup(response.content, 'lxml')

        # A simple but effective strategy: join all paragraph texts.
        # This avoids noisy sidebars, headers, and footers.
        paragraphs = soup.find_all('p')
        
        # Join the text from all paragraphs into a single string
        full_text = '\\n'.join(p.get_text() for p in paragraphs)
        
        return full_text.strip()

    except requests.RequestException as e:
        print(f"⚠️  Could not fetch {url}: {e}")
        return ""
    except Exception as e:
        print(f"⚠️  Failed to extract text from {url}: {e}")
        return ""

if __name__ == '__main__':
    # Test with a live article URL
    test_url = "https://www.theverge.com/2024/5/13/24155445/openai-gpt-4o-new-model-launch-features"
    print(f"Extracting text from: {test_url}\\n")
    text = extract_text(test_url)
    print(text[:500] + "...")
