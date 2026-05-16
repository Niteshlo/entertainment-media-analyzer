from scrapers.oscar_films import scrape as scrape_oscars
from scrapers.tv_shows import scrape as scrape_tv
from scrapers.tv_schedule import scrape as scrape_schedule
from scrapers.billboard import scrape as scrape_billboard
from analysis.cleaner import clean
from analysis.insights import run_all
from datetime import datetime

if __name__ == "__main__":
    print("=" * 65)
    print("  ENTERTAINMENT & MEDIA ANALYZER")
    print("  Data Collection & Analysis Pipeline")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 65)

    print("\n[PHASE 1] SCRAPING DATA FROM 4 SOURCES")
    print("-" * 65)
    scrape_oscars()
    scrape_tv()
    scrape_schedule()
    scrape_billboard()

    print("\n[PHASE 2] CLEANING & PROCESSING DATA")
    print("-" * 65)
    clean()

    print("\n[PHASE 3] GENERATING BUSINESS INSIGHTS")
    print("-" * 65)
    run_all()

    print(f"\nPipeline finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")