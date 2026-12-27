
from pathlib import Path
import json

DATASET_DIR = Path("dataset")
ANNOTATIONS_FILE = DATASET_DIR / "annotations.json"

CLASSES = [
    "hero",
    "enemy",
    "ally",
    "minion",
    "turret",
    "monster"
]

def check_dataset():
    DATASET_DIR.mkdir(exist_ok=True)

    if not ANNOTATIONS_FILE.exists():
        data = {
            "classes": CLASSES,
            "images": []
        }

        ANNOTATIONS_FILE.write_text(
            json.dumps(data, indent=4),
            encoding="utf-8"
        )

    print("MLBB AI Training Dataset")
    print("Classes:", ", ".join(CLASSES))
    print("Dataset folder:", DATASET_DIR.resolve())
    print("Annotations:", ANNOTATIONS_FILE)
    print("Status: Ready for image labeling")

if __name__ == "__main__":
    check_dataset()
