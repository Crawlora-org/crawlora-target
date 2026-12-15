"""Typed Target client for the Crawlora hosted API."""

from .platform import TargetClient, AsyncTargetClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = TargetClient
AsyncClient = AsyncTargetClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Target'
PLATFORM = 'target'
CONTRACT_REVISION = 'sha256:f52e0bd49e2908c63bb1d5c02dad0ac4ac32162d394de7616500b528d4270de4'

__all__ = [
    "TargetClient", "AsyncTargetClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
