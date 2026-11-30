# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["CallStreamingFailed", "Payload", "PayloadStreamParams"]


class PayloadStreamParams(BaseModel):
    """Streaming parameters as they were originally given to the Call Control API."""

    stream_url: Optional[str] = None
    """The destination WebSocket address where the stream is going to be delivered."""

    track: Optional[Literal["inbound_track", "outbound_track", "both_tracks"]] = None
    """Specifies which track should be streamed."""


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
    """Call Control App ID (formerly Telnyx connection ID) used in the call."""

    failure_reason: Optional[str] = None
    """Why the stream failed.

    Known values: `connection_failed` (Telnyx couldn't open the first connection to
    `stream_url`), `disconnected` (the connection dropped and couldn't be restored),
    `disconnected_no_reconnect` (the connection closed before streaming started and
    wasn't reconnected), and `rtp_streaming_create_failed:` followed by details
    (bidirectional RTP streaming couldn't be set up). Streams that process the call
    audio, such as Dialogflow or translation streams, can also report
    `unsupported_codec`, `unsupported_sampling`, `stt_error`, `tts_error`, and
    `max_translation_failures`. New values may be added. See
    [Stream failures](https://developers.telnyx.com/docs/voice/programmable-voice/media-streaming#stream-failures).
    """

    stream_id: Optional[str] = None
    """Identifies the streaming."""

    stream_params: Optional[PayloadStreamParams] = None
    """Streaming parameters as they were originally given to the Call Control API."""

    stream_type: Optional[Literal["websocket", "dialogflow"]] = None
    """The type of stream connection the stream is performing."""


class CallStreamingFailed(BaseModel):
    id: Optional[str] = None
    """Identifies the type of resource."""

    event_type: Optional[Literal["streaming.failed"]] = None
    """The type of event being delivered."""

    occurred_at: Optional[datetime] = None
    """ISO 8601 datetime of when the event occurred."""

    payload: Optional[Payload] = None

    record_type: Optional[Literal["event"]] = None
    """Identifies the resource."""
