# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List

from .._models import BaseModel
from .community_stt_engine import CommunitySttEngine
from .community_stt_engine_list_meta import CommunitySttEngineListMeta

__all__ = ["SttIntegrationListResponse"]


class SttIntegrationListResponse(BaseModel):
    data: List[CommunitySttEngine]

    meta: CommunitySttEngineListMeta
