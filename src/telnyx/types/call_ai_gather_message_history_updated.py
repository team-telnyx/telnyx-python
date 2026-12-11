# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "CallAIGatherMessageHistoryUpdated",
    "Payload",
    "PayloadMessageHistory",
    "PayloadMessageHistoryToolCall",
    "PayloadMessageHistoryToolCallFunction",
]


class PayloadMessageHistoryToolCallFunction(BaseModel):
    arguments: Optional[str] = None
    """The arguments passed to the tool, as a JSON-encoded string."""

    name: Optional[str] = None
    """The name of the tool that was called."""


class PayloadMessageHistoryToolCall(BaseModel):
    id: Optional[str] = None
    """
    Identifier of the tool call, referenced by the matching tool result's
    `tool_call_id`.
    """

    function: Optional[PayloadMessageHistoryToolCallFunction] = None

    type: Optional[Literal["function"]] = None
    """The type of tool call."""


class PayloadMessageHistory(BaseModel):
    content: Optional[str] = None
    """The content of the message.

    Absent on an assistant message that only calls tools.
    """

    metadata: Optional[Dict[str, object]] = None
    """Per-message details such as the speech-to-text model or latency measurements.

    Informational: its keys are not a stable contract.
    """

    role: Optional[Literal["assistant", "user", "tool"]] = None
    """The role of the message sender.

    `tool` entries are the results of tools the assistant called.
    """

    tool_call_id: Optional[str] = None
    """The `id` of the tool call this message answers.

    Only present on `tool` messages.
    """

    tool_calls: Optional[List[PayloadMessageHistoryToolCall]] = None
    """Tools the assistant called.

    Only present on `assistant` messages that call tools.
    """


class Payload(BaseModel):
    call_control_id: Optional[str] = None
    """Call ID used to issue commands via Call Control API."""

    call_leg_id: Optional[str] = None
    """ID that is unique to the call and can be used to correlate webhook events."""

    call_session_id: Optional[str] = None
    """
    ID that is unique to the call session and can be used to correlate webhook
    events. Call session is a group of related call legs that logically belong to
    the same phone call, e.g. an inbound and outbound leg of a transferred call.
    """

    client_state: Optional[str] = None
    """State received from a command."""

    connection_id: Optional[str] = None
    """Telnyx connection ID used in the call."""

    from_: Optional[str] = FieldInfo(alias="from", default=None)
    """Number or SIP URI placing the call."""

    message_history: Optional[List[PayloadMessageHistory]] = None
    """The history of the messages exchanged during the conversation so far."""

    to: Optional[str] = None
    """Destination number or SIP URI of the call."""


class CallAIGatherMessageHistoryUpdated(BaseModel):
    id: Optional[str] = None
    """Identifies the type of resource."""

    event_type: Optional[Literal["call.ai_gather.message_history_updated"]] = None
    """The type of event being delivered."""

    occurred_at: Optional[datetime] = None
    """ISO 8601 datetime of when the event occurred."""

    payload: Optional[Payload] = None

    record_type: Optional[Literal["event"]] = None
    """Identifies the type of the resource."""
