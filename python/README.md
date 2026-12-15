# crawlora-target — Target API client for Python

Python client for Crawlora's hosted Target API. It exposes 8 API endpoints covering product search and details, categories, filters, customer questions and reviews, and store discovery. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-python-homepage); the package does not run a browser or scrape
Target locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Target or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-python-pricing)

## Install

```sh
python -m pip install crawlora-target
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_target import TargetClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TargetClient(api_key=api_key) as client:
    result_1 = client.search(q='coffee')
    print(result_1)
    result_2 = client.stores(place='98101', limit=3)
    print(result_2)
```

The package also exports `Client` as an alias for `TargetClient`. Operation
methods are available directly in snake_case and through the `target`
group. The async package client is `AsyncTargetClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-target/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-target/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_target import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='coffee')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-target/blob/main/examples/python.py) for a complete usage example.

## Supported Target API endpoints

This package exposes every route below through direct snake_case methods and the `target` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-target/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/target/categories` | `target-categories` | List all Target categories |
| `GET` | `/target/category-products` | `target-category-products` | Browse Target category products |
| `GET` | `/target/filter-options` | `target-filter-options` | List Target filter options |
| `GET` | `/target/product` | `target-product` | Get a Target product |
| `GET` | `/target/questions` | `target-questions` | List Target product questions and answers |
| `GET` | `/target/reviews` | `target-reviews` | List Target product reviews |
| `GET` | `/target/search` | `target-search` | Search Target products |
| `GET` | `/target/stores` | `target-stores` | Find Target stores near a location |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
