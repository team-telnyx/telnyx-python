# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .sandbox import Sandbox
from ..._models import BaseModel

__all__ = ["SandboxRespData"]


class SandboxRespData(BaseModel):
    data: Sandbox
    """A sandbox: one container image running in its own virtual machine.

    Terminated sandboxes stay readable for at least 30 days.
    """
