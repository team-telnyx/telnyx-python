# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["CaCertificateCreateParams"]


class CaCertificateCreateParams(TypedDict, total=False):
    certificate: Required[str]
    """A single PEM-encoded X.509 CA certificate (`-----BEGIN CERTIFICATE-----` ...

    `-----END CERTIFICATE-----`).
    """

    name: Required[str]
    """A human-readable label for the CA certificate."""
