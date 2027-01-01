# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["StorageCreateParams"]


class StorageCreateParams(TypedDict, total=False):
    region: Required[str]
    """
    The Telnyx Cloud Storage region of the bucket: `us-central-1`, `us-east-1` or
    `us-west-1`.
    """

    bucket: str
    """
    The name of an existing bucket in the organization's account: 3 to 63 characters
    of lowercase letters, digits, dots and dashes, starting and ending with a letter
    or digit, and not shaped like an IP address. Omit it to keep the home bucket.
    """
