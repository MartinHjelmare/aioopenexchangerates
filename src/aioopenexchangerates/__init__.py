"""Fetch rates from openexchangerates with aiohttp."""

from .client import Client
from .exceptions import (
    OpenExchangeRatesAuthError,
    OpenExchangeRatesClientError,
    OpenExchangeRatesError,
    OpenExchangeRatesNotAllowedError,
    OpenExchangeRatesRateLimitError,
)
from .model import Latest

__all__ = [
    "Client",
    "Latest",
    "OpenExchangeRatesAuthError",
    "OpenExchangeRatesClientError",
    "OpenExchangeRatesError",
    "OpenExchangeRatesNotAllowedError",
    "OpenExchangeRatesRateLimitError",
]
__version__ = "0.8.0"
