import json
import os

FILE_NAME = "progress.json"


def load_progress():
    if not os.path.exists(FILE_NAME):
        return {}

    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_progress(name, deck_name, score, total):
    progress = load_progress()

    if name not in progress:
        progress[name] = {
            "attempts": 0,
            "best_score": 0,
            "history": []
        }

    progress[name]["attempts"] += 1

    if score > progress[name]["best_score"]:
        progress[name]["best_score"] = score

    percentage = (score / total) * 100

    progress[name]["history"].append({
        "deck": deck_name,
        "score": score,
        "total": total,
        "percentage": round(percentage, 2)
    })

    with open(FILE_NAME, "w") as file:
        json.dump(progress, file, indent=4)