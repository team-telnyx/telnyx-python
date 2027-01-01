# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List

from ..._models import BaseModel
from .inference_missions_meta import InferenceMissionsMeta
from .missions.runs.event_data import EventData

__all__ = ["EventsListResponse"]


class EventsListResponse(BaseModel):
    data: List[EventData]

    meta: InferenceMissionsMeta
