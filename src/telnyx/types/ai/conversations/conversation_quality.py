# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["ConversationQuality"]


class ConversationQuality(BaseModel):
    """Per-call quality record of an AI Assistant voice call.

    See [Call quality signals](https://developers.telnyx.com/docs/inference/ai-insights/call-quality) for definitions.
    """

    assistant_id: str
    """ID of the assistant that handled the call."""

    assistant_turn_count: int
    """Spoken assistant replies."""

    assistant_version_id: Optional[str] = None
    """Assistant version the call ran, when known."""

    conversation_id: str
    """ID of the conversation."""

    duration_ms: int
    """Call duration in milliseconds."""

    end_reason: Literal["user_hangup", "assistant_hangup", "transfer", "error", "timeout", "other"]
    """Why the call ended.

    `timeout` covers both the user idle timeout and the maximum call duration.
    """

    ended_at: datetime
    """When the call ended."""

    error_count: int
    """Errors reported during the call, including the one that ended it."""

    llm_failure: bool
    """The language model failed at least once."""

    loop_detected: bool
    """The assistant gave 3 or more near-identical replies in a row."""

    max_repeated_replies: int
    """Longest run of consecutive near-identical assistant replies."""

    response_latency_p50_ms: Optional[int] = None
    """
    Median time from the end of the caller's speech to the start of the assistant's
    reply; null without such a reply.
    """

    response_latency_p95_ms: Optional[int] = None
    """
    95th percentile (nearest rank) of the same response latency; null without such a
    reply.
    """

    silence_timeout_count: int
    """User-silence timeouts hit: idle re-prompts plus the idle hangup."""

    started_at: datetime
    """When the assistant started."""

    stt_failure: bool
    """Speech-to-text failed at least once."""

    task_success: Optional[bool] = None
    """
    From the conversation's latest completed insight whose result has a boolean
    `task_success` field; null until such an insight exists.
    """

    time_to_first_speech_ms: Optional[int] = None
    """
    Time from the start request to the first assistant audio sent to the call; null
    when not measured (the assistant never spoke, or a Realtime WebSocket session).
    """

    tts_failure: bool
    """Text-to-speech failed at least once."""

    user_turn_count: int
    """Caller utterances transcribed to non-empty text."""
