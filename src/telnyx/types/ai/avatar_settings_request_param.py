# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["AvatarSettingsRequestParam"]


class AvatarSettingsRequestParam(TypedDict, total=False):
    """Configuration for the Telnyx open-source avatar provider.

    Use a stock avatar or an organization-owned custom avatar returned by the Avatars API. Discover the available stock catalog with GET /v2/ai/avatars and filter[avatar_type]=stock; follow meta.total_pages to load every page. Set exactly one non-null background selector: `background_id` for a preset, or `background_color` for a solid color. Omit the unused selector or set it to null. Both set, neither set, or an invalid color returns HTTP 400. Saved configurations return only the selected background field. The selected background is composited behind the avatar across the full video frame before video encoding; it applies when a new avatar session starts. Updating the saved configuration does not change an active session.
    """

    avatar_id: Required["AvatarID"]
    """The Telnyx stock avatar or organization-owned custom avatar to render."""

    model: Required[Literal["foxtrot-1"]]
    """Required avatar model identifier, separate from `avatar_id`.

    The supported value is `foxtrot-1`. Omission, null, and unsupported model
    identifiers are rejected.
    """

    provider: Required[Literal["telnyx"]]
    """Selects the Telnyx open-source avatar provider."""

    background_color: Optional[str]
    """
    Solid background color to render behind the avatar, as an opaque sRGB value in
    `#RRGGBB` format such as `#1F1F1F`. Set either `background_color` or
    `background_id`, never both: use this field for a solid color, or
    `background_id` for a preset scene. Required when `background_id` is omitted or
    null. Omit this field or set it to null when `background_id` is set. Accepts
    uppercase or lowercase hexadecimal digits and returns the saved value in
    uppercase. Shorthand hex, alpha channels, color names, CSS functions,
    whitespace, and empty strings are not accepted.
    """

    background_id: Optional[Literal["office", "studio", "reception", "illustrated_workspace"]]
    """Preset background scene to render behind the avatar.

    Set either `background_id` or `background_color`, never both: use this field for
    a preset scene, or `background_color` for a solid color. Required when
    `background_color` is omitted or null. Omit this field or set it to null when
    `background_color` is set.
    """


from .avatar_id import AvatarID
