"""Provide exceptions for the Open Exchange Rates API."""


class OpenExchangeRatesError(Exception):
    """Represent an error for the Open Exchange Rates API."""


class OpenExchangeRatesClientError(OpenExchangeRatesError):
    """Represent a client error.

    For an error response from the API, status is the HTTP status, and message
    and description are the message code and the description that the API sent.
    Each attribute is None when it is not known.
    """

    def __init__(
        self,
        *args: object,
        status: int | None = None,
        message: str | None = None,
        description: str | None = None,
    ) -> None:
        """Initialize the error."""
        super().__init__(*args)
        self.status = status
        self.message = message
        self.description = description


class OpenExchangeRatesAuthError(OpenExchangeRatesClientError):
    """Represent an authentication error."""


class OpenExchangeRatesNotAllowedError(OpenExchangeRatesClientError):
    """Represent an error for a route or feature that the plan does not allow."""


class OpenExchangeRatesRateLimitError(OpenExchangeRatesClientError):
    """Represent a rate limit error."""
