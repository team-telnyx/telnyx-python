# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel

__all__ = ["McpStoreFieldMapping"]


class McpStoreFieldMapping(BaseModel):
    name: str
    """Dynamic variable to store the value in.

    Letters, digits, `.`, `_` and `-` only; must not start with `telnyx_`.
    """

    tool_name: str
    """Name of the MCP tool whose result the field is read from."""

    value_path: str
    """Dot-separated path into the tool's JSON result.

    A numeric segment indexes an array, e.g. `orders.0.id`.
    """
