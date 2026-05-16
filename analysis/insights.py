import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database import get_collection
from datetime import datetime

DIVIDER = "=" * 65

def oscar_insights():
    print(f"\n{DIVIDER}")
    print("  INSIGHT 1 >> TOP 10 MOST AWARDED OSCAR FILMS")
    print(DIVIDER)
    col = get_collection("oscar_films")
    results = list(col.find(
        {"awards": {"$gt": 0}},
        {"title": 1, "year": 1, "awards": 1, "nominations": 1, "best_picture": 1}
    ).sort("awards", -1).limit(10))

    if results:
        for i, r in enumerate(results, 1):
            bp = "YES" if r.get("best_picture") else "NO"
            print(f"  {i:2}. {r.get('title','N/A'):45} | Year: {r.get('year','N/A')} | Awards: {r.get('awards',0):2} | Best Picture: {bp}")
    else:
        print("  No data available")

def oscar_by_decade():
    print(f"\n{DIVIDER}")
    print("  INSIGHT 2 >> OSCAR AWARDS COUNT BY DECADE")
    print(DIVIDER)
    col = get_collection("oscar_films")
    pipeline = [
        {"$match": {"awards": {"$gt": 0}}},
        {"$group": {
            "_id": "$decade",
            "total_awards": {"$sum": "$awards"},
            "total_films": {"$sum": 1},
            "avg_awards": {"$avg": "$awards"},
            "best_picture_count": {"$sum": {"$cond": ["$best_picture", 1, 0]}}
        }},
        {"$sort": {"_id": 1}}
    ]
    results = list(col.aggregate(pipeline))
    if results:
        for r in results:
            print(f"  {r['_id']}s | Films: {r['total_films']:3} | Total Awards: {r['total_awards']:4} | Avg: {r['avg_awards']:.1f} | Best Picture Winners: {r['best_picture_count']}")
    else:
        print("  No data available")

def tvshow_top_rated():
    print(f"\n{DIVIDER}")
    print("  INSIGHT 3 >> TOP 10 HIGHEST RATED TV SHOWS")
    print(DIVIDER)
    col = get_collection("tv_shows")
    results = list(col.find(
        {"rating_numeric": {"$ne": None, "$gt": 0}},
        {"name": 1, "rating_numeric": 1, "genres": 1, "network": 1, "status": 1}
    ).sort("rating_numeric", -1).limit(10))

    if results:
        for i, r in enumerate(results, 1):
            genres = ", ".join(r.get("genres", [])) or "N/A"
            print(f"  {i:2}. {r.get('name','N/A'):35} | Rating: {r.get('rating_numeric',0):.1f} | {genres[:25]:25} | {r.get('status','N/A')}")
    else:
        print("  No data available")

def tvshow_genres():
    print(f"\n{DIVIDER}")
    print("  INSIGHT 4 >> TOP 10 MOST POPULAR TV GENRES")
    print(DIVIDER)
    col = get_collection("tv_shows")
    pipeline = [
        {"$unwind": "$genres"},
        {"$group": {
            "_id": "$genres",
            "count": {"$sum": 1},
            "avg_rating": {"$avg": "$rating_numeric"}
        }},
        {"$sort": {"count": -1}},
        {"$limit": 10}
    ]
    results = list(col.aggregate(pipeline))
    if results:
        for i, r in enumerate(results, 1):
            avg = f"{r['avg_rating']:.1f}" if r.get("avg_rating") else "N/A"
            print(f"  {i:2}. {str(r['_id']):20} | Shows: {r['count']:4} | Avg Rating: {avg}")
    else:
        print("  No data available")

def schedule_insights():
    print(f"\n{DIVIDER}")
    print("  INSIGHT 5 >> TOP 10 MOST STREAMED SHOW GENRES (SCHEDULE)")
    print(DIVIDER)
    col = get_collection("tv_schedule")
    pipeline = [
        {"$unwind": "$show_genres"},
        {"$group": {
            "_id": "$show_genres",
            "episode_count": {"$sum": 1},
            "avg_runtime": {"$avg": "$runtime"}
        }},
        {"$sort": {"episode_count": -1}},
        {"$limit": 10}
    ]
    results = list(col.aggregate(pipeline))
    if results:
        for i, r in enumerate(results, 1):
            avg_rt = f"{r['avg_runtime']:.0f} min" if r.get("avg_runtime") else "N/A"
            print(f"  {i:2}. {str(r['_id']):20} | Episodes: {r['episode_count']:4} | Avg Runtime: {avg_rt}")
    else:
        print("  No data available")

def billboard_insights():
    print(f"\n{DIVIDER}")
    print("  INSIGHT 6 >> TOP 10 ARTISTS ON BILLBOARD CHARTS")
    print(DIVIDER)
    col = get_collection("billboard_charts")
    pipeline = [
        {"$match": {"artist": {"$ne": "N/A", "$ne": ""}}},
        {"$group": {
            "_id": "$artist",
            "total_appearances": {"$sum": 1},
            "best_position": {"$min": "$position"},
            "charts": {"$addToSet": "$chart"}
        }},
        {"$sort": {"total_appearances": -1}},
        {"$limit": 10}
    ]
    results = list(col.aggregate(pipeline))
    if results:
        for i, r in enumerate(results, 1):
            charts = ", ".join(r.get("charts", []))
            print(f"  {i:2}. {str(r['_id']):35} | Appearances: {r['total_appearances']:3} | Best Position: #{r['best_position']} | Charts: {charts}")
    else:
        print("  No data available")

def summary():
    print(f"\n{DIVIDER}")
    print("  INSIGHT 7 >> TOTAL DATABASE SUMMARY")
    print(DIVIDER)
    collections = ["oscar_films", "tv_shows", "tv_schedule", "billboard_charts"]
    sources = [
        "scrapethissite.com  (Oscar Films 2000-2023)",
        "api.tvmaze.com      (TV Shows)",
        "api.tvmaze.com      (TV Schedule 2024-2025)",
        "billboard.com       (Music Charts)"
    ]
    total = 0
    for col_name, source in zip(collections, sources):
        count = get_collection(col_name).count_documents({})
        total += count
        print(f"  {source:50} >> {count:5} records")
    print(f"\n  {'TOTAL RECORDS IN DATABASE':50} >> {total:5}")
    print(f"  {'REPORT GENERATED AT':50} >> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

def run_all():
    print(f"\n{DIVIDER}")
    print("  ENTERTAINMENT & MEDIA ANALYZER")
    print("  Data Management Project -- SRH University Hamburg")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(DIVIDER)

    oscar_insights()
    oscar_by_decade()
    tvshow_top_rated()
    tvshow_genres()
    schedule_insights()
    billboard_insights()
    summary()

    print(f"\n{DIVIDER}")
    print("  ALL INSIGHTS GENERATED SUCCESSFULLY")
    print(DIVIDER + "\n")

if __name__ == "__main__":
    run_all()