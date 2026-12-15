from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelTargetStoresResponseDoc = TypedDict('ModelTargetStoresResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTargetStoresResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTargetStoresResponse = TypedDict('ModelTargetStoresResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'place': NotRequired[str],
    'source_url': NotRequired[str],
    'stores': NotRequired[list[ModelTargetStore]],
}, total=False)

ModelTargetStore = TypedDict('ModelTargetStore', {
    'address_line1': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'distance_miles': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'hours': NotRequired[list[ModelTargetStoreHoursDay]],
    'name': NotRequired[str],
    'phone': NotRequired[str],
    'postal_code': NotRequired[str],
    'services': NotRequired[list[str]],
    'state': NotRequired[str],
    'status': NotRequired[str],
    'store_id': NotRequired[str],
    'time_zone': NotRequired[str],
}, total=False)

ModelTargetStoreHoursDay = TypedDict('ModelTargetStoreHoursDay', {
    'close_time': NotRequired[str],
    'date': NotRequired[str],
    'day_name': NotRequired[str],
    'is_open': NotRequired[bool],
    'open_time': NotRequired[str],
}, total=False)

ModelTargetSearchResponseDoc = TypedDict('ModelTargetSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTargetSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTargetSearchResponse = TypedDict('ModelTargetSearchResponse', {
    'applied_filter_ids': NotRequired[list[str]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filter_groups': NotRequired[list[ModelTargetFilterGroup]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'products': NotRequired[list[ModelTargetProductSummary]],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'store_id': NotRequired[int],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelTargetProductSummary = TypedDict('ModelTargetProductSummary', {
    'brand': NotRequired[str],
    'category_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'parent_category_id': NotRequired[str],
    'parent_tcin': NotRequired[str],
    'price': NotRequired[ModelTargetPrice],
    'primary_image_url': NotRequired[str],
    'rating': NotRequired[ModelTargetRating],
    'tcin': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTargetRating = TypedDict('ModelTargetRating', {
    'average': NotRequired[float],
    'rating_count': NotRequired[int],
    'review_count': NotRequired[int],
}, total=False)

ModelTargetPrice = TypedDict('ModelTargetPrice', {
    'current': NotRequired[float],
    'formatted': NotRequired[str],
    'regular': NotRequired[float],
    'store_id': NotRequired[int],
    'unit_formatted': NotRequired[str],
}, total=False)

ModelTargetFilterGroup = TypedDict('ModelTargetFilterGroup', {
    'display_name': NotRequired[str],
    'expanded': NotRequired[bool],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'options': NotRequired[list[ModelTargetFilterOption]],
    'type': NotRequired[str],
}, total=False)

ModelTargetFilterOption = TypedDict('ModelTargetFilterOption', {
    'display_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'selected': NotRequired[bool],
    'url': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelTargetReviewsResponseDoc = TypedDict('ModelTargetReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTargetReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTargetReviewsResponse = TypedDict('ModelTargetReviewsResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'reviews': NotRequired[list[ModelTargetReview]],
    'source_url': NotRequired[str],
    'tcin': NotRequired[str],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelTargetReview = TypedDict('ModelTargetReview', {
    'author': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'helpful': NotRequired[int],
    'id': NotRequired[str],
    'rating': NotRequired[int],
    'submitted_at': NotRequired[str],
    'syndicated': NotRequired[bool],
    'text': NotRequired[str],
    'title': NotRequired[str],
    'verified': NotRequired[bool],
}, total=False)

ModelTargetQuestionsResponseDoc = TypedDict('ModelTargetQuestionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTargetQuestionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTargetQuestionsResponse = TypedDict('ModelTargetQuestionsResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'questions': NotRequired[list[ModelTargetQuestion]],
    'source_url': NotRequired[str],
    'tcin': NotRequired[str],
    'total_pages': NotRequired[int],
}, total=False)

ModelTargetQuestion = TypedDict('ModelTargetQuestion', {
    'answers': NotRequired[list[ModelTargetAnswer]],
    'author': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'helpful': NotRequired[int],
    'id': NotRequired[str],
    'submitted_at': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelTargetAnswer = TypedDict('ModelTargetAnswer', {
    'author': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'helpful': NotRequired[int],
    'id': NotRequired[str],
    'submitted_at': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelTargetProductResponseDoc = TypedDict('ModelTargetProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTargetProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTargetProductResponse = TypedDict('ModelTargetProductResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'product': NotRequired[ModelTargetProduct],
    'source_url': NotRequired[str],
    'store_id': NotRequired[int],
}, total=False)

ModelTargetProduct = TypedDict('ModelTargetProduct', {
    'availability': NotRequired[ModelTargetAvailability],
    'brand': NotRequired[str],
    'breadcrumbs': NotRequired[list[ModelTargetBreadcrumb]],
    'bullets': NotRequired[list[str]],
    'category': NotRequired[str],
    'category_id': NotRequired[str],
    'container_extras': NotRequired[dict[str, Any]],
    'description': NotRequired[str],
    'dpci': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'images': NotRequired[list[str]],
    'item_type': NotRequired[str],
    'parent_category_id': NotRequired[str],
    'parent_tcin': NotRequired[str],
    'price': NotRequired[ModelTargetPrice],
    'primary_image_url': NotRequired[str],
    'rating': NotRequired[ModelTargetRating],
    'specifications': NotRequired[list[str]],
    'tcin': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTargetBreadcrumb = TypedDict('ModelTargetBreadcrumb', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTargetAvailability = TypedDict('ModelTargetAvailability', {
    'backup_store': NotRequired[bool],
    'primary_store': NotRequired[bool],
    'scheduled_delivery': NotRequired[bool],
    'shipping': NotRequired[bool],
    'sold_out': NotRequired[bool],
}, total=False)

ModelTargetFilterOptionsResponseDoc = TypedDict('ModelTargetFilterOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTargetFilterOptionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTargetFilterOptionsResponse = TypedDict('ModelTargetFilterOptionsResponse', {
    'applied_filter_ids': NotRequired[list[str]],
    'category_id': NotRequired[str],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filter_groups': NotRequired[list[ModelTargetFilterGroup]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'store_id': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelTargetCategoryProductsResponseDoc = TypedDict('ModelTargetCategoryProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTargetCategoryProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTargetCategoryProductsResponse = TypedDict('ModelTargetCategoryProductsResponse', {
    'applied_filter_ids': NotRequired[list[str]],
    'category_id': NotRequired[str],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filter_groups': NotRequired[list[ModelTargetFilterGroup]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'products': NotRequired[list[ModelTargetProductSummary]],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'store_id': NotRequired[int],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelTargetCategoriesResponseDoc = TypedDict('ModelTargetCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTargetCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTargetCategoriesResponse = TypedDict('ModelTargetCategoriesResponse', {
    'categories': NotRequired[list[ModelTargetCategory]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'group_count': NotRequired[int],
    'groups': NotRequired[list[ModelTargetCategoryGroup]],
    'source_url': NotRequired[str],
}, total=False)

ModelTargetCategoryGroup = TypedDict('ModelTargetCategoryGroup', {
    'categories': NotRequired[list[ModelTargetCategory]],
    'name': NotRequired[str],
}, total=False)

ModelTargetCategory = TypedDict('ModelTargetCategory', {
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

TargetCategoriesResponse = ModelTargetCategoriesResponseDoc
TargetCategoriesParams = TypedDict('TargetCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TargetCategoryProductsResponse = ModelTargetCategoryProductsResponseDoc
TargetCategoryProductsParams = TypedDict('TargetCategoryProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'featured', 'price-low', 'price-high', 'rating', 'bestselling', 'newest']],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetFilterOptionsResponse = ModelTargetFilterOptionsResponseDoc
TargetFilterOptionsParams = TypedDict('TargetFilterOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'category_id': NotRequired[str],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetProductResponse = ModelTargetProductResponseDoc
TargetProductParams = TypedDict('TargetProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tcin': Required[str],
    'store_id': NotRequired[int],
}, total=False)

TargetQuestionsResponse = ModelTargetQuestionsResponseDoc
TargetQuestionsParams = TypedDict('TargetQuestionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tcin': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TargetReviewsResponse = ModelTargetReviewsResponseDoc
TargetReviewsParams = TypedDict('TargetReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tcin': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TargetSearchResponse = ModelTargetSearchResponseDoc
TargetSearchParams = TypedDict('TargetSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'featured', 'price-low', 'price-high', 'rating', 'bestselling', 'newest']],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetStoresResponse = ModelTargetStoresResponseDoc
TargetStoresParams = TypedDict('TargetStoresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'place': Required[str],
    'limit': NotRequired[int],
    'within': NotRequired[int],
}, total=False)

class TargetGroup:
    @overload
    def categories(self, **params: Unpack[TargetCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[TargetCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[TargetCategoriesDefaultParams]) -> TargetCategoriesResponse: ...
    @overload
    def category_products(self, **params: Unpack[TargetCategoryProductsStreamParams]) -> BinaryIO: ...
    @overload
    def category_products(self, **params: Unpack[TargetCategoryProductsTextResponseParams]) -> str: ...
    @overload
    def category_products(self, **params: Unpack[TargetCategoryProductsDefaultParams]) -> TargetCategoryProductsResponse: ...
    @overload
    def filter_options(self, **params: Unpack[TargetFilterOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def filter_options(self, **params: Unpack[TargetFilterOptionsTextResponseParams]) -> str: ...
    @overload
    def filter_options(self, **params: Unpack[TargetFilterOptionsDefaultParams]) -> TargetFilterOptionsResponse: ...
    @overload
    def product(self, **params: Unpack[TargetProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[TargetProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[TargetProductDefaultParams]) -> TargetProductResponse: ...
    @overload
    def questions(self, **params: Unpack[TargetQuestionsStreamParams]) -> BinaryIO: ...
    @overload
    def questions(self, **params: Unpack[TargetQuestionsTextResponseParams]) -> str: ...
    @overload
    def questions(self, **params: Unpack[TargetQuestionsDefaultParams]) -> TargetQuestionsResponse: ...
    @overload
    def reviews(self, **params: Unpack[TargetReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[TargetReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[TargetReviewsDefaultParams]) -> TargetReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[TargetSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TargetSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TargetSearchDefaultParams]) -> TargetSearchResponse: ...
    @overload
    def stores(self, **params: Unpack[TargetStoresStreamParams]) -> BinaryIO: ...
    @overload
    def stores(self, **params: Unpack[TargetStoresTextResponseParams]) -> str: ...
    @overload
    def stores(self, **params: Unpack[TargetStoresDefaultParams]) -> TargetStoresResponse: ...

OperationId = Literal[
    'target-categories',
    'target-category-products',
    'target-filter-options',
    'target-product',
    'target-questions',
    'target-reviews',
    'target-search',
    'target-stores',
]

class CrawloraClient:
    target: TargetGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['target-categories'],
        params: TargetCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['target-category-products'],
        params: TargetCategoryProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetCategoryProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['target-filter-options'],
        params: TargetFilterOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetFilterOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['target-product'],
        params: TargetProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['target-questions'],
        params: TargetQuestionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetQuestionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['target-reviews'],
        params: TargetReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['target-search'],
        params: TargetSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['target-stores'],
        params: TargetStoresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetStoresResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['target-categories'],
        params: TargetCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['target-category-products'],
        params: TargetCategoryProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetCategoryProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['target-filter-options'],
        params: TargetFilterOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetFilterOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['target-product'],
        params: TargetProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['target-questions'],
        params: TargetQuestionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetQuestionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['target-reviews'],
        params: TargetReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['target-search'],
        params: TargetSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['target-stores'],
        params: TargetStoresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TargetStoresResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class TargetClient(CrawloraClient):
    def __enter__(self) -> TargetClient: ...
    @overload
    def categories(self, **params: Unpack[TargetCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[TargetCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[TargetCategoriesDefaultParams]) -> TargetCategoriesResponse: ...
    @overload
    def category_products(self, **params: Unpack[TargetCategoryProductsStreamParams]) -> BinaryIO: ...
    @overload
    def category_products(self, **params: Unpack[TargetCategoryProductsTextResponseParams]) -> str: ...
    @overload
    def category_products(self, **params: Unpack[TargetCategoryProductsDefaultParams]) -> TargetCategoryProductsResponse: ...
    @overload
    def filter_options(self, **params: Unpack[TargetFilterOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def filter_options(self, **params: Unpack[TargetFilterOptionsTextResponseParams]) -> str: ...
    @overload
    def filter_options(self, **params: Unpack[TargetFilterOptionsDefaultParams]) -> TargetFilterOptionsResponse: ...
    @overload
    def product(self, **params: Unpack[TargetProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[TargetProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[TargetProductDefaultParams]) -> TargetProductResponse: ...
    @overload
    def questions(self, **params: Unpack[TargetQuestionsStreamParams]) -> BinaryIO: ...
    @overload
    def questions(self, **params: Unpack[TargetQuestionsTextResponseParams]) -> str: ...
    @overload
    def questions(self, **params: Unpack[TargetQuestionsDefaultParams]) -> TargetQuestionsResponse: ...
    @overload
    def reviews(self, **params: Unpack[TargetReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[TargetReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[TargetReviewsDefaultParams]) -> TargetReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[TargetSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TargetSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TargetSearchDefaultParams]) -> TargetSearchResponse: ...
    @overload
    def stores(self, **params: Unpack[TargetStoresStreamParams]) -> BinaryIO: ...
    @overload
    def stores(self, **params: Unpack[TargetStoresTextResponseParams]) -> str: ...
    @overload
    def stores(self, **params: Unpack[TargetStoresDefaultParams]) -> TargetStoresResponse: ...

class AsyncTargetClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncTargetClient: ...
    target: _AsyncTargetGroup
    @overload
    async def categories(self, **params: Unpack[TargetCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[TargetCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[TargetCategoriesDefaultParams]) -> TargetCategoriesResponse: ...
    @overload
    async def category_products(self, **params: Unpack[TargetCategoryProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_products(self, **params: Unpack[TargetCategoryProductsTextResponseParams]) -> str: ...
    @overload
    async def category_products(self, **params: Unpack[TargetCategoryProductsDefaultParams]) -> TargetCategoryProductsResponse: ...
    @overload
    async def filter_options(self, **params: Unpack[TargetFilterOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def filter_options(self, **params: Unpack[TargetFilterOptionsTextResponseParams]) -> str: ...
    @overload
    async def filter_options(self, **params: Unpack[TargetFilterOptionsDefaultParams]) -> TargetFilterOptionsResponse: ...
    @overload
    async def product(self, **params: Unpack[TargetProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[TargetProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[TargetProductDefaultParams]) -> TargetProductResponse: ...
    @overload
    async def questions(self, **params: Unpack[TargetQuestionsStreamParams]) -> BinaryIO: ...
    @overload
    async def questions(self, **params: Unpack[TargetQuestionsTextResponseParams]) -> str: ...
    @overload
    async def questions(self, **params: Unpack[TargetQuestionsDefaultParams]) -> TargetQuestionsResponse: ...
    @overload
    async def reviews(self, **params: Unpack[TargetReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[TargetReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[TargetReviewsDefaultParams]) -> TargetReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[TargetSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TargetSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TargetSearchDefaultParams]) -> TargetSearchResponse: ...
    @overload
    async def stores(self, **params: Unpack[TargetStoresStreamParams]) -> BinaryIO: ...
    @overload
    async def stores(self, **params: Unpack[TargetStoresTextResponseParams]) -> str: ...
    @overload
    async def stores(self, **params: Unpack[TargetStoresDefaultParams]) -> TargetStoresResponse: ...

class _AsyncTargetGroup:
    @overload
    async def categories(self, **params: Unpack[TargetCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[TargetCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[TargetCategoriesDefaultParams]) -> TargetCategoriesResponse: ...
    @overload
    async def category_products(self, **params: Unpack[TargetCategoryProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_products(self, **params: Unpack[TargetCategoryProductsTextResponseParams]) -> str: ...
    @overload
    async def category_products(self, **params: Unpack[TargetCategoryProductsDefaultParams]) -> TargetCategoryProductsResponse: ...
    @overload
    async def filter_options(self, **params: Unpack[TargetFilterOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def filter_options(self, **params: Unpack[TargetFilterOptionsTextResponseParams]) -> str: ...
    @overload
    async def filter_options(self, **params: Unpack[TargetFilterOptionsDefaultParams]) -> TargetFilterOptionsResponse: ...
    @overload
    async def product(self, **params: Unpack[TargetProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[TargetProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[TargetProductDefaultParams]) -> TargetProductResponse: ...
    @overload
    async def questions(self, **params: Unpack[TargetQuestionsStreamParams]) -> BinaryIO: ...
    @overload
    async def questions(self, **params: Unpack[TargetQuestionsTextResponseParams]) -> str: ...
    @overload
    async def questions(self, **params: Unpack[TargetQuestionsDefaultParams]) -> TargetQuestionsResponse: ...
    @overload
    async def reviews(self, **params: Unpack[TargetReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[TargetReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[TargetReviewsDefaultParams]) -> TargetReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[TargetSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TargetSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TargetSearchDefaultParams]) -> TargetSearchResponse: ...
    @overload
    async def stores(self, **params: Unpack[TargetStoresStreamParams]) -> BinaryIO: ...
    @overload
    async def stores(self, **params: Unpack[TargetStoresTextResponseParams]) -> str: ...
    @overload
    async def stores(self, **params: Unpack[TargetStoresDefaultParams]) -> TargetStoresResponse: ...

TargetCategoriesDefaultParams = TypedDict('TargetCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TargetCategoriesTextResponseParams = TypedDict('TargetCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TargetCategoriesStreamParams = TypedDict('TargetCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TargetCategoryProductsDefaultParams = TypedDict('TargetCategoryProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'featured', 'price-low', 'price-high', 'rating', 'bestselling', 'newest']],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetCategoryProductsTextResponseParams = TypedDict('TargetCategoryProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'featured', 'price-low', 'price-high', 'rating', 'bestselling', 'newest']],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetCategoryProductsStreamParams = TypedDict('TargetCategoryProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'featured', 'price-low', 'price-high', 'rating', 'bestselling', 'newest']],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetFilterOptionsDefaultParams = TypedDict('TargetFilterOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'category_id': NotRequired[str],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetFilterOptionsTextResponseParams = TypedDict('TargetFilterOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'category_id': NotRequired[str],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetFilterOptionsStreamParams = TypedDict('TargetFilterOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'category_id': NotRequired[str],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetProductDefaultParams = TypedDict('TargetProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tcin': Required[str],
    'store_id': NotRequired[int],
}, total=False)

TargetProductTextResponseParams = TypedDict('TargetProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tcin': Required[str],
    'store_id': NotRequired[int],
}, total=False)

TargetProductStreamParams = TypedDict('TargetProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tcin': Required[str],
    'store_id': NotRequired[int],
}, total=False)

TargetQuestionsDefaultParams = TypedDict('TargetQuestionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tcin': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TargetQuestionsTextResponseParams = TypedDict('TargetQuestionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tcin': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TargetQuestionsStreamParams = TypedDict('TargetQuestionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tcin': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TargetReviewsDefaultParams = TypedDict('TargetReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tcin': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TargetReviewsTextResponseParams = TypedDict('TargetReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tcin': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TargetReviewsStreamParams = TypedDict('TargetReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tcin': Required[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

TargetSearchDefaultParams = TypedDict('TargetSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'featured', 'price-low', 'price-high', 'rating', 'bestselling', 'newest']],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetSearchTextResponseParams = TypedDict('TargetSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'featured', 'price-low', 'price-high', 'rating', 'bestselling', 'newest']],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetSearchStreamParams = TypedDict('TargetSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'featured', 'price-low', 'price-high', 'rating', 'bestselling', 'newest']],
    'store_id': NotRequired[int],
    'filter_ids': NotRequired[str],
}, total=False)

TargetStoresDefaultParams = TypedDict('TargetStoresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'place': Required[str],
    'limit': NotRequired[int],
    'within': NotRequired[int],
}, total=False)

TargetStoresTextResponseParams = TypedDict('TargetStoresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'place': Required[str],
    'limit': NotRequired[int],
    'within': NotRequired[int],
}, total=False)

TargetStoresStreamParams = TypedDict('TargetStoresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'place': Required[str],
    'limit': NotRequired[int],
    'within': NotRequired[int],
}, total=False)
