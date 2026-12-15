# Target clients for Crawlora

Official Crawlora client packages for the hosted Target API. Access 8 API endpoints covering product search and details, categories, filters, customer questions and reviews, and store discovery from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Target locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Target or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/target`](javascript/README.md)
- Python: [`crawlora-target`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-target`](go.mod)
- Ruby: [`crawlora-target`](ruby/README.md)
- Java: [`net.crawlora:crawlora-target:0.1.0`](java/README.md)
- PHP: [`crawlora/target`](php/README.md)
- Rust: [`crawlora-target`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 8 selected public Target API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
