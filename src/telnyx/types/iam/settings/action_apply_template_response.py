# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

from .iam_error import IamError
from ...._models import BaseModel

__all__ = ["ActionApplyTemplateResponse", "Data", "DataStep"]


class DataStep(BaseModel):
    status: Literal["succeeded", "failed", "skipped"]

    step: Literal["seed_guardrail", "deny_api_key_authentication", "deny_api_key_creation", "set_sat_lifetime"]

    id: Optional[str] = None

    errors: Optional[List[IamError]] = None


class Data(BaseModel):
    record_type: Literal["iam_template_application"]

    steps: List[DataStep]

    success: bool

    template: str


class ActionApplyTemplateResponse(BaseModel):
    data: Optional[Data] = None

    errors: Optional[List[IamError]] = None
