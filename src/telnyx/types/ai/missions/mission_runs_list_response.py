# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List

from ...._models import BaseModel
from .mission_run_data import MissionRunData
from ..inference_missions_meta import InferenceMissionsMeta

__all__ = ["MissionRunsListResponse"]


class MissionRunsListResponse(BaseModel):
    data: List[MissionRunData]

    meta: InferenceMissionsMeta
