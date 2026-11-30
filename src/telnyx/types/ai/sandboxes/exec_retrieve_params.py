# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["ExecRetrieveParams"]


class ExecRetrieveParams(TypedDict, total=False):
    sandbox_id: Required[str]

    wait: int
    """Seconds to wait for the exec to end.

    `0` (default) returns at once; the server waits at most 10 s and clamps larger
    values.
    """
