
from datetime import datetime, timezone
from typing import Any

import httpx


async def get_top_gainers(
    limit: int = 20,
    country: str = "SE",
    offset: int = 0,
) -> dict[str, Any]:
    """
    Retrieve the highest daily stock gainers from Avanza.
    Read-only public market data.
    """

    if not 1 <= limit <= 100:
        raise ValueError("Limit must be between 1 and 100")

    if offset < 0:
        raise ValueError("Offset cannot be negative")

    if country.upper() != "SE":
        raise ValueError("Only Sweden is currently supported")

    url = (
        "https://www.avanza.se"
        "/_api/market-stock-filter/stocks"
    )

    payload = {
        "filter": {
            "marketPlaces": [country.lower()]
        },
        "limit": limit,
        "offset": offset,
        "sortBy": {
            "field": "oneDayChangePercent",
            "order": "desc"
        }
    }

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Origin": "https://www.avanza.se",
        "Referer": "https://www.avanza.se/aktier/handla.html"
    }

    async with httpx.AsyncClient(
        timeout=30.0
    ) as client:
        response = await client.post(
            url,
            json=payload,
            headers=headers
        )

        response.raise_for_status()
        data = response.json()

    if not isinstance(data.get("stocks"), list):
        raise ValueError("Unexpected Avanza response format")

    stocks = data["stocks"]

    return {
        "source": "Avanza",
        "retrieved_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "country": country.upper(),
        "sort_field": "oneDayChangePercent",
        "sort_order": "desc",
        "limit": limit,
        "offset": offset,
        "returned": len(stocks),
        "stocks": stocks
    }
