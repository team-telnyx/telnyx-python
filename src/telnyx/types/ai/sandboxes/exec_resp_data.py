# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .exec import Exec
from ...._models import BaseModel

__all__ = ["ExecRespData"]


class ExecRespData(BaseModel):
    data: Exec
    """A process started in a sandbox.

    It keeps running when clients disconnect. Execs live as long as their sandbox.
    """
