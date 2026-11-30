# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .dns_forward_zone import DNSForwardZone

__all__ = ["DNSServer"]


class DNSServer(BaseModel):
    id: Optional[str] = None
    """The ID of the DNS server."""

    address: Optional[str] = None
    """The IPv4 address that hosts on the Network query.

    Assigned at creation and unchanged for the lifetime of the server.
    """

    created_at: Optional[datetime] = None
    """The ISO 8601 timestamp when the DNS server was created."""

    forward_zones: Optional[List[DNSForwardZone]] = None
    """Zones whose queries go to resolvers on the Network.

    These zones cannot overlap each other, served zones, or
    `private.telnyxcompute.com`. Zones and forward zones together can contain at
    most 19 names. Forward-zone resolvers must accept DNS over TCP port 53.
    """

    forwarders: Optional[List[str]] = None
    """
    Up to three IPv4 resolvers reachable through the Network for names outside the
    served and forwarded zones. An omitted or empty list uses public upstream
    resolvers instead. Loopback, unspecified, multicast, link-local, and DNS server
    addresses in `172.27.240.0/21` are not allowed.
    """

    name: Optional[str] = None
    """A name for the DNS server. The name cannot contain only whitespace."""

    network_id: Optional[str] = None
    """The ID of the Network that owns the DNS server."""

    record_type: Optional[Literal["dns_server"]] = None
    """The resource type."""

    region_code: Optional[str] = None
    """The region in which to create the DNS server.

    The region must support DNS servers and be available to the account.
    """

    status: Optional[Literal["provisioning", "provisioned", "failed", "deleting"]] = None
    """`provisioning`: deployment is queued or running.

    `provisioned`: the server serves the current configuration. `failed`: deployment
    failed. `deleting`: removal is queued or running. If deployment fails, send
    `PATCH /dns_servers/{id}` with `{}` to retry.
    """

    updated_at: Optional[datetime] = None
    """The ISO 8601 timestamp when the DNS server was last updated."""

    zones: Optional[List[str]] = None
    """Additional zones besides `private.telnyxcompute.com`, which every server serves.

    Names are lowercased without a trailing dot. Zones cannot repeat, nest, or
    overlap the built-in zone or a forward zone. Zones and forward zones together
    can contain at most 19 names.
    """
