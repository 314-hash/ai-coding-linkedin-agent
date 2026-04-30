from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
import random

from calendar_loader import get_day_posts, get_flat_calendar_items
from post_generator import generate_post_from_calendar_item
from content_state import (
    load_queue,
    save_queue,
    is_content_posted,
    is_content_queued,
    make_content_key,
    add_notification,
)


scheduler = BackgroundScheduler()


def get_current_challenge_day() -> int:
    today = datetime.now().day
    return min(today, 30)


def find_random_not_posted_content():
    items = get_flat_calendar_items()

    random.shuffle(items)

    for item in items:
        day = int(item["day"])
        category = str(item["category"])
        topic = str(item["topic"])

        if not is_content_posted(day, category, topic) and not is_content_queued(day, category, topic):
            return item

    return None


def queue_single_content(day: int, category: str, topic: str):
    queue = load_queue()
    content_key = make_content_key(day, category, topic)

    if is_content_posted(day, category, topic):
        notification = add_notification(
            message=f"Content already posted: Day {day} - {category} - {topic}. Generating random not-posted content instead.",
            level="warning"
        )

        replacement = find_random_not_posted_content()

        if not replacement:
            add_notification(
                message="No unused content remains in the 30-day calendar.",
                level="error"
            )
            return {
                "status": "already_posted_no_replacement",
                "notification": notification
            }

        return queue_single_content(
            day=int(replacement["day"]),
            category=str(replacement["category"]),
            topic=str(replacement["topic"])
        )

    if is_content_queued(day, category, topic):
        notification = add_notification(
            message=f"Content already exists in queue: Day {day} - {category} - {topic}. Generating random not-queued content instead.",
            level="warning"
        )

        replacement = find_random_not_posted_content()

        if not replacement:
            add_notification(
                message="No unused or unqueued content remains in the 30-day calendar.",
                level="error"
            )
            return {
                "status": "already_queued_no_replacement",
                "notification": notification
            }

        return queue_single_content(
            day=int(replacement["day"]),
            category=str(replacement["category"]),
            topic=str(replacement["topic"])
        )

    item = {
        "category": category,
        "topic": topic
    }

    generated_post = generate_post_from_calendar_item(item, day)

    queue_item = {
        "id": len(queue) + 1,
        "content_key": content_key,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "day": day,
        "category": category,
        "topic": topic,
        "platform": "LinkedIn",
        "status": "pending_review",
        "post": generated_post
    }

    queue.append(queue_item)
    save_queue(queue)

    return {
        "status": "queued",
        "item": queue_item
    }


def queue_posts_for_day(day: int):
    posts = get_day_posts(day)
    results = []

    for item in posts:
        result = queue_single_content(
            day=day,
            category=item["category"],
            topic=item["topic"]
        )
        results.append(result)

    return results


def queue_random_not_posted_content():
    replacement = find_random_not_posted_content()

    if not replacement:
        notification = add_notification(
            message="No unused content remains. All calendar items are already posted or queued.",
            level="error"
        )

        return {
            "status": "no_unused_content",
            "notification": notification
        }

    return queue_single_content(
        day=int(replacement["day"]),
        category=str(replacement["category"]),
        topic=str(replacement["topic"])
    )


def auto_queue_today_posts():
    day = get_current_challenge_day()
    results = queue_posts_for_day(day)

    add_notification(
        message=f"Daily automation completed. Checked Day {day} and queued available non-repeated posts.",
        level="success"
    )

    print(f"Daily automation checked Day {day}. Results: {results}")


def start_scheduler():
    if scheduler.running:
        return

    scheduler.add_job(
        auto_queue_today_posts,
        "cron",
        hour=9,
        minute=0,
        id="daily_ai_coding_calendar_posts",
        replace_existing=True,
    )

    scheduler.start()