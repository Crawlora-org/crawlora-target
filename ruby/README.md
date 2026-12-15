# Crawlora Target API client for Ruby (`crawlora-target`)

This Ruby gem calls Crawlora's hosted Target API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering product search and details, categories, filters, customer questions and reviews, and store discovery; it does not call or scrape Target directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-ruby-pricing)

## Install

```ruby
gem "crawlora-target"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/target"

client = Crawlora::Target::Client.new
result = client.request("target-search", JSON.parse("{\"q\": \"coffee\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 8 API operations.

```ruby
client = Crawlora::Target::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Target API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-target/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-target) for account setup, the API operation reference, and release history.
