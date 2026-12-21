# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel
from ..envelope import Envelope
from ..ai.assistants.tests.test_suites.meta import Meta

__all__ = ["NamespaceListResponse", "NamespaceListResponseData"]


class NamespaceListResponseData(BaseModel):
    created_at: Optional[datetime] = None
    """RFC 3339, UTC"""

    name: Optional[str] = None
    """the namespace name"""

    region: Optional[str] = None
    """empty, "us" or "eu" """

    storage: Optional[Literal["customer"]] = None
    """Where the namespace's repositories are stored.

    Always `customer`: repositories live in a bucket in the organization's own
    Telnyx Cloud Storage account.
    """


class NamespaceListResponse(Envelope):
    data: Optional[List[NamespaceListResponseData]] = None  # type: ignore

    meta: Optional[Meta] = None  # type: ignore
