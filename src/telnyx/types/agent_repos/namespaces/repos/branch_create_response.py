# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ....._models import BaseModel
from ....envelope import Envelope

__all__ = ["BranchCreateResponse", "BranchCreateResponseData"]


class BranchCreateResponseData(BaseModel):
    hash: str
    """40-character lowercase hex hash the branch points at"""

    name: str
    """full ref name of the new branch, refs/heads/<name>"""


class BranchCreateResponse(Envelope):
    data: Optional[BranchCreateResponseData] = None  # type: ignore
