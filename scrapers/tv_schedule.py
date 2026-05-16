import requests
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database import get_collection
from datetime import datetime, timedelta

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

DATES = [
    "2024-01-01",
    "2024-03-15",
    "2024-06-01",
    "2024-09-01",
    "2024-12-01",
    "2025-01-01",
    "2025-03-15",
    "2025-06-01",
]

def scrape():
    col = get_collection("tv_schedule")
    col.drop()
    saved = 0

    print(">>> Scraping TV Schedule from api.tvmaze.com...")

    for date in DATES:
        url = f"https://api.tvmaze.com/schedule/web?date={date}"
        try:
            res = requests.get(url, headers=HEADERS, timeout=15)
            if res.status_code != 200:
                continue

            episodes = res.json()
            print(f"    Date {date}: Found {len(episodes)} episodes")

            for ep in episodes:
                try:
                    show = ep.get("_embedded", {}).get("show", {}) or {}
                    rating = ep.get("rating", {}) or {}
                    network = show.get("webChannel") or show.get("network") or {}

                    doc = {
                        "source": "api.tvmaze.com",
                        "episode_name": ep.get("name", "N/A"),
                        "season": ep.get("season", None),
                        "episode_number": ep.get("number", None),
                        "airdate": ep.get("airdate", "N/A"),
                        "runtime": ep.get("runtime", None),
                        "rating": rating.get("average", None),
                        "show_name": show.get("name", "N/A"),
                        "show_type": show.get("type", "N/A"),
                        "show_genres": show.get("genres", []),
                        "show_language": show.get("language", "N/A"),
                        "network": network.get("name", "N/A") if network else "N/A",
                        "scraped_at": datetime.now()
                    }
                    col.insert_one(doc)
                    saved += 1
                except:
                    continue

        except Exception as e:
            print(f"    Error for date {date}: {e}")
            continue

    print(f"    Total saved: {saved} TV schedule entries\n")
    return saved

if __name__ == "__main__":
    scrape()