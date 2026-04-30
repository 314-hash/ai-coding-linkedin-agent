import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any


BASE_DIR = Path(__file__).parent

QUEUE_FILE = BASE_DIR / "content_queue.json"
POSTED_HISTORY_FILE = BASE_DIR / "posted_history.json"
NOTIFICATIONS_FILE = BASE_DIR / "notifications.json"


def read_json_file(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        path.write_text("[]", encoding="utf-8")
        return []

    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        path.write_text("[]", encoding="utf-8")
        return []


def write_json_file(path: Path, data: List[Dict[str, Any]]) -> None:
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


def load_queue() -> List[Dict[str, Any]]:
    return read_json_file(QUEUE_FILE)


def save_queue(queue: List[Dict[str, Any]]) -> None:
    write_json_file(QUEUE_FILE, queue)


def load_posted_history() -> List[Dict[str, Any]]:
    return read_json_file(POSTED_HISTORY_FILE)


def save_posted_history(history: List[Dict[str, Any]]) -> None:
    write_json_file(POSTED_HISTORY_FILE, history)


def load_notifications() -> List[Dict[str, Any]]:
    return read_json_file(NOTIFICATIONS_FILE)


def save_notifications(notifications: List[Dict[str, Any]]) -> None:
    write_json_file(NOTIFICATIONS_FILE, notifications)


def make_content_key(day: int, category: str, topic: str) -> str:
    return f"day-{day}|{category.lower().strip()}|{topic.lower().strip()}"


def is_content_posted(day: int, category: str, topic: str) -> bool:
    key = make_content_key(day, category, topic)
    history = load_posted_history()

    return any(item.get("content_key") == key for item in history)


def is_content_queued(day: int, category: str, topic: str) -> bool:
    key = make_content_key(day, category, topic)
    queue = load_queue()

    return any(item.get("content_key") == key for item in queue)


def add_notification(message: str, level: str = "info") -> Dict[str, Any]:
    notifications = load_notifications()

    item = {
        "id": len(notifications) + 1,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "level": level,
        "message": message,
        "read": False
    }

    notifications.append(item)
    save_notifications(notifications)

    return item


def mark_notification_read(notification_id: int) -> Dict[str, Any] | None:
    notifications = load_notifications()

    for item in notifications:
        if item["id"] == notification_id:
            item["read"] = True
            save_notifications(notifications)
            return item

    return None


def add_to_posted_history(queue_item: Dict[str, Any]) -> Dict[str, Any]:
    history = load_posted_history()

    content_key = queue_item["content_key"]

    existing = next(
        (item for item in history if item.get("content_key") == content_key),
        None
    )

    if existing:
        return existing

    posted_item = {
        "id": len(history) + 1,
        "posted_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "content_key": content_key,
        "day": queue_item["day"],
        "category": queue_item["category"],
        "topic": queue_item["topic"],
        "platform": queue_item.get("platform", "LinkedIn"),
        "post": queue_item["post"]
    }

    history.append(posted_item)
    save_posted_history(history)

    return posted_item