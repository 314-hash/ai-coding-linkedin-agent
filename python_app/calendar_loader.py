import re
import random
from pathlib import Path
from typing import Dict, List, Any


BASE_DIR = Path(__file__).parent
CALENDAR_FILE = BASE_DIR / "data" / "content_calendar.md"


def load_calendar_text() -> str:
    if not CALENDAR_FILE.exists():
        raise FileNotFoundError(
            f"content_calendar.md not found. Expected path: {CALENDAR_FILE}"
        )

    text = CALENDAR_FILE.read_text(encoding="utf-8")

    if not text.strip():
        raise ValueError("content_calendar.md exists but is empty.")

    return text


def parse_content_calendar() -> Dict[int, List[Dict[str, str]]]:
    text = load_calendar_text()

    calendar: Dict[int, List[Dict[str, str]]] = {}

    day_pattern = r"#{1,6}\s*\**Day\s+(\d+)\**"
    day_matches = list(re.finditer(day_pattern, text, flags=re.IGNORECASE))

    if not day_matches:
        raise ValueError("No Day sections found. Use headings like: ## **Day 1**")

    for index, match in enumerate(day_matches):
        day_number = int(match.group(1))

        start = match.end()
        end = day_matches[index + 1].start() if index + 1 < len(day_matches) else len(text)

        block = text[start:end]

        post_pattern = r"\d+\.\s+\**(Frontend|Backend|Blockchain):\**\s+(.*)"
        found_posts = re.findall(post_pattern, block, flags=re.IGNORECASE)

        posts = []

        for category, topic in found_posts:
            posts.append({
                "category": category.capitalize(),
                "topic": topic.strip()
            })

        if posts:
            calendar[day_number] = posts

    if not calendar:
        raise ValueError(
            "Day sections were found, but no Frontend/Backend/Blockchain posts were parsed."
        )

    return calendar


def get_day_posts(day: int) -> List[Dict[str, str]]:
    calendar = parse_content_calendar()

    if day not in calendar:
        available_days = list(calendar.keys())
        raise ValueError(f"Day {day} not found. Available days: {available_days}")

    return calendar[day]


def get_all_calendar() -> Dict[int, List[Dict[str, str]]]:
    return parse_content_calendar()


def get_flat_calendar_items() -> List[Dict[str, Any]]:
    calendar = parse_content_calendar()
    items = []

    for day, posts in calendar.items():
        for post in posts:
            items.append({
                "day": day,
                "category": post["category"],
                "topic": post["topic"]
            })

    return items


def get_random_calendar_item() -> Dict[str, Any]:
    items = get_flat_calendar_items()

    if not items:
        raise ValueError("No calendar items found.")

    return random.choice(items)