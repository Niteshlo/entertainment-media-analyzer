import requests
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database import get_collection
from datetime import datetime

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

def scrape():
    col = get_collection("tv_shows")
    col.drop()
    saved = 0

    print(">>> Scraping TV Shows from api.tvmaze.com...")

    for page in range(0, 10):
        url = f"https://api.tvmaze.com/shows?page={page}"
        try:
            res = requests.get(url, headers=HEADERS, timeout=15)
            if res.status_code != 200:
                break

            shows = res.json()
            print(f"    Page {page+1}: Found {len(shows)} shows")

            for show in shows:
                try:
                    rating = show.get("rating", {})
                    network = show.get("network") or show.get("webChannel") or {}
                    schedule = show.get("schedule", {})

                    doc = {
                        "source": "api.tvmaze.com",
                        "name": show.get("name", "N/A"),
                        "type": show.get("type", "N/A"),
                        "language": show.get("language", "N/A"),
                        "genres": show.get("genres", []),
                        "status": show.get("status", "N/A"),
                        "runtime": show.get("runtime", None),
                        "rating": rating.get("average", None),
                        "network": network.get("name", "N/A") if network else "N/A",
                        "country": network.get("country", {}).get("name", "N/A") if network and network.get("country") else "N/A",
                        "premiered": show.get("premiered", "N/A"),
                        "schedule_days": schedule.get("days", []),
                        "scraped_at": datetime.now()
                    }
                    col.insert_one(doc)
                    saved += 1
                except:
                    continue

        except Exception as e:
            print(f"    Error on page {page}: {e}")
            continue

    print(f"    Total saved: {saved} TV shows\n")
    return saved

if __name__ == "__main__":
    scrape()