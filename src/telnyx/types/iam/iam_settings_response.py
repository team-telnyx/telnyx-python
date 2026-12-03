# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel
from .iam_settings import IamSettings

__all__ = ["IamSettingsResponse"]


class IamSettingsResponse(BaseModel):
    data: IamSettings
