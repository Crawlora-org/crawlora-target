# @crawlora-org/target — Target API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Target API.
It exposes 8 API endpoints for product search and details, categories, filters, customer questions and reviews, and store discovery through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-javascript-homepage). It does not run a browser or scrape Target locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Target or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-javascript-pricing)

## Install

```sh
npm install @crawlora-org/target
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { TargetClient } from "@crawlora-org/target";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TargetClient({ apiKey });
const result1 = await client.search({ q: "coffee" });
console.log(result1);
const result2 = await client.stores({ place: "98101", limit: 3 });
console.log(result2);
```

The client also exports `Client` as an alias for `TargetClient`. Operation
methods are available directly in camelCase and through the `target`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-target/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-target/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Target API endpoints

This package exposes each route below as a direct method and through the `target` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-target/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
