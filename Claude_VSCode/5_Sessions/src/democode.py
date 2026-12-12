import httpx

DEFAULT_TIMEOUT = 10.0
_client = httpx.Client(timeout=DEFAULT_TIMEOUT)


def get_temperature(args: dict) -> dict:
    """Fetch the current temperature for a lat/long via Open-Meteo.

    Expected args: {"latitude": float, "longitude": float, "unit": "fahrenheit"|"celsius"}
    ("unit" is optional and defaults to "fahrenheit".)

    Returns a tool-result payload: {"content": [...], "isError": bool}
    ("isError" is only present when the call failed.)
    """
    try:
        latitude = float(args["latitude"])
        longitude = float(args["longitude"])
    except (KeyError, TypeError, ValueError) as e:
        return _error(f"Invalid latitude/longitude: {e}")

    unit = args.get("unit", "fahrenheit")

    try:
        response = _client.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m",
                "temperature_unit": unit,
            },
        )
        response.raise_for_status()
        data = response.json()
        temp = data["current"]["temperature_2m"]
    except (httpx.HTTPError, KeyError, ValueError) as e:
        return _error(f"Failed to fetch temperature: {e}")

    symbol = "°F" if unit == "fahrenheit" else "°C"
    return {
        "content": [
            {"type": "text", "text": f"The current temperature is {temp}{symbol}"}
        ]
    }


def _error(message: str) -> dict:
    return {
        "content": [{"type": "text", "text": message}],
        "isError": True,
    }