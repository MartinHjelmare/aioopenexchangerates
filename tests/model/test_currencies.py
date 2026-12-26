"""Test endpoint currencies.json."""

from collections.abc import Callable
import json

from aiointercept import aiointercept

from aioopenexchangerates.client import Client


async def test_get_latest_symbols(
    client: Client,
    mock_response: aiointercept,
    currencies: str,
    generate_url: Callable[..., str],
) -> None:
    """Test get_currencies."""
    mock_response.get(
        generate_url("currencies.json", show_alternative=0, show_inactive=0),
        body=currencies,
    )

    result = await client.get_currencies()

    assert len(mock_response.ordered_requests) == 1
    _, request = mock_response.ordered_requests[0]
    assert "Authorization" not in request.headers

    assert result == json.loads(currencies)
