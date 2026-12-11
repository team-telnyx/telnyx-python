# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "CallConversationMessagesAddedWebhookEvent",
    "Data",
    "DataPayload",
    "DataPayloadMessage",
    "DataPayloadMessageToolCall",
    "DataPayloadMessageToolCallFunction",
]


class DataPayloadMessageToolCallFunction(BaseModel):
    arguments: Optional[str] = None
    """The arguments passed to the tool, as a JSON-encoded string."""

    name: Optional[str] = None
    """The name of the tool that was called."""


class DataPayloadMessageToolCall(BaseModel):
    id: Optional[str] = None
    """
    Identifier of the tool call, referenced by the matching tool result's
    `tool_call_id`.
    """

    function: Optional[DataPayloadMessageToolCallFunction] = None

    type: Optional[Literal["function"]] = None
    """The type of tool call."""


class DataPayloadMessage(BaseModel):
    content: Optional[str] = None
    """The text of the message. Absent on an assistant message that only calls tools."""

    metadata: Optional[Dict[str, object]] = None
    """Per-message details such as the speech-to-text model or latency measurements.

    Informational: its keys are not a stable contract.
    """

    role: Optional[Literal["user", "assistant", "tool"]] = None
    """The author of the message."""

    tool_call_id: Optional[str] = None
    """The `id` of the tool call this message answers.

    Only present on `tool` messages.
    """

    tool_calls: Optional[List[DataPayloadMessageToolCall]] = None
    """Tools the assistant called.

    Only present on `assistant` messages that call tools.
    """


class DataPayload(BaseModel):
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

    conversation_id: Optional[str] = None
    """ID of the AI assistant conversation.

    The same ID is sent in `call.conversation.created` and
    `call.conversation.ended`.
    """

    from_: Optional[str] = FieldInfo(alias="from", default=None)
    """Number or SIP URI placing the call."""

    messages: Optional[List[DataPayloadMessage]] = None
    """
    The messages added to the conversation since the previous
    `call.conversation.messages_added` webhook, in order. The webhook is only sent
    when data retention is enabled for the assistant.
    """

    to: Optional[str] = None
    """Destination number or SIP URI of the call."""


class Data(BaseModel):
    """
    Sent once per conversation turn with the messages added since the previous one, when the AI assistant has `telephony_settings.send_conversation_message_events` enabled. A lighter alternative to `call.ai_gather.message_history_updated`, which carries the full history each time.
    """

    id: Optional[str] = None
    """Identifies the type of resource."""

    event_type: Optional[Literal["call.conversation.messages_added"]] = None
    """The type of event being delivered."""

    occurred_at: Optional[datetime] = None
    """ISO 8601 datetime of when the event occurred."""

    payload: Optional[DataPayload] = None

    record_type: Optional[Literal["event"]] = None
    """Identifies the type of the resource."""


class CallConversationMessagesAddedWebhookEvent(BaseModel):
    data: Optional[Data] = None
    """
    Sent once per conversation turn with the messages added since the previous one,
    when the AI assistant has `telephony_settings.send_conversation_message_events`
    enabled. A lighter alternative to `call.ai_gather.message_history_updated`,
    which carries the full history each time.
    """
