# Crawlora Target JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| target | `target.categories` | `target-categories` | `GET /target/categories` | none | `ApiKeyAuth` | `TargetCategoriesResponse` |  |
| target | `target.categoryProducts` | `target-category-products` | `GET /target/category-products` | `category_id` (query string required)<br>`page` (query number)<br>`sort` (query "relevance" \| "featured" \| "price-low" \| "price-high" \| "rating" \| "bestselling" \| "newest")<br>`store_id` (query number)<br>`filter_ids` (query string) | `ApiKeyAuth` | `TargetCategoryProductsResponse` |  |
| target | `target.filterOptions` | `target-filter-options` | `GET /target/filter-options` | `q` (query string)<br>`category_id` (query string)<br>`store_id` (query number)<br>`filter_ids` (query string) | `ApiKeyAuth` | `TargetFilterOptionsResponse` |  |
| target | `target.product` | `target-product` | `GET /target/product` | `tcin` (query string required)<br>`store_id` (query number) | `ApiKeyAuth` | `TargetProductResponse` |  |
| target | `target.questions` | `target-questions` | `GET /target/questions` | `tcin` (query string required)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `TargetQuestionsResponse` |  |
| target | `target.reviews` | `target-reviews` | `GET /target/reviews` | `tcin` (query string required)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `TargetReviewsResponse` |  |
| target | `target.search` | `target-search` | `GET /target/search` | `q` (query string required)<br>`page` (query number)<br>`sort` (query "relevance" \| "featured" \| "price-low" \| "price-high" \| "rating" \| "bestselling" \| "newest")<br>`store_id` (query number)<br>`filter_ids` (query string) | `ApiKeyAuth` | `TargetSearchResponse` |  |
| target | `target.stores` | `target-stores` | `GET /target/stores` | `place` (query string required)<br>`limit` (query number)<br>`within` (query number) | `ApiKeyAuth` | `TargetStoresResponse` |  |
