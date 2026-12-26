"""Provide a client for the Open Exchange Rates API."""

from __future__ import annotations

from http import HTTPStatus
from types import TracebackType
from typing import Any, Self, cast

from aiohttp import ClientError, ClientResponse, ClientSession, ContentTypeError
from mashumaro.exceptions import InvalidFieldValue, MissingField

from .exceptions import (
    OpenExchangeRatesAuthError,
    OpenExchangeRatesClientError,
    OpenExchangeRatesNotAllowedError,
    OpenExchangeRatesRateLimitError,
)
from .model import Latest

BASE_API_ENDPOINT = "https://openexchangerates.org/api/"

# The error class for an API message code. This has priority over the status.
API_MESSAGE_ERRORS: dict[str, type[OpenExchangeRatesClientError]] = {
    "invalid_app_id": OpenExchangeRatesAuthError,
    "missing_app_id": OpenExchangeRatesAuthError,
    "not_allowed": OpenExchangeRatesNotAllowedError,
}
# The error class for an HTTP status, when the message code is not known.
STATUS_ERRORS: dict[int, type[OpenExchangeRatesClientError]] = {
    HTTPStatus.UNAUTHORIZED: OpenExchangeRatesAuthError,
    HTTPStatus.FORBIDDEN: OpenExchangeRatesAuthError,
    HTTPStatus.TOO_MANY_REQUESTS: OpenExchangeRatesRateLimitError,
}


class Client:
    """Represent the client for the Open Exchange Rates API."""

    def __init__(self, api_key: str, session: ClientSession | None = None) -> None:
        """Initialize the client."""
        self.api_key = api_key
        self._session = session
        self._close_session = session is None

    async def _request(
        self,
        endpoint: str,
        params: dict[str, Any],
        headers: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        """Make a request and return the JSON object of the response."""
        if self._session is None:
            self._session = ClientSession()
        url = f"{BASE_API_ENDPOINT}{endpoint}"
        try:
            async with self._session.get(
                url,
                params=params,
                headers=headers,
                raise_for_status=False,
            ) as response:
                if response.status >= HTTPStatus.BAD_REQUEST:
                    raise await _api_error(response)
                data = await response.json()
        except TimeoutError:
            # aiohttp ServerTimeoutError is also a ClientError. Let all timeouts
            # reach the caller unchanged.
            raise
        except ContentTypeError as err:
            raise OpenExchangeRatesClientError(
                f"Invalid response: {err.message}",
            ) from err
        except ClientError as err:
            raise OpenExchangeRatesClientError(f"Unknown error: {err}") from err
        except ValueError as err:
            # The body is not valid JSON.
            raise OpenExchangeRatesClientError(f"Invalid response: {err}") from err

        if not isinstance(data, dict):
            raise OpenExchangeRatesClientError(
                f"Invalid response: expected a JSON object, got {type(data).__name__}",
            )
        return cast("dict[str, Any]", data)

    async def get_currencies(
        self,
        show_alternative: bool = False,  # noqa: FBT001, FBT002
        show_inactive: bool = False,  # noqa: FBT001, FBT002
    ) -> dict[str, str]:
        """Get the supported currencies."""
        params = {
            "show_alternative": int(show_alternative),
            "show_inactive": int(show_inactive),
        }
        return cast("dict[str, str]", await self._request("currencies.json", params))

    async def get_latest(
        self,
        base: str = "USD",
        symbols: list[str] | None = None,
    ) -> Latest:
        """Get the latest rates for the given base and symbols."""
        if not self.api_key.isprintable():
            # A control character is not allowed in a header value.
            raise OpenExchangeRatesAuthError("Invalid API key")
        params = {"base": base}
        if symbols:
            params["symbols"] = ",".join(symbols)
        headers = {"Authorization": f"Token {self.api_key}"}
        data = await self._request("latest.json", params, headers)
        try:
            return Latest.from_dict(data)
        except (MissingField, InvalidFieldValue) as err:
            raise OpenExchangeRatesClientError(f"Invalid response: {err}") from err

    async def close(self) -> None:
        """Close the client.

        Close the session only if the client made it.
        """
        if self._close_session and self._session is not None:
            await self._session.close()

    async def __aenter__(self) -> Self:
        """Enter the context manager."""
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Exit the context manager."""
        await self.close()


async def _api_error(response: ClientResponse) -> OpenExchangeRatesClientError:
    """Return the library error for an error response from the API."""
    try:
        body = await response.json(content_type=None)
    except TimeoutError:
        raise
    except (ClientError, ValueError):
        # The body can not be read or is not JSON. Use the HTTP status only.
        body = None
    message: str | None = None
    description: str | None = None
    if isinstance(body, dict):
        error_body = cast("dict[str, Any]", body)
        if isinstance(value := error_body.get("message"), str) and value:
            message = value
        if isinstance(value := error_body.get("description"), str) and value:
            description = value

    status = response.status
    if message in API_MESSAGE_ERRORS:
        error_class = API_MESSAGE_ERRORS[message]
    else:
        error_class = STATUS_ERRORS.get(status, OpenExchangeRatesClientError)
    return error_class(
        description or response.reason or str(status),
        status=status,
        message=message,
        description=description,
    )
