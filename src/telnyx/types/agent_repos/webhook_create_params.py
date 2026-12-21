# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["WebhookCreateParams"]


class WebhookCreateParams(TypedDict, total=False):
    secret: Required[str]
    """The signing secret, 16 to 256 characters."""

    url: Required[str]
    """Where events are delivered; an absolute https URL."""

    enabled: bool
    """Whether delivery is enabled. Defaults to false."""
