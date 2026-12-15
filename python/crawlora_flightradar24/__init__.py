"""Typed Flightradar24 client for the Crawlora hosted API."""

from .platform import Flightradar24Client, AsyncFlightradar24Client
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = Flightradar24Client
AsyncClient = AsyncFlightradar24Client
__version__ = '0.1.0'
DISPLAY_NAME = 'Flightradar24'
PLATFORM = 'flightradar24'
CONTRACT_REVISION = 'sha256:1d8a080870642ebdc9417d4dd3d07f4a78f0e94d77e6136a6232f7b72522a817'

__all__ = [
    "Flightradar24Client", "AsyncFlightradar24Client", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
