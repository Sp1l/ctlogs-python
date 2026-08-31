"""Zero-dependency client for the ctlogs.dev Certificate Transparency API.

Anonymous use works out of the box (per-IP rate limits apply); pass an API
key to raise the monthly quota. Docs: https://api.ctlogs.dev/
"""

from .client import Ctlogs, CtlogsError

__all__ = ["Ctlogs", "CtlogsError"]
__version__ = "0.1.0"
