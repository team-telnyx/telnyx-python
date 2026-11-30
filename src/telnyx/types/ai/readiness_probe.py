# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from typing_extensions import TypeAlias

from ..._models import BaseModel

__all__ = ["ReadinessProbe", "TcpPortProbe", "ExecProbe"]


class TcpPortProbe(BaseModel):
    tcp_port: int
    """Ready once this port accepts connections inside the sandbox."""

    exec: None = None
    """Not set for a TCP port probe."""


class ExecProbe(BaseModel):
    exec: List[str]
    """Ready once this command (argv) exits with 0."""

    tcp_port: None = None
    """Not set for an exec probe."""


ReadinessProbe: TypeAlias = Union[TcpPortProbe, ExecProbe]
