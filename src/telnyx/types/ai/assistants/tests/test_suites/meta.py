# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ......_models import BaseModel

__all__ = ["Meta"]


class Meta(BaseModel):
    next_cursor: Optional[str] = None

    page_size: Optional[int] = None
