# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = ["RepoCompactResponse", "RepoCompactResponseData"]


class RepoCompactResponseData(BaseModel):
    bytes_after: int
    """sum of the pack file sizes after the compaction, in bytes"""

    bytes_before: int
    """sum of the pack file sizes before the compaction, in bytes"""

    packs_after: int
    """number of pack files after the compaction"""

    packs_before: int
    """number of pack files before the compaction"""


class RepoCompactResponse(Envelope):
    data: Optional[RepoCompactResponseData] = None  # type: ignore
