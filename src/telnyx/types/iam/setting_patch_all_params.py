# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["SettingPatchAllParams"]


class SettingPatchAllParams(TypedDict, total=False):
    enabled: bool
    """`true` enables IAM for the organization, and `false` disables it."""
