# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["McpServerCreateParams"]


class McpServerCreateParams(TypedDict, total=False):
    name: Required[str]

    type: Required[str]

    url: Required[str]

    allowed_tools: Optional[SequenceNotStr[str]]

    api_key_ref: Optional[str]

    store_fields_as_variables: Optional[Iterable["McpStoreFieldMappingParam"]]
    """
    Store fields of this server's tool results as dynamic variables, like a webhook
    tool's `store_fields_as_variables`. Each entry names the MCP tool, the dynamic
    variable, and a dot-separated path into the tool's JSON result (read from its
    text content). A missing path or a non-JSON result leaves the variable unset;
    the tool result the assistant receives is unchanged. Variable names starting
    with `telnyx_` are reserved. Applies to voice conversations.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]


from .mcp_store_field_mapping_param import McpStoreFieldMappingParam
