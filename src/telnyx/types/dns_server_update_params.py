# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["DNSServerUpdateParams"]


class DNSServerUpdateParams(TypedDict, total=False):
    forward_zones: Iterable["DNSForwardZoneParam"]
    """Zones whose queries go to resolvers on the Network.

    These zones cannot overlap each other, served zones, or
    `private.telnyxcompute.com`. Zones and forward zones together can contain at
    most 19 names. Forward-zone resolvers must accept DNS over TCP port 53.
    """

    forwarders: SequenceNotStr[str]
    """
    Up to three IPv4 resolvers reachable through the Network for names outside the
    served and forwarded zones. An omitted or empty list uses public upstream
    resolvers instead. Loopback, unspecified, multicast, link-local, and DNS server
    addresses in `172.27.240.0/21` are not allowed.
    """

    name: str
    """A name for the DNS server. The name cannot contain only whitespace."""

    zones: SequenceNotStr[str]
    """Additional zones besides `private.telnyxcompute.com`, which every server serves.

    Names are lowercased without a trailing dot. Zones cannot repeat, nest, or
    overlap the built-in zone or a forward zone. Zones and forward zones together
    can contain at most 19 names.
    """


from .dns_forward_zone_param import DNSForwardZoneParam
