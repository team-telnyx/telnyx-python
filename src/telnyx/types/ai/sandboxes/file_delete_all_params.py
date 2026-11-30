# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["FileDeleteAllParams"]


class FileDeleteAllParams(TypedDict, total=False):
    path: Required[str]
    """Absolute path inside the sandbox, e.g.

    `/app/out.txt`, at most 4096 bytes in UTF-8.
    """

    recursive: bool
    """Also delete a non-empty directory's contents."""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]
