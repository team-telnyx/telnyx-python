# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = ["RepoDeleteResponse", "RepoDeleteResponseData"]


class RepoDeleteResponseData(BaseModel):
    id: str
    """the id of the deleted repository"""

    name: str
    """the name of the deleted repository"""


class RepoDeleteResponse(Envelope):
    data: Optional[RepoDeleteResponseData] = None  # type: ignore
