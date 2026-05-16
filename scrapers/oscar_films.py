import requests
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database import get_collection
from datetime import datetime

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

def scrape():
    col = get_collection("oscar_films")
    col.drop()
    saved = 0

    print(">>> Scraping Oscar Winning Films from scrapethissite.com...")

    for year in range(2000, 2024):
        url = f"https://www.scrapethissite.com/pages/ajax-javascript/?ajax=true&year={year}"
        try:
            res = requests.get(url, headers=HEADERS, timeout=15)
            if res.status_code != 200:
                continue
            films = res.json()
            print(f"    Year {year}: Found {len(films)} films")

            for film in films:
                try:
                    doc = {
                        "source": "scrapethissite.com",
                        "title": film.get("title", "N/A").strip(),
                        "year": film.get("year", year),
                        "awards": int(film.get("awards", 0)),
                        "nominations": int(film.get("nominations", 0)),
                        "best_picture": film.get("best_picture", False),
                        "decade": (int(film.get("year", year)) // 10) * 10,
                        "scraped_at": datetime.now()
                    }
                    col.insert_one(doc)
                    saved += 1
                except:
                    continue

        except Exception as e:
            print(f"    Error for year {year}: {e}")
            continue

    print(f"    Total saved: {saved} Oscar films\n")
    return saved

if __name__ == "__main__":
    scrape()