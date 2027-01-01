# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from datetime import datetime
from typing_extensions import Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["ConversationAddMessageParams"]


class ConversationAddMessageParams(TypedDict, total=False):
    role: Required[str]

    content: str

    ended_at: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """When the message turn ended.

    On user messages, the time end-of-speech was detected; on assistant messages,
    the time the response finished. Optional on message create; null while the
    message has not ended.
    """

    metadata: Dict[str, Union[str, int, bool, SequenceNotStr[Union[str, int, bool]]]]

    name: str

    sent_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]

    tool_call_id: str

    tool_calls: Iterable[Dict[str, object]]

    tool_choice: Union[str, Dict[str, object]]

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]
