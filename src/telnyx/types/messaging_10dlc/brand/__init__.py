# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .external_vetting_list_params import ExternalVettingListParams as ExternalVettingListParams
from .external_vetting_order_params import ExternalVettingOrderParams as ExternalVettingOrderParams
from .external_vetting_list_response import ExternalVettingListResponse as ExternalVettingListResponse
from .external_vetting_imports_params import ExternalVettingImportsParams as ExternalVettingImportsParams

if TYPE_CHECKING:
    from .external_vetting import ExternalVetting as ExternalVetting
    from .external_vetting_10dlc import ExternalVetting10dlc as ExternalVetting10dlc


def __getattr__(name: str) -> Any:
    if name == "ExternalVetting":
        from .external_vetting import ExternalVetting

        return ExternalVetting
    if name == "ExternalVetting10dlc":
        from .external_vetting_10dlc import ExternalVetting10dlc

        return ExternalVetting10dlc
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
