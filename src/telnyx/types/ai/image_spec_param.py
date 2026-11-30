# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["ImageSpecParam"]


class ImageSpecParam(TypedDict, total=False):
    """The container image to run.

    The image must be publicly pullable and have a `linux/amd64` variant.
    """

    ref: Required[str]
    """Image reference, e.g.

    `ghcr.io/acme/trainer:1.4`. The image must be publicly pullable and have a
    `linux/amd64` variant. The registry must be a public DNS name; IP literals,
    `localhost`, single-label hosts and internal registries fail with
    `registry_not_allowed`.
    """
