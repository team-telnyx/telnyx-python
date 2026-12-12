# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from .._models import BaseModel
from .netapps_wireguard_peer import NetappsWireguardPeer

__all__ = ["WireguardPeerCreateResponse"]


class WireguardPeerCreateResponse(BaseModel):
    data: Optional[NetappsWireguardPeer] = None
