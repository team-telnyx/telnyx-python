# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from datetime import datetime

from ..._models import BaseModel

__all__ = ["AgentGatewayCaCertificate"]


class AgentGatewayCaCertificate(BaseModel):
    """
    A custom CA certificate trusted by an Agent Gateway instance for outbound HTTPS calls.
    """

    id: str
    """The CA certificate's unique identifier."""

    certificate: str
    """The normalized PEM-encoded X.509 CA certificate."""

    created_at: datetime
    """When the certificate was added to the instance."""

    expires_at: datetime
    """The certificate's `notAfter` expiration timestamp."""

    fingerprint_sha256: str
    """Lowercase hexadecimal SHA-256 fingerprint of the certificate."""

    name: str
    """The label given when the certificate was added."""
