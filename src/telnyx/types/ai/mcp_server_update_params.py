# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["McpServerUpdateParams"]


class McpServerUpdateParams(TypedDict, total=False):
    id: str

    allowed_tools: Optional[SequenceNotStr[str]]

    api_key_ref: Optional[str]

    created_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]

    name: str

    store_fields_as_variables: Optional[Iterable["McpStoreFieldMappingParam"]]
    """
    Store fields of this server's tool results as dynamic variables, like a webhook
    tool's `store_fields_as_variables`. Each entry names the MCP tool, the dynamic
    variable, and a dot-separated path into the tool's JSON result (read from its
    text content). A missing path or a non-JSON result leaves the variable unset;
    the tool result the assistant receives is unchanged. Variable names starting
    with `telnyx_` are reserved. Applies to voice conversations.
    """

    type: str

    url: str


from .mcp_store_field_mapping_param import McpStoreFieldMappingParam
