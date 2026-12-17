# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = ["RepoRetrieveGet3Response", "RepoRetrieveGet3ResponseData"]


class RepoRetrieveGet3ResponseData(BaseModel):
    hash: Optional[str] = None
    """the 40 hex hash of the entry's object"""

    mode: Optional[str] = None
    """the octal mode git shows, such as 100644 or 040000"""

    name: Optional[str] = None

    type: Optional[Literal["blob", "tree", "commit"]] = None
    """blob, tree, or commit for a submodule entry"""


class RepoRetrieveGet3Response(Envelope):
    data: Optional[List[RepoRetrieveGet3ResponseData]] = None  # type: ignore
