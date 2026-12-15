<?php

declare(strict_types=1);

namespace Crawlora\Target;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'target';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 8;
    public const OPERATION_IDS = ["target-categories", "target-category-products", "target-filter-options", "target-product", "target-questions", "target-reviews", "target-search", "target-stores"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"target-categories": {"bodyParam": null, "bodyRequired": false, "id": "target-categories", "method": "GET", "params": [], "path": "/target/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "target-category-products": {"bodyParam": null, "bodyRequired": false, "id": "target-category-products", "method": "GET", "params": [{"description": "Target category id", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "5q0ga"}, {"default": 1, "description": "One-based page (1-50)", "in": "query", "maximum": 50, "minimum": 1, "name": "page", "type": "integer"}, {"default": "featured", "description": "Result order", "enum": ["relevance", "featured", "price-low", "price-high", "rating", "bestselling", "newest"], "in": "query", "name": "sort", "type": "string"}, {"default": 2885, "description": "Target store id used for pricing", "in": "query", "minimum": 1, "name": "store_id", "type": "integer"}, {"description": "Comma-separated Target filter option ids", "in": "query", "name": "filter_ids", "type": "string", "x-example": "5tdv1,fwtfr"}], "path": "/target/category-products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["relevance", "featured", "price-low", "price-high", "rating", "bestselling", "newest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "store_id", "type": "integer"}, {"in": "query", "name": "filter_ids", "type": "string"}], "security": ["ApiKeyAuth"]}, "target-filter-options": {"bodyParam": null, "bodyRequired": false, "id": "target-filter-options", "method": "GET", "params": [{"description": "Product search query; mutually exclusive with category_id", "in": "query", "name": "q", "type": "string", "x-example": "coffee"}, {"description": "Target category id; mutually exclusive with q", "in": "query", "name": "category_id", "type": "string", "x-example": "5q0ga"}, {"default": 2885, "description": "Target store id used for pricing", "in": "query", "minimum": 1, "name": "store_id", "type": "integer"}, {"description": "Comma-separated selected Target filter option ids", "in": "query", "name": "filter_ids", "type": "string", "x-example": "5tdv1,fwtfr"}], "path": "/target/filter-options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "category_id", "type": "string"}, {"in": "query", "name": "store_id", "type": "integer"}, {"in": "query", "name": "filter_ids", "type": "string"}], "security": ["ApiKeyAuth"]}, "target-product": {"bodyParam": null, "bodyRequired": false, "id": "target-product", "method": "GET", "params": [{"description": "Numeric Target item id (TCIN)", "in": "query", "name": "tcin", "required": true, "type": "string", "x-example": "12954151"}, {"default": 2885, "description": "Target store id used for pricing and availability", "in": "query", "minimum": 1, "name": "store_id", "type": "integer"}], "path": "/target/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tcin", "required": true, "type": "string"}, {"in": "query", "name": "store_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "target-questions": {"bodyParam": null, "bodyRequired": false, "id": "target-questions", "method": "GET", "params": [{"description": "Numeric Target item id", "in": "query", "name": "tcin", "required": true, "type": "string", "x-example": "91940750"}, {"default": 0, "description": "Zero-based page", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 25, "description": "Questions per page", "in": "query", "maximum": 25, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/target/questions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tcin", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "target-reviews": {"bodyParam": null, "bodyRequired": false, "id": "target-reviews", "method": "GET", "params": [{"description": "Numeric Target item id", "in": "query", "name": "tcin", "required": true, "type": "string", "x-example": "91940750"}, {"default": 0, "description": "Zero-based page", "in": "query", "maximum": 50, "minimum": 0, "name": "page", "type": "integer"}, {"default": 25, "description": "Reviews per page", "in": "query", "maximum": 25, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/target/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tcin", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "target-search": {"bodyParam": null, "bodyRequired": false, "id": "target-search", "method": "GET", "params": [{"description": "Product search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "coffee"}, {"default": 1, "description": "One-based page (1-50)", "in": "query", "maximum": 50, "minimum": 1, "name": "page", "type": "integer"}, {"default": "relevance", "description": "Result order", "enum": ["relevance", "featured", "price-low", "price-high", "rating", "bestselling", "newest"], "in": "query", "name": "sort", "type": "string"}, {"default": 2885, "description": "Target store id used for pricing", "in": "query", "minimum": 1, "name": "store_id", "type": "integer"}, {"description": "Comma-separated Target filter option ids", "in": "query", "name": "filter_ids", "type": "string", "x-example": "5tdv1,fwtfr"}], "path": "/target/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["relevance", "featured", "price-low", "price-high", "rating", "bestselling", "newest"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "store_id", "type": "integer"}, {"in": "query", "name": "filter_ids", "type": "string"}], "security": ["ApiKeyAuth"]}, "target-stores": {"bodyParam": null, "bodyRequired": false, "id": "target-stores", "method": "GET", "params": [{"description": "ZIP code, city/state, or latitude,longitude", "in": "query", "name": "place", "required": true, "type": "string", "x-example": "95014"}, {"default": 20, "description": "Maximum stores to return (1-20)", "in": "query", "maximum": 20, "minimum": 1, "name": "limit", "type": "integer"}, {"default": 100, "description": "Search radius in miles (1-5000)", "in": "query", "maximum": 5000, "minimum": 1, "name": "within", "type": "integer"}], "path": "/target/stores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "within", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-target-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("target-categories", $params, $responseType);
    }
    public function category_products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("target-category-products", $params, $responseType);
    }
    public function filter_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("target-filter-options", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("target-product", $params, $responseType);
    }
    public function questions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("target-questions", $params, $responseType);
    }
    public function reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("target-reviews", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("target-search", $params, $responseType);
    }
    public function stores(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("target-stores", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
