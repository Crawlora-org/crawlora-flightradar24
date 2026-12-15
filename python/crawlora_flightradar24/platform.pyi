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

ModelFlightradar24Flightradar24ResponseDoc = TypedDict('ModelFlightradar24Flightradar24ResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

Flightradar24AircraftResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AircraftParams = TypedDict('Flightradar24AircraftParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'registration': Required[str],
    'date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

Flightradar24AircraftFamiliesResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AircraftFamiliesParams = TypedDict('Flightradar24AircraftFamiliesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

Flightradar24AirlineResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AirlineParams = TypedDict('Flightradar24AirlineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'airline': Required[str],
}, total=False)

Flightradar24AirlinesResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AirlinesParams = TypedDict('Flightradar24AirlinesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

Flightradar24AirportResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AirportParams = TypedDict('Flightradar24AirportParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
    'plugin': NotRequired[Literal['details', 'flightdiary', 'schedule', 'weather', 'runways', 'satelliteImage', 'scheduledRoutesStatistics']],
    'satellite_scale': NotRequired[Literal['1', '2', '4']],
    'schedule_mode': NotRequired[Literal['arrivals', 'departures']],
    'schedule_timestamp': NotRequired[int],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

Flightradar24AirportOverviewResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AirportOverviewParams = TypedDict('Flightradar24AirportOverviewParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
}, total=False)

Flightradar24AirportsResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AirportsParams = TypedDict('Flightradar24AirportsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

Flightradar24AirportsCountryResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AirportsCountryParams = TypedDict('Flightradar24AirportsCountryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': Required[str],
    'state': NotRequired[str],
}, total=False)

Flightradar24AirportDisruptionsResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AirportDisruptionsParams = TypedDict('Flightradar24AirportDisruptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'continent': NotRequired[Literal['worldwide', 'europe', 'north-america', 'south-america', 'asia', 'africa', 'oceania', 'antarctica']],
    'period': NotRequired[Literal['live', 'today', 'yesterday', 'tomorrow']],
    'type': NotRequired[Literal['arrivals', 'departures', 'both']],
    'indices': NotRequired[bool],
}, total=False)

Flightradar24AirportTrafficStatsResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24AirportTrafficStatsParams = TypedDict('Flightradar24AirportTrafficStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

Flightradar24FlightResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24FlightParams = TypedDict('Flightradar24FlightParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'flight': Required[str],
}, total=False)

Flightradar24FlightsResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24FlightsParams = TypedDict('Flightradar24FlightsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'fetch_by': Required[Literal['flight', 'reg']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

Flightradar24FlightHistoryResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24FlightHistoryParams = TypedDict('Flightradar24FlightHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'number': Required[str],
    'date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

Flightradar24FindResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24FindParams = TypedDict('Flightradar24FindParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['airport', 'operator', 'live', 'schedule', 'aircraft']],
}, total=False)

Flightradar24StatisticsResponse = ModelFlightradar24Flightradar24ResponseDoc
Flightradar24StatisticsParams = TypedDict('Flightradar24StatisticsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class Flightradar24Group:
    @overload
    def aircraft(self, **params: Unpack[Flightradar24AircraftStreamParams]) -> BinaryIO: ...
    @overload
    def aircraft(self, **params: Unpack[Flightradar24AircraftTextResponseParams]) -> str: ...
    @overload
    def aircraft(self, **params: Unpack[Flightradar24AircraftDefaultParams]) -> Flightradar24AircraftResponse: ...
    @overload
    def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesStreamParams]) -> BinaryIO: ...
    @overload
    def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesTextResponseParams]) -> str: ...
    @overload
    def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesDefaultParams]) -> Flightradar24AircraftFamiliesResponse: ...
    @overload
    def airline(self, **params: Unpack[Flightradar24AirlineStreamParams]) -> BinaryIO: ...
    @overload
    def airline(self, **params: Unpack[Flightradar24AirlineTextResponseParams]) -> str: ...
    @overload
    def airline(self, **params: Unpack[Flightradar24AirlineDefaultParams]) -> Flightradar24AirlineResponse: ...
    @overload
    def airlines(self, **params: Unpack[Flightradar24AirlinesStreamParams]) -> BinaryIO: ...
    @overload
    def airlines(self, **params: Unpack[Flightradar24AirlinesTextResponseParams]) -> str: ...
    @overload
    def airlines(self, **params: Unpack[Flightradar24AirlinesDefaultParams]) -> Flightradar24AirlinesResponse: ...
    @overload
    def airport(self, **params: Unpack[Flightradar24AirportStreamParams]) -> BinaryIO: ...
    @overload
    def airport(self, **params: Unpack[Flightradar24AirportTextResponseParams]) -> str: ...
    @overload
    def airport(self, **params: Unpack[Flightradar24AirportDefaultParams]) -> Flightradar24AirportResponse: ...
    @overload
    def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewStreamParams]) -> BinaryIO: ...
    @overload
    def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewTextResponseParams]) -> str: ...
    @overload
    def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewDefaultParams]) -> Flightradar24AirportOverviewResponse: ...
    @overload
    def airports(self, **params: Unpack[Flightradar24AirportsStreamParams]) -> BinaryIO: ...
    @overload
    def airports(self, **params: Unpack[Flightradar24AirportsTextResponseParams]) -> str: ...
    @overload
    def airports(self, **params: Unpack[Flightradar24AirportsDefaultParams]) -> Flightradar24AirportsResponse: ...
    @overload
    def airports_country(self, **params: Unpack[Flightradar24AirportsCountryStreamParams]) -> BinaryIO: ...
    @overload
    def airports_country(self, **params: Unpack[Flightradar24AirportsCountryTextResponseParams]) -> str: ...
    @overload
    def airports_country(self, **params: Unpack[Flightradar24AirportsCountryDefaultParams]) -> Flightradar24AirportsCountryResponse: ...
    @overload
    def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsStreamParams]) -> BinaryIO: ...
    @overload
    def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsTextResponseParams]) -> str: ...
    @overload
    def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsDefaultParams]) -> Flightradar24AirportDisruptionsResponse: ...
    @overload
    def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsStreamParams]) -> BinaryIO: ...
    @overload
    def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsTextResponseParams]) -> str: ...
    @overload
    def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsDefaultParams]) -> Flightradar24AirportTrafficStatsResponse: ...
    @overload
    def flight(self, **params: Unpack[Flightradar24FlightStreamParams]) -> BinaryIO: ...
    @overload
    def flight(self, **params: Unpack[Flightradar24FlightTextResponseParams]) -> str: ...
    @overload
    def flight(self, **params: Unpack[Flightradar24FlightDefaultParams]) -> Flightradar24FlightResponse: ...
    @overload
    def flights(self, **params: Unpack[Flightradar24FlightsStreamParams]) -> BinaryIO: ...
    @overload
    def flights(self, **params: Unpack[Flightradar24FlightsTextResponseParams]) -> str: ...
    @overload
    def flights(self, **params: Unpack[Flightradar24FlightsDefaultParams]) -> Flightradar24FlightsResponse: ...
    @overload
    def flight_history(self, **params: Unpack[Flightradar24FlightHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def flight_history(self, **params: Unpack[Flightradar24FlightHistoryTextResponseParams]) -> str: ...
    @overload
    def flight_history(self, **params: Unpack[Flightradar24FlightHistoryDefaultParams]) -> Flightradar24FlightHistoryResponse: ...
    @overload
    def find(self, **params: Unpack[Flightradar24FindStreamParams]) -> BinaryIO: ...
    @overload
    def find(self, **params: Unpack[Flightradar24FindTextResponseParams]) -> str: ...
    @overload
    def find(self, **params: Unpack[Flightradar24FindDefaultParams]) -> Flightradar24FindResponse: ...
    @overload
    def statistics(self, **params: Unpack[Flightradar24StatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def statistics(self, **params: Unpack[Flightradar24StatisticsTextResponseParams]) -> str: ...
    @overload
    def statistics(self, **params: Unpack[Flightradar24StatisticsDefaultParams]) -> Flightradar24StatisticsResponse: ...

OperationId = Literal[
    'flightradar24-aircraft',
    'flightradar24-aircraft-families',
    'flightradar24-airline',
    'flightradar24-airlines',
    'flightradar24-airport',
    'flightradar24-airport-overview',
    'flightradar24-airports',
    'flightradar24-airports-country',
    'flightradar24-airport-disruptions',
    'flightradar24-airport-traffic-stats',
    'flightradar24-flight',
    'flightradar24-flights',
    'flightradar24-flight-history',
    'flightradar24-find',
    'flightradar24-statistics',
]

class CrawloraClient:
    flightradar24: Flightradar24Group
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
        operation_id: Literal['flightradar24-aircraft'],
        params: Flightradar24AircraftParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AircraftResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-aircraft-families'],
        params: Flightradar24AircraftFamiliesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AircraftFamiliesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-airline'],
        params: Flightradar24AirlineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirlineResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-airlines'],
        params: Flightradar24AirlinesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirlinesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-airport'],
        params: Flightradar24AirportParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-airport-overview'],
        params: Flightradar24AirportOverviewParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportOverviewResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-airports'],
        params: Flightradar24AirportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-airports-country'],
        params: Flightradar24AirportsCountryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportsCountryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-airport-disruptions'],
        params: Flightradar24AirportDisruptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportDisruptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-airport-traffic-stats'],
        params: Flightradar24AirportTrafficStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportTrafficStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-flight'],
        params: Flightradar24FlightParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24FlightResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-flights'],
        params: Flightradar24FlightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24FlightsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-flight-history'],
        params: Flightradar24FlightHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24FlightHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-find'],
        params: Flightradar24FindParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24FindResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['flightradar24-statistics'],
        params: Flightradar24StatisticsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24StatisticsResponse: ...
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
        operation_id: Literal['flightradar24-aircraft'],
        params: Flightradar24AircraftParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AircraftResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-aircraft-families'],
        params: Flightradar24AircraftFamiliesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AircraftFamiliesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-airline'],
        params: Flightradar24AirlineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirlineResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-airlines'],
        params: Flightradar24AirlinesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirlinesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-airport'],
        params: Flightradar24AirportParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-airport-overview'],
        params: Flightradar24AirportOverviewParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportOverviewResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-airports'],
        params: Flightradar24AirportsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-airports-country'],
        params: Flightradar24AirportsCountryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportsCountryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-airport-disruptions'],
        params: Flightradar24AirportDisruptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportDisruptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-airport-traffic-stats'],
        params: Flightradar24AirportTrafficStatsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24AirportTrafficStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-flight'],
        params: Flightradar24FlightParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24FlightResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-flights'],
        params: Flightradar24FlightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24FlightsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-flight-history'],
        params: Flightradar24FlightHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24FlightHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-find'],
        params: Flightradar24FindParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24FindResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['flightradar24-statistics'],
        params: Flightradar24StatisticsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Flightradar24StatisticsResponse: ...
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

class Flightradar24Client(CrawloraClient):
    def __enter__(self) -> Flightradar24Client: ...
    @overload
    def aircraft(self, **params: Unpack[Flightradar24AircraftStreamParams]) -> BinaryIO: ...
    @overload
    def aircraft(self, **params: Unpack[Flightradar24AircraftTextResponseParams]) -> str: ...
    @overload
    def aircraft(self, **params: Unpack[Flightradar24AircraftDefaultParams]) -> Flightradar24AircraftResponse: ...
    @overload
    def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesStreamParams]) -> BinaryIO: ...
    @overload
    def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesTextResponseParams]) -> str: ...
    @overload
    def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesDefaultParams]) -> Flightradar24AircraftFamiliesResponse: ...
    @overload
    def airline(self, **params: Unpack[Flightradar24AirlineStreamParams]) -> BinaryIO: ...
    @overload
    def airline(self, **params: Unpack[Flightradar24AirlineTextResponseParams]) -> str: ...
    @overload
    def airline(self, **params: Unpack[Flightradar24AirlineDefaultParams]) -> Flightradar24AirlineResponse: ...
    @overload
    def airlines(self, **params: Unpack[Flightradar24AirlinesStreamParams]) -> BinaryIO: ...
    @overload
    def airlines(self, **params: Unpack[Flightradar24AirlinesTextResponseParams]) -> str: ...
    @overload
    def airlines(self, **params: Unpack[Flightradar24AirlinesDefaultParams]) -> Flightradar24AirlinesResponse: ...
    @overload
    def airport(self, **params: Unpack[Flightradar24AirportStreamParams]) -> BinaryIO: ...
    @overload
    def airport(self, **params: Unpack[Flightradar24AirportTextResponseParams]) -> str: ...
    @overload
    def airport(self, **params: Unpack[Flightradar24AirportDefaultParams]) -> Flightradar24AirportResponse: ...
    @overload
    def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewStreamParams]) -> BinaryIO: ...
    @overload
    def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewTextResponseParams]) -> str: ...
    @overload
    def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewDefaultParams]) -> Flightradar24AirportOverviewResponse: ...
    @overload
    def airports(self, **params: Unpack[Flightradar24AirportsStreamParams]) -> BinaryIO: ...
    @overload
    def airports(self, **params: Unpack[Flightradar24AirportsTextResponseParams]) -> str: ...
    @overload
    def airports(self, **params: Unpack[Flightradar24AirportsDefaultParams]) -> Flightradar24AirportsResponse: ...
    @overload
    def airports_country(self, **params: Unpack[Flightradar24AirportsCountryStreamParams]) -> BinaryIO: ...
    @overload
    def airports_country(self, **params: Unpack[Flightradar24AirportsCountryTextResponseParams]) -> str: ...
    @overload
    def airports_country(self, **params: Unpack[Flightradar24AirportsCountryDefaultParams]) -> Flightradar24AirportsCountryResponse: ...
    @overload
    def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsStreamParams]) -> BinaryIO: ...
    @overload
    def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsTextResponseParams]) -> str: ...
    @overload
    def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsDefaultParams]) -> Flightradar24AirportDisruptionsResponse: ...
    @overload
    def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsStreamParams]) -> BinaryIO: ...
    @overload
    def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsTextResponseParams]) -> str: ...
    @overload
    def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsDefaultParams]) -> Flightradar24AirportTrafficStatsResponse: ...
    @overload
    def flight(self, **params: Unpack[Flightradar24FlightStreamParams]) -> BinaryIO: ...
    @overload
    def flight(self, **params: Unpack[Flightradar24FlightTextResponseParams]) -> str: ...
    @overload
    def flight(self, **params: Unpack[Flightradar24FlightDefaultParams]) -> Flightradar24FlightResponse: ...
    @overload
    def flights(self, **params: Unpack[Flightradar24FlightsStreamParams]) -> BinaryIO: ...
    @overload
    def flights(self, **params: Unpack[Flightradar24FlightsTextResponseParams]) -> str: ...
    @overload
    def flights(self, **params: Unpack[Flightradar24FlightsDefaultParams]) -> Flightradar24FlightsResponse: ...
    @overload
    def flight_history(self, **params: Unpack[Flightradar24FlightHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def flight_history(self, **params: Unpack[Flightradar24FlightHistoryTextResponseParams]) -> str: ...
    @overload
    def flight_history(self, **params: Unpack[Flightradar24FlightHistoryDefaultParams]) -> Flightradar24FlightHistoryResponse: ...
    @overload
    def find(self, **params: Unpack[Flightradar24FindStreamParams]) -> BinaryIO: ...
    @overload
    def find(self, **params: Unpack[Flightradar24FindTextResponseParams]) -> str: ...
    @overload
    def find(self, **params: Unpack[Flightradar24FindDefaultParams]) -> Flightradar24FindResponse: ...
    @overload
    def statistics(self, **params: Unpack[Flightradar24StatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def statistics(self, **params: Unpack[Flightradar24StatisticsTextResponseParams]) -> str: ...
    @overload
    def statistics(self, **params: Unpack[Flightradar24StatisticsDefaultParams]) -> Flightradar24StatisticsResponse: ...

class AsyncFlightradar24Client(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncFlightradar24Client: ...
    flightradar24: _AsyncFlightradar24Group
    @overload
    async def aircraft(self, **params: Unpack[Flightradar24AircraftStreamParams]) -> BinaryIO: ...
    @overload
    async def aircraft(self, **params: Unpack[Flightradar24AircraftTextResponseParams]) -> str: ...
    @overload
    async def aircraft(self, **params: Unpack[Flightradar24AircraftDefaultParams]) -> Flightradar24AircraftResponse: ...
    @overload
    async def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesStreamParams]) -> BinaryIO: ...
    @overload
    async def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesTextResponseParams]) -> str: ...
    @overload
    async def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesDefaultParams]) -> Flightradar24AircraftFamiliesResponse: ...
    @overload
    async def airline(self, **params: Unpack[Flightradar24AirlineStreamParams]) -> BinaryIO: ...
    @overload
    async def airline(self, **params: Unpack[Flightradar24AirlineTextResponseParams]) -> str: ...
    @overload
    async def airline(self, **params: Unpack[Flightradar24AirlineDefaultParams]) -> Flightradar24AirlineResponse: ...
    @overload
    async def airlines(self, **params: Unpack[Flightradar24AirlinesStreamParams]) -> BinaryIO: ...
    @overload
    async def airlines(self, **params: Unpack[Flightradar24AirlinesTextResponseParams]) -> str: ...
    @overload
    async def airlines(self, **params: Unpack[Flightradar24AirlinesDefaultParams]) -> Flightradar24AirlinesResponse: ...
    @overload
    async def airport(self, **params: Unpack[Flightradar24AirportStreamParams]) -> BinaryIO: ...
    @overload
    async def airport(self, **params: Unpack[Flightradar24AirportTextResponseParams]) -> str: ...
    @overload
    async def airport(self, **params: Unpack[Flightradar24AirportDefaultParams]) -> Flightradar24AirportResponse: ...
    @overload
    async def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewTextResponseParams]) -> str: ...
    @overload
    async def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewDefaultParams]) -> Flightradar24AirportOverviewResponse: ...
    @overload
    async def airports(self, **params: Unpack[Flightradar24AirportsStreamParams]) -> BinaryIO: ...
    @overload
    async def airports(self, **params: Unpack[Flightradar24AirportsTextResponseParams]) -> str: ...
    @overload
    async def airports(self, **params: Unpack[Flightradar24AirportsDefaultParams]) -> Flightradar24AirportsResponse: ...
    @overload
    async def airports_country(self, **params: Unpack[Flightradar24AirportsCountryStreamParams]) -> BinaryIO: ...
    @overload
    async def airports_country(self, **params: Unpack[Flightradar24AirportsCountryTextResponseParams]) -> str: ...
    @overload
    async def airports_country(self, **params: Unpack[Flightradar24AirportsCountryDefaultParams]) -> Flightradar24AirportsCountryResponse: ...
    @overload
    async def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsTextResponseParams]) -> str: ...
    @overload
    async def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsDefaultParams]) -> Flightradar24AirportDisruptionsResponse: ...
    @overload
    async def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsTextResponseParams]) -> str: ...
    @overload
    async def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsDefaultParams]) -> Flightradar24AirportTrafficStatsResponse: ...
    @overload
    async def flight(self, **params: Unpack[Flightradar24FlightStreamParams]) -> BinaryIO: ...
    @overload
    async def flight(self, **params: Unpack[Flightradar24FlightTextResponseParams]) -> str: ...
    @overload
    async def flight(self, **params: Unpack[Flightradar24FlightDefaultParams]) -> Flightradar24FlightResponse: ...
    @overload
    async def flights(self, **params: Unpack[Flightradar24FlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def flights(self, **params: Unpack[Flightradar24FlightsTextResponseParams]) -> str: ...
    @overload
    async def flights(self, **params: Unpack[Flightradar24FlightsDefaultParams]) -> Flightradar24FlightsResponse: ...
    @overload
    async def flight_history(self, **params: Unpack[Flightradar24FlightHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def flight_history(self, **params: Unpack[Flightradar24FlightHistoryTextResponseParams]) -> str: ...
    @overload
    async def flight_history(self, **params: Unpack[Flightradar24FlightHistoryDefaultParams]) -> Flightradar24FlightHistoryResponse: ...
    @overload
    async def find(self, **params: Unpack[Flightradar24FindStreamParams]) -> BinaryIO: ...
    @overload
    async def find(self, **params: Unpack[Flightradar24FindTextResponseParams]) -> str: ...
    @overload
    async def find(self, **params: Unpack[Flightradar24FindDefaultParams]) -> Flightradar24FindResponse: ...
    @overload
    async def statistics(self, **params: Unpack[Flightradar24StatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def statistics(self, **params: Unpack[Flightradar24StatisticsTextResponseParams]) -> str: ...
    @overload
    async def statistics(self, **params: Unpack[Flightradar24StatisticsDefaultParams]) -> Flightradar24StatisticsResponse: ...

class _AsyncFlightradar24Group:
    @overload
    async def aircraft(self, **params: Unpack[Flightradar24AircraftStreamParams]) -> BinaryIO: ...
    @overload
    async def aircraft(self, **params: Unpack[Flightradar24AircraftTextResponseParams]) -> str: ...
    @overload
    async def aircraft(self, **params: Unpack[Flightradar24AircraftDefaultParams]) -> Flightradar24AircraftResponse: ...
    @overload
    async def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesStreamParams]) -> BinaryIO: ...
    @overload
    async def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesTextResponseParams]) -> str: ...
    @overload
    async def aircraft_families(self, **params: Unpack[Flightradar24AircraftFamiliesDefaultParams]) -> Flightradar24AircraftFamiliesResponse: ...
    @overload
    async def airline(self, **params: Unpack[Flightradar24AirlineStreamParams]) -> BinaryIO: ...
    @overload
    async def airline(self, **params: Unpack[Flightradar24AirlineTextResponseParams]) -> str: ...
    @overload
    async def airline(self, **params: Unpack[Flightradar24AirlineDefaultParams]) -> Flightradar24AirlineResponse: ...
    @overload
    async def airlines(self, **params: Unpack[Flightradar24AirlinesStreamParams]) -> BinaryIO: ...
    @overload
    async def airlines(self, **params: Unpack[Flightradar24AirlinesTextResponseParams]) -> str: ...
    @overload
    async def airlines(self, **params: Unpack[Flightradar24AirlinesDefaultParams]) -> Flightradar24AirlinesResponse: ...
    @overload
    async def airport(self, **params: Unpack[Flightradar24AirportStreamParams]) -> BinaryIO: ...
    @overload
    async def airport(self, **params: Unpack[Flightradar24AirportTextResponseParams]) -> str: ...
    @overload
    async def airport(self, **params: Unpack[Flightradar24AirportDefaultParams]) -> Flightradar24AirportResponse: ...
    @overload
    async def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewTextResponseParams]) -> str: ...
    @overload
    async def airport_overview(self, **params: Unpack[Flightradar24AirportOverviewDefaultParams]) -> Flightradar24AirportOverviewResponse: ...
    @overload
    async def airports(self, **params: Unpack[Flightradar24AirportsStreamParams]) -> BinaryIO: ...
    @overload
    async def airports(self, **params: Unpack[Flightradar24AirportsTextResponseParams]) -> str: ...
    @overload
    async def airports(self, **params: Unpack[Flightradar24AirportsDefaultParams]) -> Flightradar24AirportsResponse: ...
    @overload
    async def airports_country(self, **params: Unpack[Flightradar24AirportsCountryStreamParams]) -> BinaryIO: ...
    @overload
    async def airports_country(self, **params: Unpack[Flightradar24AirportsCountryTextResponseParams]) -> str: ...
    @overload
    async def airports_country(self, **params: Unpack[Flightradar24AirportsCountryDefaultParams]) -> Flightradar24AirportsCountryResponse: ...
    @overload
    async def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsTextResponseParams]) -> str: ...
    @overload
    async def airport_disruptions(self, **params: Unpack[Flightradar24AirportDisruptionsDefaultParams]) -> Flightradar24AirportDisruptionsResponse: ...
    @overload
    async def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsTextResponseParams]) -> str: ...
    @overload
    async def airport_traffic_stats(self, **params: Unpack[Flightradar24AirportTrafficStatsDefaultParams]) -> Flightradar24AirportTrafficStatsResponse: ...
    @overload
    async def flight(self, **params: Unpack[Flightradar24FlightStreamParams]) -> BinaryIO: ...
    @overload
    async def flight(self, **params: Unpack[Flightradar24FlightTextResponseParams]) -> str: ...
    @overload
    async def flight(self, **params: Unpack[Flightradar24FlightDefaultParams]) -> Flightradar24FlightResponse: ...
    @overload
    async def flights(self, **params: Unpack[Flightradar24FlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def flights(self, **params: Unpack[Flightradar24FlightsTextResponseParams]) -> str: ...
    @overload
    async def flights(self, **params: Unpack[Flightradar24FlightsDefaultParams]) -> Flightradar24FlightsResponse: ...
    @overload
    async def flight_history(self, **params: Unpack[Flightradar24FlightHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def flight_history(self, **params: Unpack[Flightradar24FlightHistoryTextResponseParams]) -> str: ...
    @overload
    async def flight_history(self, **params: Unpack[Flightradar24FlightHistoryDefaultParams]) -> Flightradar24FlightHistoryResponse: ...
    @overload
    async def find(self, **params: Unpack[Flightradar24FindStreamParams]) -> BinaryIO: ...
    @overload
    async def find(self, **params: Unpack[Flightradar24FindTextResponseParams]) -> str: ...
    @overload
    async def find(self, **params: Unpack[Flightradar24FindDefaultParams]) -> Flightradar24FindResponse: ...
    @overload
    async def statistics(self, **params: Unpack[Flightradar24StatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def statistics(self, **params: Unpack[Flightradar24StatisticsTextResponseParams]) -> str: ...
    @overload
    async def statistics(self, **params: Unpack[Flightradar24StatisticsDefaultParams]) -> Flightradar24StatisticsResponse: ...

Flightradar24AircraftDefaultParams = TypedDict('Flightradar24AircraftDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'registration': Required[str],
    'date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

Flightradar24AircraftTextResponseParams = TypedDict('Flightradar24AircraftTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'registration': Required[str],
    'date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

Flightradar24AircraftStreamParams = TypedDict('Flightradar24AircraftStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'registration': Required[str],
    'date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

Flightradar24AircraftFamiliesDefaultParams = TypedDict('Flightradar24AircraftFamiliesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Flightradar24AircraftFamiliesTextResponseParams = TypedDict('Flightradar24AircraftFamiliesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Flightradar24AircraftFamiliesStreamParams = TypedDict('Flightradar24AircraftFamiliesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

Flightradar24AirlineDefaultParams = TypedDict('Flightradar24AirlineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'airline': Required[str],
}, total=False)

Flightradar24AirlineTextResponseParams = TypedDict('Flightradar24AirlineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'airline': Required[str],
}, total=False)

Flightradar24AirlineStreamParams = TypedDict('Flightradar24AirlineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'airline': Required[str],
}, total=False)

Flightradar24AirlinesDefaultParams = TypedDict('Flightradar24AirlinesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Flightradar24AirlinesTextResponseParams = TypedDict('Flightradar24AirlinesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Flightradar24AirlinesStreamParams = TypedDict('Flightradar24AirlinesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

Flightradar24AirportDefaultParams = TypedDict('Flightradar24AirportDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
    'plugin': NotRequired[Literal['details', 'flightdiary', 'schedule', 'weather', 'runways', 'satelliteImage', 'scheduledRoutesStatistics']],
    'satellite_scale': NotRequired[Literal['1', '2', '4']],
    'schedule_mode': NotRequired[Literal['arrivals', 'departures']],
    'schedule_timestamp': NotRequired[int],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

Flightradar24AirportTextResponseParams = TypedDict('Flightradar24AirportTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
    'plugin': NotRequired[Literal['details', 'flightdiary', 'schedule', 'weather', 'runways', 'satelliteImage', 'scheduledRoutesStatistics']],
    'satellite_scale': NotRequired[Literal['1', '2', '4']],
    'schedule_mode': NotRequired[Literal['arrivals', 'departures']],
    'schedule_timestamp': NotRequired[int],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

Flightradar24AirportStreamParams = TypedDict('Flightradar24AirportStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
    'plugin': NotRequired[Literal['details', 'flightdiary', 'schedule', 'weather', 'runways', 'satelliteImage', 'scheduledRoutesStatistics']],
    'satellite_scale': NotRequired[Literal['1', '2', '4']],
    'schedule_mode': NotRequired[Literal['arrivals', 'departures']],
    'schedule_timestamp': NotRequired[int],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

Flightradar24AirportOverviewDefaultParams = TypedDict('Flightradar24AirportOverviewDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
}, total=False)

Flightradar24AirportOverviewTextResponseParams = TypedDict('Flightradar24AirportOverviewTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
}, total=False)

Flightradar24AirportOverviewStreamParams = TypedDict('Flightradar24AirportOverviewStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
}, total=False)

Flightradar24AirportsDefaultParams = TypedDict('Flightradar24AirportsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Flightradar24AirportsTextResponseParams = TypedDict('Flightradar24AirportsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Flightradar24AirportsStreamParams = TypedDict('Flightradar24AirportsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

Flightradar24AirportsCountryDefaultParams = TypedDict('Flightradar24AirportsCountryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': Required[str],
    'state': NotRequired[str],
}, total=False)

Flightradar24AirportsCountryTextResponseParams = TypedDict('Flightradar24AirportsCountryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': Required[str],
    'state': NotRequired[str],
}, total=False)

Flightradar24AirportsCountryStreamParams = TypedDict('Flightradar24AirportsCountryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': Required[str],
    'state': NotRequired[str],
}, total=False)

Flightradar24AirportDisruptionsDefaultParams = TypedDict('Flightradar24AirportDisruptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'continent': NotRequired[Literal['worldwide', 'europe', 'north-america', 'south-america', 'asia', 'africa', 'oceania', 'antarctica']],
    'period': NotRequired[Literal['live', 'today', 'yesterday', 'tomorrow']],
    'type': NotRequired[Literal['arrivals', 'departures', 'both']],
    'indices': NotRequired[bool],
}, total=False)

Flightradar24AirportDisruptionsTextResponseParams = TypedDict('Flightradar24AirportDisruptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'continent': NotRequired[Literal['worldwide', 'europe', 'north-america', 'south-america', 'asia', 'africa', 'oceania', 'antarctica']],
    'period': NotRequired[Literal['live', 'today', 'yesterday', 'tomorrow']],
    'type': NotRequired[Literal['arrivals', 'departures', 'both']],
    'indices': NotRequired[bool],
}, total=False)

Flightradar24AirportDisruptionsStreamParams = TypedDict('Flightradar24AirportDisruptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'continent': NotRequired[Literal['worldwide', 'europe', 'north-america', 'south-america', 'asia', 'africa', 'oceania', 'antarctica']],
    'period': NotRequired[Literal['live', 'today', 'yesterday', 'tomorrow']],
    'type': NotRequired[Literal['arrivals', 'departures', 'both']],
    'indices': NotRequired[bool],
}, total=False)

Flightradar24AirportTrafficStatsDefaultParams = TypedDict('Flightradar24AirportTrafficStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

Flightradar24AirportTrafficStatsTextResponseParams = TypedDict('Flightradar24AirportTrafficStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

Flightradar24AirportTrafficStatsStreamParams = TypedDict('Flightradar24AirportTrafficStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)

Flightradar24FlightDefaultParams = TypedDict('Flightradar24FlightDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'flight': Required[str],
}, total=False)

Flightradar24FlightTextResponseParams = TypedDict('Flightradar24FlightTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'flight': Required[str],
}, total=False)

Flightradar24FlightStreamParams = TypedDict('Flightradar24FlightStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'flight': Required[str],
}, total=False)

Flightradar24FlightsDefaultParams = TypedDict('Flightradar24FlightsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'fetch_by': Required[Literal['flight', 'reg']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

Flightradar24FlightsTextResponseParams = TypedDict('Flightradar24FlightsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'fetch_by': Required[Literal['flight', 'reg']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

Flightradar24FlightsStreamParams = TypedDict('Flightradar24FlightsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'fetch_by': Required[Literal['flight', 'reg']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

Flightradar24FlightHistoryDefaultParams = TypedDict('Flightradar24FlightHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'number': Required[str],
    'date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

Flightradar24FlightHistoryTextResponseParams = TypedDict('Flightradar24FlightHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'number': Required[str],
    'date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

Flightradar24FlightHistoryStreamParams = TypedDict('Flightradar24FlightHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'number': Required[str],
    'date': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

Flightradar24FindDefaultParams = TypedDict('Flightradar24FindDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['airport', 'operator', 'live', 'schedule', 'aircraft']],
}, total=False)

Flightradar24FindTextResponseParams = TypedDict('Flightradar24FindTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['airport', 'operator', 'live', 'schedule', 'aircraft']],
}, total=False)

Flightradar24FindStreamParams = TypedDict('Flightradar24FindStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'limit': NotRequired[int],
    'type': NotRequired[Literal['airport', 'operator', 'live', 'schedule', 'aircraft']],
}, total=False)

Flightradar24StatisticsDefaultParams = TypedDict('Flightradar24StatisticsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Flightradar24StatisticsTextResponseParams = TypedDict('Flightradar24StatisticsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Flightradar24StatisticsStreamParams = TypedDict('Flightradar24StatisticsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
