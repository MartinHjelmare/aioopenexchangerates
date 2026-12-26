(usage)=

# Usage

Assuming that you've followed the {ref}`installations steps <installation>`, you're now ready to use this package.

To use this package, import the client and instantiate it. Then call the appropriate client method to get exchange rates data. The client methods will correspond to the [endpoints](https://docs.openexchangerates.org/) of the Open Exchange Rates API.

For example, to get the latest exchange rates:

```py
import asyncio

from aioopenexchangerates import Client, OpenExchangeRatesError


async def main() -> None:
    """Run main."""
    async with Client("your_api_key") as client:
        try:
            result = await client.get_latest()
        except OpenExchangeRatesError as err:
            print(err)
        else:
            print(result)


if __name__ == "__main__":
    asyncio.run(main())
```

You will need an API key from the [Open Exchange Rates API](https://openexchangerates.org/).

## Errors

All errors of this package are subclasses of `OpenExchangeRatesError`. A timeout is not converted: it reaches the caller as the built-in `TimeoutError`.

When the API sends an error response, the client raises one of these errors. The message code of the API has priority over the HTTP status:

- `OpenExchangeRatesAuthError`: the API key is missing or not valid (message code `missing_app_id` or `invalid_app_id`), or the API refused access with HTTP status 401 or 403 for another reason.
- `OpenExchangeRatesNotAllowedError`: the plan of the API key does not allow the route or feature, for example a change of the base currency (message code `not_allowed`).
- `OpenExchangeRatesRateLimitError`: the API key made too many requests (HTTP status 429).
- `OpenExchangeRatesClientError`: all other errors.

`OpenExchangeRatesClientError` and its subclasses above have the attributes `status` (the HTTP status), `message` (the message code of the API, for example `invalid_app_id`) and `description` (the description of the API). An attribute is `None` when it is not known. The text of the error is the description if the API sends one, else the HTTP reason.
