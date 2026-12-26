"""Test the client."""

from collections.abc import AsyncGenerator, Callable
import json
from unittest.mock import patch

from aiohttp import (
    ClientConnectionError,
    ClientPayloadError,
    ClientResponse,
    ClientSession,
    ServerTimeoutError,
)
from aiointercept import aiointercept
import pytest

import aioopenexchangerates
from aioopenexchangerates.client import Client
from aioopenexchangerates.exceptions import (
    OpenExchangeRatesAuthError,
    OpenExchangeRatesClientError,
    OpenExchangeRatesNotAllowedError,
    OpenExchangeRatesRateLimitError,
)

LATEST = {
    "disclaimer": "https://openexchangerates.org/terms/",
    "license": "https://openexchangerates.org/license/",
    "timestamp": 1449877801,
    "base": "USD",
    "rates": {"AED": 3.672538},
}


@pytest.mark.parametrize(
    ("status", "error", "message"),
    [
        (401, OpenExchangeRatesAuthError, "Unauthorized"),
        (403, OpenExchangeRatesAuthError, "Forbidden"),
        (429, OpenExchangeRatesRateLimitError, "Too Many Requests"),
        (400, OpenExchangeRatesClientError, "Bad Request"),
        (500, OpenExchangeRatesClientError, "Internal Server Error"),
    ],
)
async def test_response_error(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
    status: int,
    error: type[OpenExchangeRatesClientError],
    message: str,
) -> None:
    """Test an error response with an empty body."""
    mock_response.get(
        generate_url("latest.json", base="USD"),
        status=status,
    )

    with pytest.raises(error) as err:
        await client.get_latest()

    assert type(err.value) is error
    assert str(err.value) == message
    assert err.value.status == status
    assert err.value.message is None
    assert err.value.description is None


@pytest.mark.parametrize(
    ("status", "api_message", "error"),
    [
        (404, "not_found", OpenExchangeRatesClientError),
        (401, "missing_app_id", OpenExchangeRatesAuthError),
        (401, "invalid_app_id", OpenExchangeRatesAuthError),
        (429, "not_allowed", OpenExchangeRatesNotAllowedError),
        (403, "not_allowed", OpenExchangeRatesNotAllowedError),
        (429, "access_restricted", OpenExchangeRatesRateLimitError),
        (403, "access_restricted", OpenExchangeRatesAuthError),
        (400, "invalid_base", OpenExchangeRatesClientError),
        (400, "invalid_app_id", OpenExchangeRatesAuthError),
        (500, "unknown_message", OpenExchangeRatesClientError),
        (429, "unknown_message", OpenExchangeRatesRateLimitError),
    ],
)
async def test_api_error(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
    status: int,
    api_message: str,
    error: type[OpenExchangeRatesClientError],
) -> None:
    """Test an error response with an API error body."""
    description = f"Description of {api_message}."
    mock_response.get(
        generate_url("latest.json", base="USD"),
        status=status,
        body=json.dumps(
            {
                "error": True,
                "status": status,
                "message": api_message,
                "description": description,
            },
        ),
        content_type="application/json",
    )

    with pytest.raises(error) as err:
        await client.get_latest()

    assert type(err.value) is error
    assert str(err.value) == description
    assert err.value.status == status
    assert err.value.message == api_message
    assert err.value.description == description


async def test_api_error_currencies(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
) -> None:
    """Test an error response with an API error body for get_currencies."""
    mock_response.get(
        generate_url("currencies.json", show_alternative=0, show_inactive=0),
        status=404,
        body='{"error": true, "status": 404, "message": "not_found"}',
        content_type="application/json",
    )

    with pytest.raises(OpenExchangeRatesClientError) as err:
        await client.get_currencies()

    assert type(err.value) is OpenExchangeRatesClientError
    assert str(err.value) == "Not Found"
    assert err.value.status == 404
    assert err.value.message == "not_found"
    assert err.value.description is None


@pytest.mark.parametrize(
    ("body", "content_type"),
    [
        ("not json", "application/json"),
        ("<html></html>", "text/html"),
        ("[]", "application/json"),
        ('{"error": {"message": "invalid_app_id"}}', "application/json"),
        ('{"message": 1, "description": ["text"]}', "application/json"),
        ('{"message": "", "description": ""}', "application/json"),
    ],
)
async def test_api_error_other_body(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
    body: str,
    content_type: str,
) -> None:
    """Test an error response with a body that is not an API error body."""
    mock_response.get(
        generate_url("latest.json", base="USD"),
        status=403,
        body=body,
        content_type=content_type,
    )

    with pytest.raises(OpenExchangeRatesAuthError) as err:
        await client.get_latest()

    assert str(err.value) == "Forbidden"
    assert err.value.status == 403
    assert err.value.message is None
    assert err.value.description is None


async def test_api_error_session_raise_for_status(
    mock_response: aiointercept,
    generate_url: Callable[..., str],
) -> None:
    """Test an API error with a session that raises for an error status."""
    mock_response.get(
        generate_url("latest.json", base="USD"),
        status=401,
        body='{"error": true, "status": 401, "message": "invalid_app_id"}',
        content_type="application/json",
    )

    async with ClientSession(raise_for_status=True) as session:
        client = Client(api_key="test-api-key", session=session)
        with pytest.raises(OpenExchangeRatesAuthError) as err:
            await client.get_latest()

    assert err.value.status == 401
    assert err.value.message == "invalid_app_id"


async def test_api_error_incomplete_body(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
) -> None:
    """Test an error response with a connection that closes in the body."""

    async def body() -> AsyncGenerator[bytes]:
        yield b'{"error":'
        raise ConnectionResetError

    mock_response.get(
        generate_url("latest.json", base="USD"),
        status=429,
        body=body(),
        content_type="application/json",
    )

    with pytest.raises(OpenExchangeRatesRateLimitError) as err:
        await client.get_latest()

    assert str(err.value) == "Too Many Requests"
    assert err.value.status == 429
    assert err.value.message is None


async def test_api_error_timeout_body_read(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
) -> None:
    """Test that a timeout while the error body is read is not converted."""
    mock_response.get(
        generate_url("latest.json", base="USD"),
        status=401,
        body="{}",
    )

    with (
        patch.object(ClientResponse, "json", side_effect=ServerTimeoutError),
        pytest.raises(ServerTimeoutError),
    ):
        await client.get_latest()


def test_client_error_attributes() -> None:
    """Test that the error attributes are optional."""
    error = OpenExchangeRatesClientError("text")

    assert str(error) == "text"
    assert error.status is None
    assert error.message is None
    assert error.description is None


def test_exports() -> None:
    """Test that the error classes are exported."""
    assert (
        aioopenexchangerates.OpenExchangeRatesRateLimitError
        is OpenExchangeRatesRateLimitError
    )
    assert (
        aioopenexchangerates.OpenExchangeRatesNotAllowedError
        is OpenExchangeRatesNotAllowedError
    )


async def test_connection_error(session: ClientSession, client: Client) -> None:
    """Test a connection error."""
    with (
        patch.object(session, "get", side_effect=ClientConnectionError("Boom")),
        pytest.raises(OpenExchangeRatesClientError) as err,
    ):
        await client.get_latest()

    assert str(err.value) == "Unknown error: Boom"


@pytest.mark.parametrize("timeout_error", [TimeoutError, ServerTimeoutError])
async def test_timeout_error(
    session: ClientSession,
    client: Client,
    timeout_error: type[Exception],
) -> None:
    """Test that a timeout is not converted to a library error."""
    with (
        patch.object(session, "get", side_effect=timeout_error),
        pytest.raises(timeout_error),
    ):
        await client.get_latest()


async def test_timeout_error_body_read(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
) -> None:
    """Test that a timeout while the body is read is not converted."""
    mock_response.get(
        generate_url("latest.json", base="USD"),
        body="{}",
    )

    with (
        patch.object(ClientResponse, "json", side_effect=ServerTimeoutError),
        pytest.raises(ServerTimeoutError),
    ):
        await client.get_latest()


async def test_incomplete_body(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
) -> None:
    """Test a connection that closes in the middle of the body."""

    async def body() -> AsyncGenerator[bytes]:
        yield b'{"disclaimer":'
        raise ConnectionResetError

    mock_response.get(
        generate_url("latest.json", base="USD"),
        body=body(),
        content_type="application/json",
    )

    with pytest.raises(OpenExchangeRatesClientError, match=r"^Unknown error: ") as err:
        await client.get_latest()

    assert isinstance(err.value.__cause__, ClientPayloadError)


@pytest.mark.parametrize(
    ("body", "content_type", "message"),
    [
        ("not json", "application/json", r"^Invalid response: Expecting value"),
        (
            "<html></html>",
            "text/html",
            r"^Invalid response: .*unexpected mimetype: text/html",
        ),
        (
            "",
            "application/json",
            r"^Invalid response: expected a JSON object, got NoneType$",
        ),
        (
            "[]",
            "application/json",
            r"^Invalid response: expected a JSON object, got list$",
        ),
    ],
)
async def test_invalid_body(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
    body: str,
    content_type: str,
    message: str,
) -> None:
    """Test a successful response with a body that is not a JSON object."""
    mock_response.get(
        generate_url("latest.json", base="USD"),
        body=body,
        content_type=content_type,
    )
    mock_response.get(
        generate_url("currencies.json", show_alternative=0, show_inactive=0),
        body=body,
        content_type=content_type,
    )

    with pytest.raises(OpenExchangeRatesClientError, match=message):
        await client.get_latest()

    with pytest.raises(OpenExchangeRatesClientError, match=message):
        await client.get_currencies()


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"timestamp": "invalid"}, 'Invalid response: Field "timestamp"'),
        ({"rates": None}, 'Invalid response: Field "rates"'),
    ],
)
async def test_invalid_latest_field(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
    changes: dict[str, object],
    message: str,
) -> None:
    """Test a latest response with a field that has an invalid value."""
    mock_response.get(
        generate_url("latest.json", base="USD"),
        body=json.dumps(LATEST | changes),
    )

    with pytest.raises(OpenExchangeRatesClientError, match=message):
        await client.get_latest()


async def test_missing_latest_field(
    client: Client,
    mock_response: aiointercept,
    generate_url: Callable[..., str],
) -> None:
    """Test a latest response with a missing field."""
    mock_response.get(
        generate_url("latest.json", base="USD"),
        body='{"disclaimer": "test", "license": "test"}',
    )

    with pytest.raises(
        OpenExchangeRatesClientError,
        match='Invalid response: Field "timestamp"',
    ):
        await client.get_latest()


@pytest.mark.parametrize("api_key", ["test-api-key\n", "test\r\napi-key", "\x00"])
async def test_invalid_api_key(session: ClientSession, api_key: str) -> None:
    """Test get_latest with an API key that can not be sent in a header."""
    client = Client(api_key=api_key, session=session)

    with (
        patch.object(session, "get") as session_get,
        pytest.raises(OpenExchangeRatesAuthError) as err,
    ):
        await client.get_latest()

    assert str(err.value) == "Invalid API key"
    session_get.assert_not_called()


async def test_given_session_stays_open(session: ClientSession) -> None:
    """Test that the client does not close a session that the caller gave."""
    async with Client(api_key="test-api-key", session=session):
        pass

    assert not session.closed


async def test_own_session_closed_on_exit(
    mock_response: aiointercept,
    generate_url: Callable[..., str],
) -> None:
    """Test that the client makes one session of its own and closes it on exit."""
    url = generate_url("currencies.json", show_alternative=0, show_inactive=0)
    currencies = {"USD": "United States Dollar"}
    mock_response.get(url, payload=currencies)
    mock_response.get(url, payload=currencies)
    session = ClientSession()

    with patch(
        "aioopenexchangerates.client.ClientSession",
        return_value=session,
    ) as session_class:
        async with Client(api_key="test-api-key") as client:
            session_class.assert_not_called()
            assert await client.get_currencies() == currencies
            assert await client.get_currencies() == currencies
            session_class.assert_called_once_with()
            assert not session.closed

    assert session.closed
    # A second close does nothing.
    await client.close()
    assert session.closed


async def test_close_without_session() -> None:
    """Test that close does nothing when no session was made."""
    client = Client(api_key="test-api-key")

    await client.close()


def test_init_outside_event_loop() -> None:
    """Test that a client without a session can be made outside a running loop."""
    client = Client(api_key="test-api-key")

    assert client.api_key == "test-api-key"
