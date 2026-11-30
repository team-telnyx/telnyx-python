# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["ExecKillParams"]


class ExecKillParams(TypedDict, total=False):
    sandbox_id: Required[str]

    signal: Literal["SIGTERM", "SIGKILL", "SIGINT", "SIGHUP", "SIGQUIT", "SIGUSR1", "SIGUSR2"]
    """Default `SIGKILL`."""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]
