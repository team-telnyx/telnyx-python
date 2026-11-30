# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from .._models import BaseModel
from .dns_server import DNSServer

__all__ = ["DNSServerRetrieveResponse"]


class DNSServerRetrieveResponse(BaseModel):
    data: Optional[DNSServer] = None
