# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from .._models import BaseModel
from .ai.assistants.tests.test_suites.meta import Meta

__all__ = ["Envelope"]


class Envelope(BaseModel):
    data: object

    meta: Optional[Meta] = None
