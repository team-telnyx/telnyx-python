# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["DNSForwardZoneParam"]


class DNSForwardZoneParam(TypedDict, total=False):
    forwarders: Required[SequenceNotStr[str]]
    """One to three IPv4 resolvers reachable through the Network.

    Public addresses are not allowed.
    """

    zone: Required[str]
    """The domain to forward, normalized to lowercase without a trailing dot."""
