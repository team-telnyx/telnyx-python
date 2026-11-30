# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["SandboxUpdateParams"]


class SandboxUpdateParams(TypedDict, total=False):
    tags: Required[Dict[str, str]]
    """Replaces the whole tag set; `{}` clears it.

    Your own key/value labels, e.g. `{"project": "llm-ft"}`. At most 20 tags; keys
    1–63 characters, values up to 255. Filter on them with
    `GET /ai/sandboxes?tag[<key>]=<value>`.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]
