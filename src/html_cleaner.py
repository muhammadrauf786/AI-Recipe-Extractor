"""
Day 045 - AI Recipe Extractor
src/html_cleaner.py

Fetches recipe blogs and strips away heavy layouts to minimize token usage.
"""

import requests
from bs4 import BeautifulSoup

def clean_recipe_html(url: str) -> str:
    """Scrapes target URL and returns clean text content."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            print(f"⚠️ Failed to fetch page. Status: {response.status_code}")
            return ""
            
        soup = BeautifulSoup(response.content, "html.parser")
        
        # Decompose non-content blocks
        for s in soup(["script", "style", "nav", "footer", "header", "aside", "form", "iframe"]):
            s.decompose()
            
        # Collapse whitespace
        text = soup.get_text(separator=" ").strip()
        import re
        return re.sub(r"\s+", " ", text)
    except Exception as e:
        print(f"⚠️ Connection error fetching {url}: {e}")
        return ""
