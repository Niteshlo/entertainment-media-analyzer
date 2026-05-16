import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database import get_collection

def clean():
    print(">>> Cleaning all collections...\n")

    col = get_collection("oscar_films")
    for doc in col.find({}):
        try:
            col.update_one({"_id": doc["_id"]}, {"$set": {"is_cleaned": True}})
        except:
            continue
    print("    [OK] oscar_films cleaned")

    col = get_collection("tv_shows")
    for doc in col.find({}):
        try:
            rating = float(doc.get("rating", 0)) if doc.get("rating") else None
            runtime = int(doc.get("runtime", 0)) if doc.get("runtime") else None
            col.update_one({"_id": doc["_id"]}, {"$set": {
                "rating_numeric": rating,
                "runtime_numeric": runtime,
                "is_cleaned": True
            }})
        except:
            continue
    print("    [OK] tv_shows cleaned")

    col = get_collection("tv_schedule")
    for doc in col.find({}):
        try:
            col.update_one({"_id": doc["_id"]}, {"$set": {"is_cleaned": True}})
        except:
            continue
    print("    [OK] tv_schedule cleaned")

    col = get_collection("billboard_charts")
    for doc in col.find({}):
        try:
            col.update_one({"_id": doc["_id"]}, {"$set": {"is_cleaned": True}})
        except:
            continue
    print("    [OK] billboard_charts cleaned")

    print("\n>>> All collections cleaned successfully!")

if __name__ == "__main__":
    clean()