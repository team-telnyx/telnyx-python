# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = [
    "TelephonySettings",
    "NoiseSuppressionConfig",
    "RecordingSettings",
    "VoicemailDetection",
    "VoicemailDetectionOnVoicemailDetected",
    "VoicemailDetectionOnVoicemailDetectedVoicemailMessage",
]


class NoiseSuppressionConfig(BaseModel):
    """Configuration for noise suppression.

    Applicable fields depend on the engine: 'attenuation_limit' and 'mode' only when noise_suppression is 'deepfilternet'; 'family', 'size' and 'enhancement_level' only when noise_suppression is 'aicoustics'.
    """

    attenuation_limit: Optional[int] = None
    """Attenuation limit for noise suppression.

    Range: 0-100. Only applicable when noise_suppression is 'deepfilternet'.
    """

    enhancement_level: Optional[float] = None
    """AiCoustics enhancement intensity.

    Range: 0-1. Only applicable when noise_suppression is 'aicoustics'.
    """

    family: Optional[Literal["quail"]] = None
    """AiCoustics model family optimized for Voice AI and STT.

    Only applicable when noise_suppression is 'aicoustics'.
    """

    mode: Optional[Literal["advanced"]] = None
    """Mode for noise suppression configuration.

    Only applicable when noise_suppression is 'deepfilternet'.
    """

    size: Optional[Literal["vf", "vf_2_0_l"]] = None
    """AiCoustics model size.

    'vf' tracks the latest model release; 'vf_2_0_l' is pinned to version 2.0 for
    consistent, predictable behavior. Only applicable when noise_suppression is
    'aicoustics'.
    """


class RecordingSettings(BaseModel):
    """Configuration for call recording format and channel settings."""

    channels: Optional[Literal["single", "dual"]] = None
    """The number of channels for the recording. 'single' for mono, 'dual' for stereo."""

    enabled: Optional[bool] = None
    """Whether call recording is enabled.

    When set to false, calls will not be recorded regardless of other recording
    configuration.
    """

    format: Optional[Literal["wav", "mp3"]] = None
    """The format of the recording file."""

    redaction: Optional[List[Literal["pci", "pii", "phi"]]] = None
    """
    Silences spoken details of the given kinds in the call recording: `pci` (card
    number, expiry date, security code), `pii` (personal details such as names,
    phone numbers, addresses and other identifying numbers) and `phi` (health
    details such as medications, doses and conditions). An empty list (the default)
    records without redaction. Redaction works on English speech only.
    """

    stop_on_conversation_end: Optional[bool] = None
    """
    When enabled, the call recording will stop when the conversation ends (for
    example, when the assistant hangs up or the call is transferred). When disabled,
    recording continues until the call itself ends.
    """


class VoicemailDetectionOnVoicemailDetectedVoicemailMessage(BaseModel):
    """Configuration for the voicemail message to leave.

    Only applicable when action is 'leave_message_and_stop_assistant'.
    """

    message: Optional[str] = None
    """The specific message to leave as voicemail.

    Only applicable when type is 'message'.
    """

    prompt: Optional[str] = None
    """The prompt to use for generating the voicemail message.

    Only applicable when type is 'prompt'.
    """

    type: Optional[Literal["prompt", "message"]] = None
    """The type of voicemail message.

    Use 'prompt' to have the assistant generate a message based on a prompt, or
    'message' to leave a specific message.
    """


class VoicemailDetectionOnVoicemailDetected(BaseModel):
    """Action to take when voicemail is detected."""

    action: Optional[Literal["stop_assistant", "leave_message_and_stop_assistant", "continue_assistant"]] = None
    """The action to take when voicemail is detected."""

    voicemail_message: Optional[VoicemailDetectionOnVoicemailDetectedVoicemailMessage] = None
    """Configuration for the voicemail message to leave.

    Only applicable when action is 'leave_message_and_stop_assistant'.
    """


class VoicemailDetection(BaseModel):
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on outgoing calls. These settings only apply if AMD is enabled on the Dial command. See [TeXML Dial documentation](https://developers.telnyx.com/api-reference/texml-rest-commands/initiate-an-outbound-call) for enabling AMD. Recommended settings: MachineDetection=Enable, AsyncAmd=true, DetectionMode=Premium.
    """

    on_voicemail_detected: Optional[VoicemailDetectionOnVoicemailDetected] = None
    """Action to take when voicemail is detected."""


class TelephonySettings(BaseModel):
    conversation_ended_full_history: Optional[bool] = None
    """
    When enabled, the `messages` array of the `call.conversation.ended` webhook
    contains the full conversation history in order: user and assistant turns,
    assistant tool calls (`tool_calls`), tool results (`role: tool` with
    `tool_call_id`), and informational `system` and `developer` entries. The
    assistant's instructions are never included. When disabled, `messages` contains
    only user and assistant text turns.
    """

    default_texml_app_id: Optional[str] = None
    """Default Texml App used for voice calls with your assistant.

    This will be created automatically on assistant creation.
    """

    disable_dtmf: Optional[bool] = None
    """Disable inbound DTMF for the entire call.

    Must be set to true if a 'pay' tool is configured anywhere on the assistant — on
    the main tool array or on any workflow node — enforced at write time.
    """

    fallback_destination: Optional[str] = None
    """
    Destination number or SIP URI to transfer the caller to when the AI conversation
    ends abnormally, for example because of an assistant-side error, so the caller
    is not left in dead air. This only fires for abnormal ends: it does not fire
    when the conversation ends on purpose (the caller hung up, the assistant
    completed normally, the caller hung up after a relay handoff, or voicemail was
    detected), and it does not fire when the assistant already transferred or
    bridged the call.
    """

    greeting_delay_ms: Optional[int] = None
    """
    Milliseconds to wait after an inbound call is answered before the assistant
    starts and speaks its greeting. Increase it if the beginning of the greeting is
    cut off on some connections (for example, WebRTC calls). When unset (`null`),
    the platform default of 250 ms is used. Set to `0` to start without a delay.
    Maximum 2000.
    """

    noise_suppression: Optional[Literal["aicoustics", "krisp", "deepfilternet", "disabled"]] = None
    """The noise suppression engine to use.

    'aicoustics' is STT-optimized and recommended for AI assistants (configure
    through noise_suppression_config). Use 'disabled' to turn off noise suppression.
    """

    noise_suppression_config: Optional[NoiseSuppressionConfig] = None
    """Configuration for noise suppression.

    Applicable fields depend on the engine: 'attenuation_limit' and 'mode' only when
    noise_suppression is 'deepfilternet'; 'family', 'size' and 'enhancement_level'
    only when noise_suppression is 'aicoustics'.
    """

    recording_settings: Optional[RecordingSettings] = None
    """Configuration for call recording format and channel settings."""

    send_conversation_message_events: Optional[bool] = None
    """
    Whether the assistant sends a
    [`call.conversation.messages_added`](/api-reference/callbacks/call-conversation-messages-added)
    webhook carrying only the messages added since the previous one, once per
    conversation turn. A lighter alternative to `send_message_history_updates`,
    which sends the full history each time. On TeXML the event is delivered as a
    callback with `CallStatus=conversation_messages_added` to the
    `conversationMessagesCallback` URL of `<AIAssistant>`, otherwise to the call's
    `StatusCallback` and every `StatusCallbacks` URL. Only sent when the assistant's
    data retention is enabled: the messages are reported as they are stored.
    """

    send_message_history_updates: Optional[bool] = None
    """
    Whether the assistant sends a `call.ai_gather.message_history_updated` webhook
    with the full message history every time the conversation history changes. Leave
    unset to inherit the `send_message_history_updates` value from the
    `ai_assistant_start` or `gather_using_ai` command that started the conversation.
    Setting it here is authoritative: `true` turns the webhooks on even when the
    start command did not request them, and `false` turns them off even when it did.
    Messages exchanged during a private warm transfer acceptance phase are never
    included. On TeXML the update is delivered as a callback with
    `CallStatus=message_history_updated` and the history in `MessageHistory`, to the
    `conversationMessagesCallback` URL of `<AIAssistant>`, otherwise to the call's
    `StatusCallback` and every `StatusCallbacks` URL.
    """

    supports_unauthenticated_web_calls: Optional[bool] = None
    """
    When enabled, allows users to interact with your AI assistant directly from your
    website without requiring authentication. This is required for FE widgets that
    work with assistants that have telephony enabled.
    """

    time_limit_secs: Optional[int] = None
    """Maximum duration in seconds for the AI assistant to participate on the call.

    When this limit is reached the assistant will be stopped. Stopping the assistant
    does not itself hang up the call, and what happens next depends on how the
    assistant is running. On Call Control (ai_assistant_start) the call leg stays
    connected and continues to be billed until it is hung up (for example with the
    Hangup call command) or until the call ends for another reason. On TeXML, the
    assistant's `<Connect><AIAssistant>` instruction ends; in the default TeXML
    setup for assistants no instructions follow it, so the call is hung up. Your
    application receives a call.conversation.ended webhook when the assistant stops.
    This limit does not apply to portions of a call without an active assistant (for
    instance, a call transferred to a human representative).
    """

    user_idle_reply_secs: Optional[int] = None
    """
    Duration in seconds of end user silence before the assistant checks in on the
    user. When this limit is reached the assistant will prompt the user to respond.
    This is distinct from user_idle_timeout_secs which stops the assistant entirely.
    """

    user_idle_timeout_secs: Optional[int] = None
    """Maximum duration in seconds of end user silence on the call.

    When this limit is reached the assistant will be stopped. Stopping the assistant
    does not itself hang up the call, and what happens next depends on how the
    assistant is running. On Call Control (ai_assistant_start) the call leg stays
    connected and continues to be billed until it is hung up (for example with the
    Hangup call command) or until the call ends for another reason. On TeXML, the
    assistant's `<Connect><AIAssistant>` instruction ends; in the default TeXML
    setup for assistants no instructions follow it, so the call is hung up. Your
    application receives a call.conversation.ended webhook when the assistant stops.
    This limit does not apply to portions of a call without an active assistant (for
    instance, a call transferred to a human representative).
    """

    voicemail_detection: Optional[VoicemailDetection] = None
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on
    outgoing calls. These settings only apply if AMD is enabled on the Dial command.
    See
    [TeXML Dial documentation](https://developers.telnyx.com/api-reference/texml-rest-commands/initiate-an-outbound-call)
    for enabling AMD. Recommended settings: MachineDetection=Enable, AsyncAmd=true,
    DetectionMode=Premium.
    """
