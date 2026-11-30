# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Required, TypeAlias, TypedDict

from ..._types import SequenceNotStr

__all__ = ["ReadinessProbeParam", "TcpPortProbe", "ExecProbe"]


class TcpPortProbe(TypedDict, total=False):
    tcp_port: Required[int]
    """Ready once this port accepts connections inside the sandbox."""

    exec: None
    """Not set for a TCP port probe."""


class ExecProbe(TypedDict, total=False):
    exec: Required[SequenceNotStr[str]]
    """Ready once this command (argv) exits with 0."""

    tcp_port: None
    """Not set for an exec probe."""


ReadinessProbeParam: TypeAlias = Union[TcpPortProbe, ExecProbe]
