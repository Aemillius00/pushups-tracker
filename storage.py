import json
import os
from pathlib import Path

DATA_DIR = Path(os.getenv("FLET_APP_STORAGE_DATA") or ".")
SAVE_FILE = DATA_DIR / "progress.json"
BG_FILE = DATA_DIR / "background.img"


def save_progress(coins: int, filled: list) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    data = {
        "coins": coins,
        "filled": filled,
    }
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f)


def load_progress() -> dict:
    if not SAVE_FILE.exists():
        return {"coins": 0, "filled": []}

    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return {
                "coins": data.get("coins", 0),
                "filled": data.get("filled", []),
            }
    except (json.JSONDecodeError, OSError):
        return {"coins": 0, "filled": []}

def save_background(image_bytes: bytes) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    BG_FILE.write_bytes(image_bytes)


def load_background() -> bytes | None:
    if BG_FILE.exists():
        return BG_FILE.read_bytes()
    return None


def clear_background() -> None:
    if BG_FILE.exists():
        BG_FILE.unlink()