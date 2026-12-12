"""Fetch posts from the JSONPlaceholder API and save them as JSON."""

import asyncio
import json
from pathlib import Path
from datetime import datetime
import httpx

API_URL = "https://jsonplaceholder.typicode.com/posts"
OUTPUT_FILE = Path(__file__).parent / "data" / f"posts{datetime.now().strftime('%Y%m%d%H%M%S')}.json"


async def ansh_fetch_data(url: str) -> list[dict]:
    """Send an async GET request and return the parsed JSON body."""
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.get(url)
        # Raise an exception for 4xx/5xx responses
        response.raise_for_status()
        return response.json()


def ansh_save_data(data: list[dict], file_path: Path) -> None:
    """Write the data to a JSON file, creating the folder if needed."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


async def ansh_main() -> None:
    """Fetch the posts and save them to disk."""
    posts = await ansh_fetch_data(API_URL)
    ansh_save_data(posts, OUTPUT_FILE)
    print(f"Saved {len(posts)} posts to {OUTPUT_FILE}")


if __name__ == "__main__":
    asyncio.run(ansh_main())
