import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import requests
from app.db import SessionLocal
from app.models import RawStory

BASE_URL = "https://hacker-news.firebaseio.com/v0"
TOP_STORIES_LIMIT = 100


def fetch_top_story_ids():
    response = requests.get(f"{BASE_URL}/topstories.json")
    response.raise_for_status()
    return response.json()[:TOP_STORIES_LIMIT]


def fetch_story(story_id):
    response = requests.get(f"{BASE_URL}/item/{story_id}.json")
    response.raise_for_status()
    return response.json()


def ingest():
    session = SessionLocal()
    rows_fetched = 0

    try:
        story_ids = fetch_top_story_ids()

        for story_id in story_ids:
            data = fetch_story(story_id)

            if not data:
                continue

            raw = RawStory(
                story_id   = data.get("id"),
                title      = data.get("title"),
                url        = data.get("url"),
                score      = data.get("score"),
                by         = data.get("by"),
                descendants = data.get("descendants"),
                time       = data.get("time"),
            )

            session.add(raw)
            rows_fetched += 1

        session.commit()
        print(f"Ingested {rows_fetched} stories into raw_stories")
        return rows_fetched

    except Exception as e:
        session.rollback()
        print(f"Ingest failed: {e}")
        raise

    finally:
        session.close()


if __name__ == "__main__":
    ingest()