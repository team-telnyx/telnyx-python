# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["UsageReportGetOptionsParams"]


class UsageReportGetOptionsParams(TypedDict, total=False):
    product: str
    """
    Product to return options (dimensions and metrics) for, for example
    `sip-trunking` or `messaging`. Omit it to return every product, which is the
    full list of valid `product` values.
    """

    authorization_bearer: str
    """Authenticates the request with your Telnyx API V2 KEY"""
