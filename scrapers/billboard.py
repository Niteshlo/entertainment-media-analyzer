import requests
from bs4 import BeautifulSoup
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database import get_collection
from datetime import datetime

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml",
}

CHARTS = [
    ("https://www.billboard.com/charts/hot-100/", "Hot 100"),
    ("https://www.billboard.com/charts/billboard-200/", "Billboard 200"),
    ("https://www.billboard.com/charts/artist-100/", "Artist 100"),
]

def scrape():
    col = get_collection("billboard_charts")
    col.drop()
    saved = 0

    print(">>> Scraping Billboard Charts from billboard.com...")

    for url, chart_name in CHARTS:
        try:
            res = requests.get(url, headers=HEADERS, timeout=20)
            soup = BeautifulSoup(res.text, "lxml")

            titles = soup.find_all("h3", id="title-of-a-story")
            artists = soup.find_all("span", class_=lambda x: x and "a-no-trucate" in str(x))

            print(f"    Chart '{chart_name}': Found {len(titles)} entries")

            for i, title_tag in enumerate(titles[:100], 1):
                try:
                    title = title_tag.get_text(strip=True)
                    artist = artists[i-1].get_text(strip=True) if i-1 < len(artists) else "N/A"

                    if not title:
                        continue

                    doc = {
                        "source": "billboard.com",
                        "chart": chart_name,
                        "position": i,
                        "title": title,
                        "artist": artist,
                        "scraped_at": datetime.now()
                    }
                    col.insert_one(doc)
                    saved += 1

                except:
                    continue

        except Exception as e:
            print(f"    Error for {chart_name}: {e}")
            continue

    print(f"    Total saved: {saved} chart entries\n")
    return saved

if __name__ == "__main__":
    scrape()