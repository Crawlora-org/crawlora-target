# Crawlora Target API client for PHP (`crawlora/target`)

This PHP package calls Crawlora's hosted Target API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering product search and details, categories, filters, customer questions and reviews, and store discovery. It does not call or scrape Target directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-php-pricing)

## Install

```sh
composer require crawlora/target
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Target\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("target-search", ['q' => 'coffee']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 8 API operations.

## Supported Target API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-target/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=target-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-target). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-target/blob/main/docs/usage.md).
