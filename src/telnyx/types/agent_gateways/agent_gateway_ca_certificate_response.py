# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel
from .agent_gateway_ca_certificate import AgentGatewayCaCertificate

__all__ = ["AgentGatewayCaCertificateResponse"]


class AgentGatewayCaCertificateResponse(BaseModel):
    data: AgentGatewayCaCertificate
    """
    A custom CA certificate trusted by an Agent Gateway instance for outbound HTTPS
    calls.
    """
