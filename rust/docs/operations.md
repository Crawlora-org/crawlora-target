# Crawlora Target Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| target | `target.categories` | `target-categories` | `GET /target/categories` | none | `ApiKeyAuth` | `TargetCategoriesResponse` |  |
| target | `target.category_products` | `target-category-products` | `GET /target/category-products` | `category_id` (query String required)<br>`page` (query i64)<br>`sort` (query String enum{relevance, featured, price-low, price-high, rating, bestselling, newest})<br>`store_id` (query i64)<br>`filter_ids` (query String) | `ApiKeyAuth` | `TargetCategoryProductsResponse` |  |
| target | `target.filter_options` | `target-filter-options` | `GET /target/filter-options` | `q` (query String)<br>`category_id` (query String)<br>`store_id` (query i64)<br>`filter_ids` (query String) | `ApiKeyAuth` | `TargetFilterOptionsResponse` |  |
| target | `target.product` | `target-product` | `GET /target/product` | `tcin` (query String required)<br>`store_id` (query i64) | `ApiKeyAuth` | `TargetProductResponse` |  |
| target | `target.questions` | `target-questions` | `GET /target/questions` | `tcin` (query String required)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `TargetQuestionsResponse` |  |
| target | `target.reviews` | `target-reviews` | `GET /target/reviews` | `tcin` (query String required)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `TargetReviewsResponse` |  |
| target | `target.search` | `target-search` | `GET /target/search` | `q` (query String required)<br>`page` (query i64)<br>`sort` (query String enum{relevance, featured, price-low, price-high, rating, bestselling, newest})<br>`store_id` (query i64)<br>`filter_ids` (query String) | `ApiKeyAuth` | `TargetSearchResponse` |  |
| target | `target.stores` | `target-stores` | `GET /target/stores` | `place` (query String required)<br>`limit` (query i64)<br>`within` (query i64) | `ApiKeyAuth` | `TargetStoresResponse` |  |
