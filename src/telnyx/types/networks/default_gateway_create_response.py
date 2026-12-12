# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ..._models import BaseModel
from .default_gateway import DefaultGateway

__all__ = ["DefaultGatewayCreateResponse"]


class DefaultGatewayCreateResponse(BaseModel):
    data: Optional[DefaultGateway] = None
