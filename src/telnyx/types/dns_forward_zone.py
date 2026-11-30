# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List

from .._models import BaseModel

__all__ = ["DNSForwardZone"]


class DNSForwardZone(BaseModel):
    forwarders: List[str]
    """One to three IPv4 resolvers reachable through the Network.

    Public addresses are not allowed.
    """

    zone: str
    """The domain to forward, normalized to lowercase without a trailing dot."""
