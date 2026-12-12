"""
Script to make API calls using httpx library.
"""

import httpx
import json


def ansh_fetch_api_data(api_url: str, method: str = "GET", headers: dict = None, body: dict = None) -> dict:
    """
    Make an HTTP request to the specified API URL using httpx.

    Args:
        api_url: The API endpoint URL
        method: HTTP method (GET, POST, PUT, DELETE, etc.)
        headers: Optional dictionary of HTTP headers
        body: Optional dictionary for request body

    Returns:
        Dictionary containing the response data
    """
    try:
        with httpx.Client() as client:
            if method.upper() == "GET":
                response = client.get(api_url, headers=headers)
            elif method.upper() == "POST":
                response = client.post(api_url, json=body, headers=headers)
            elif method.upper() == "PUT":
                response = client.put(api_url, json=body, headers=headers)
            elif method.upper() == "DELETE":
                response = client.delete(api_url, headers=headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")

            response.raise_for_status()
            return response.json()

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code} - {e.response.text}")
        return {}
    except httpx.RequestError as e:
        print(f"Request Error: {e}")
        return {}
    except json.JSONDecodeError:
        print("Error decoding JSON response")
        return {}


async def ansh_fetch_api_data_async(api_url: str, method: str = "GET", headers: dict = None, body: dict = None) -> dict:
    """
    Make an async HTTP request to the specified API URL using httpx.

    Args:
        api_url: The API endpoint URL
        method: HTTP method (GET, POST, PUT, DELETE, etc.)
        headers: Optional dictionary of HTTP headers
        body: Optional dictionary for request body

    Returns:
        Dictionary containing the response data
    """
    try:
        async with httpx.AsyncClient() as client:
            if method.upper() == "GET":
                response = await client.get(api_url, headers=headers)
            elif method.upper() == "POST":
                response = await client.post(api_url, json=body, headers=headers)
            elif method.upper() == "PUT":
                response = await client.put(api_url, json=body, headers=headers)
            elif method.upper() == "DELETE":
                response = await client.delete(api_url, headers=headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")

            response.raise_for_status()
            return response.json()

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code} - {e.response.text}")
        return {}
    except httpx.RequestError as e:
        print(f"Request Error: {e}")
        return {}
    except json.JSONDecodeError:
        print("Error decoding JSON response")
        return {}


if __name__ == "__main__":
    # Example usage with a public API
    api_url = "https://jsonplaceholder.typicode.com/posts/1"

    print("Making API request...")
    result = ansh_fetch_api_data(api_url)

    if result:
        print("Response received:")
        print(json.dumps(result, indent=2))
    else:
        print("Failed to fetch data from API")
