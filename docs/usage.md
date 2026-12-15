# Target API endpoint reference and client usage

This reference lists all 8 public Target API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/target`, `crawlora-target`, and `crawlora-target` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Target locally; Crawlora is independent from and not endorsed by Target or its owners.

The package tracks the public API contract revision `sha256:f52e0bd49e2908c63bb1d5c02dad0ac4ac32162d394de7616500b528d4270de4` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `target`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categories` | `categories` | `target.categories` | `GET /target/categories` | — | List all Target categories |
| `categoryProducts` | `category_products` | `target.category_products` | `GET /target/category-products` | `category_id` (query, required), `page` (query, optional), `sort` (query, optional; values: `relevance`, `featured`, `price-low`, `price-high`, `rating`, `bestselling`, `newest`), `store_id` (query, optional), `filter_ids` (query, optional) | Browse Target category products |
| `filterOptions` | `filter_options` | `target.filter_options` | `GET /target/filter-options` | `q` (query, optional), `category_id` (query, optional), `store_id` (query, optional), `filter_ids` (query, optional) | List Target filter options |
| `product` | `product` | `target.product` | `GET /target/product` | `tcin` (query, required), `store_id` (query, optional) | Get a Target product |
| `questions` | `questions` | `target.questions` | `GET /target/questions` | `tcin` (query, required), `page` (query, optional), `per_page` (query, optional) | List Target product questions and answers |
| `reviews` | `reviews` | `target.reviews` | `GET /target/reviews` | `tcin` (query, required), `page` (query, optional), `per_page` (query, optional) | List Target product reviews |
| `search` | `search` | `target.search` | `GET /target/search` | `q` (query, required), `page` (query, optional), `sort` (query, optional; values: `relevance`, `featured`, `price-low`, `price-high`, `rating`, `bestselling`, `newest`), `store_id` (query, optional), `filter_ids` (query, optional) | Search Target products |
| `stores` | `stores` | `target.stores` | `GET /target/stores` | `place` (query, required), `limit` (query, optional), `within` (query, optional) | Find Target stores near a location |

## Client forms

- JavaScript: import `TargetClient` (also exported as `Client`) from `@crawlora-org/target`; use `new TargetClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `TargetClient` (also exported as `Client`) from `crawlora_target`; use `with TargetClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncTargetClient`, used with `async with` and `await`.
- Rust: add `crawlora-target` with Cargo; import `Client` and the generated operation parameter struct, then call `client.target.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-target/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
