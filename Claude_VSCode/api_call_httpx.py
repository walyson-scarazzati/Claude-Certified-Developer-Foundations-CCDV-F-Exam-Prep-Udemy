"""
Example script demonstrating how to make an API call using httpx.

Install dependency first (if not already installed):
    pip install httpx

Replace PLACEHOLDER_URL / PLACEHOLDER_API_KEY with real values before use.
"""

import httpx

# --- Configuration -----------------------------------------------------
API_URL = "https://api.example.com/v1/resource"  # <-- placeholder URL
API_KEY = "YOUR_API_KEY_HERE"  # <-- placeholder, load from env var in real code
TIMEOUT_SECONDS = 10.0


def get_resource(params: dict | None = None) -> dict:
    """
    Make a synchronous GET request to the API and return the parsed JSON body.

    Raises:
        httpx.HTTPStatusError: if the response status code is 4xx/5xx.
        httpx.RequestError: for network-related errors (timeout, DNS, etc.)
    """
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    }

    with httpx.Client(timeout=TIMEOUT_SECONDS) as client:
        response = client.get(API_URL, headers=headers, params=params)
        response.raise_for_status()
        return response.json()


def post_resource(payload: dict) -> dict:
    """
    Make a synchronous POST request to the API with a JSON payload.
    """
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    with httpx.Client(timeout=TIMEOUT_SECONDS) as client:
        response = client.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()


async def get_resource_async(params: dict | None = None) -> dict:
    """
    Async variant of get_resource, useful when calling from async code
    (e.g. inside an agent/tool pipeline).
    """
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    }

    async with httpx.AsyncClient(timeout=TIMEOUT_SECONDS) as client:
        response = await client.get(API_URL, headers=headers, params=params)
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    try:
        data = get_resource(params={"limit": 5})
        print("Response:", data)
    except httpx.HTTPStatusError as exc:
        print(f"API returned an error status: {exc.response.status_code} - {exc.response.text}")
    except httpx.RequestError as exc:
        print(f"Request failed: {exc}")
