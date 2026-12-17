# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["NamespaceCreateParams"]


class NamespaceCreateParams(TypedDict, total=False):
    namespace: Required[str]
    """the name of the namespace to create"""

    region: str
    """empty, "us" or "eu" """

    storage: Literal["customer"]
    """Where the namespace's repositories are stored.

    Always `customer`: repositories live in a bucket in the organization's own
    Telnyx Cloud Storage account.
    """
