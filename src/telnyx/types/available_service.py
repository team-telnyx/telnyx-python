# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypeAlias

__all__ = ["AvailableService"]

AvailableService: TypeAlias = Literal[
    "cloud_vpn",
    "dns_server",
    "ng_private_wireless_gateway",
    "private_wireless_gateway",
    "public_internet_gateway",
    "tailscale_subnet_router",
    "virtual_cross_connect",
    "wireless_pcef",
]
