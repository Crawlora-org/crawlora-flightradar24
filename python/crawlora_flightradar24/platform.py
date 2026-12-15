"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class Flightradar24Client(CrawloraClient):
    """Synchronous Flightradar24 API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-flightradar24-python/0.1.0')
        super().__init__(*args, **kwargs)

    def aircraft(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-aircraft', params, response_type=response_type, timeout=timeout, headers=headers)

    def aircraft_families(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-aircraft-families', params, response_type=response_type, timeout=timeout, headers=headers)

    def airline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-airline', params, response_type=response_type, timeout=timeout, headers=headers)

    def airlines(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-airlines', params, response_type=response_type, timeout=timeout, headers=headers)

    def airport(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-airport', params, response_type=response_type, timeout=timeout, headers=headers)

    def airport_overview(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-airport-overview', params, response_type=response_type, timeout=timeout, headers=headers)

    def airports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-airports', params, response_type=response_type, timeout=timeout, headers=headers)

    def airports_country(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-airports-country', params, response_type=response_type, timeout=timeout, headers=headers)

    def airport_disruptions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-airport-disruptions', params, response_type=response_type, timeout=timeout, headers=headers)

    def airport_traffic_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-airport-traffic-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def flight(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-flight', params, response_type=response_type, timeout=timeout, headers=headers)

    def flights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-flights', params, response_type=response_type, timeout=timeout, headers=headers)

    def flight_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-flight-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def find(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-find', params, response_type=response_type, timeout=timeout, headers=headers)

    def statistics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('flightradar24-statistics', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncFlightradar24Client(AsyncCrawloraClient):
    """Asynchronous Flightradar24 API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-flightradar24-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def aircraft(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-aircraft', params, response_type=response_type, timeout=timeout, headers=headers)

    async def aircraft_families(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-aircraft-families', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-airline', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airlines(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-airlines', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airport(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-airport', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airport_overview(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-airport-overview', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airports(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-airports', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airports_country(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-airports-country', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airport_disruptions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-airport-disruptions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def airport_traffic_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-airport-traffic-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flight(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-flight', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-flights', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flight_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-flight-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def find(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-find', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statistics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('flightradar24-statistics', params, response_type=response_type, timeout=timeout, headers=headers)
