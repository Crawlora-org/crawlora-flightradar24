# crawlora-flightradar24 — Flightradar24 API client for Python

Python client for Crawlora's hosted Flightradar24 API. It exposes 15 API endpoints covering flight search and history, airline and aircraft details, airport disruptions, and traffic statistics. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-python-homepage); the package does not run a browser or scrape
Flightradar24 locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Flightradar24 or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-python-pricing)

## Install

```sh
python -m pip install crawlora-flightradar24
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_flightradar24 import Flightradar24Client

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with Flightradar24Client(api_key=api_key) as client:
    result_1 = client.aircraft_families()
    print(result_1)
    result_2 = client.airline(airline='UAL')
    print(result_2)
```

The package also exports `Client` as an alias for `Flightradar24Client`. Operation
methods are available directly in snake_case and through the `flightradar24`
group. The async package client is `AsyncFlightradar24Client`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_flightradar24 import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.aircraft_families()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/examples/python.py) for a complete usage example.

## Supported Flightradar24 API endpoints

This package exposes every route below through direct snake_case methods and the `flightradar24` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/flightradar24/aircraft` | `flightradar24-aircraft` | Get a Flightradar24 aircraft page by registration |
| `GET` | `/flightradar24/aircraft/families` | `flightradar24-aircraft-families` | List Flightradar24 aircraft families |
| `GET` | `/flightradar24/airline` | `flightradar24-airline` | Get a Flightradar24 airline overview page |
| `GET` | `/flightradar24/airlines` | `flightradar24-airlines` | List Flightradar24 airlines |
| `GET` | `/flightradar24/airport` | `flightradar24-airport` | Get a Flightradar24 airport page |
| `GET` | `/flightradar24/airport/overview` | `flightradar24-airport-overview` | Get a Flightradar24 airport overview page |
| `GET` | `/flightradar24/airports` | `flightradar24-airports` | List Flightradar24 airports by country |
| `GET` | `/flightradar24/airports/country` | `flightradar24-airports-country` | List Flightradar24 airports in a country or state |
| `GET` | `/flightradar24/airports/disruptions` | `flightradar24-airport-disruptions` | List Flightradar24 airport disruption rankings |
| `GET` | `/flightradar24/airports/traffic-stats` | `flightradar24-airport-traffic-stats` | List Flightradar24 airport traffic statistics |
| `GET` | `/flightradar24/flight` | `flightradar24-flight` | Get one Flightradar24 flight |
| `GET` | `/flightradar24/flights` | `flightradar24-flights` | List Flightradar24 flights by flight number or registration |
| `GET` | `/flightradar24/flights/history` | `flightradar24-flight-history` | Get Flightradar24 flight history by flight number |
| `GET` | `/flightradar24/search` | `flightradar24-find` | Search Flightradar24 flights, airports and operators |
| `GET` | `/flightradar24/statistics` | `flightradar24-statistics` | Get Flightradar24 flight tracking statistics |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
