# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["SandboxRetrieveWaitParams"]


class SandboxRetrieveWaitParams(TypedDict, total=False):
    api_timeout: Annotated[int, PropertyInfo(alias="timeout")]
    """Seconds to wait.

    The server waits at most 10 s; larger values are clamped. `0` returns at once.
    """
