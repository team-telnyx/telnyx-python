# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

__all__ = ["PronunciationDictCreateParams"]


class PronunciationDictCreateParams(TypedDict, total=False):
    items: Required[Iterable["PronunciationDictItemParam"]]
    """List of pronunciation items (alias or phoneme type).

    1-2,000 items. Each `text` must be unique, ignoring case.
    """

    name: Required[str]
    """Human-readable name. Must be unique within the organization."""


from .pronunciation_dict_item_param import PronunciationDictItemParam
