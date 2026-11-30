# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Iterable
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr
from ..stream_codec import StreamCodec
from ..sip_header_param import SipHeaderParam
from ..custom_sip_header_param import CustomSipHeaderParam
from ..sound_modifications_param import SoundModificationsParam
from ..stream_bidirectional_mode import StreamBidirectionalMode
from ..stream_bidirectional_codec import StreamBidirectionalCodec
from ..call_assistant_request_param import CallAssistantRequestParam
from ..stream_bidirectional_target_legs import StreamBidirectionalTargetLegs
from ..conversation_relay_embedded_config_param import ConversationRelayEmbeddedConfigParam

__all__ = ["ActionAnswerParams", "DeepfakeDetection", "WebhookRetriesPolicies"]


class ActionAnswerParams(TypedDict, total=False):
    assistant: CallAssistantRequestParam
    """AI Assistant configuration and per-call overrides.

    All fields except `id` are optional. Omitted assistant fields use the stored
    configuration. Supplied `voice_settings` and `transcription` objects replace
    their stored objects rather than merging individual settings; include every
    setting you want to retain. `dynamic_variables` are merged, with request values
    taking precedence.
    """

    billing_group_id: str
    """Use this field to set the Billing Group ID for the call.

    Must be a valid and existing Billing Group ID.
    """

    client_state: str
    """Use this field to add state to every subsequent webhook.

    It must be a valid Base-64 encoded string.
    """

    command_id: str
    """Use this field to avoid duplicate commands.

    Telnyx will ignore any command with the same `command_id` for the same
    `call_control_id`.
    """

    conversation_relay_config: ConversationRelayEmbeddedConfigParam
    """
    Starts a Conversation Relay session automatically when the answered/dialed call
    is answered. This embedded shape is supported on `answer` and `dial`. It uses
    public field names (`url`, `dtmf_detection`, `greeting`, `voice`, `language`,
    etc.) and maps them to the underlying Conversation Relay action. `client_state`,
    `tts_language`, and `transcription_language` inside this object are ignored; use
    the parent command's `client_state` and `command_id` fields instead.
    """

    custom_headers: Iterable[CustomSipHeaderParam]
    """Custom headers to be added to the SIP INVITE response."""

    deepfake_detection: DeepfakeDetection
    """Enables deepfake detection on the call.

    When enabled, audio from the remote party is streamed to a detection service
    that analyzes whether the voice is AI-generated. Results are delivered via the
    `call.deepfake_detection.result` webhook.
    """

    enable_reconnect: bool
    """
    Whether Telnyx reconnects to `stream_url` when the WebSocket connection drops
    unexpectedly. A reconnect uses the same `stream_url`, including its query
    string, and the same authentication token. Telnyx currently makes up to 4
    connection attempts per disconnect, over several seconds. If the connection
    can't be restored, Telnyx sends a `streaming.failed` webhook and the call
    continues. When `false`, a disconnect ends the stream; if streaming had already
    started, Telnyx sends `streaming.stopped` instead of `streaming.failed`. See
    [Reconnects](https://developers.telnyx.com/docs/voice/programmable-voice/media-streaming#reconnects).
    """

    preferred_codecs: Literal["G722,PCMU,PCMA,G729,OPUS,VP8,H264"]
    """
    The list of comma-separated codecs in a preferred order for the forked media to
    be received.
    """

    record: Literal["record-from-answer"]
    """Start recording automatically after an event. Disabled by default."""

    record_channels: Literal["single", "dual"]
    """
    Defines which channel should be recorded ('single' or 'dual') when `record` is
    specified.
    """

    record_custom_file_name: str
    """The custom recording file name to be used instead of the default `call_leg_id`.

    Telnyx will still add a Unix timestamp suffix.
    """

    record_format: Literal["wav", "mp3"]
    """
    Defines the format of the recording ('wav' or 'mp3') when `record` is specified.
    """

    record_max_length: int
    """
    Defines the maximum length for the recording in seconds when `record` is
    specified. The minimum value is 0. The maximum value is 43200. The default value
    is 0 (infinite).
    """

    record_redaction: List[Literal["pci", "pii", "phi"]]
    """Applies to the recording started with `record`.

    Silences spoken details of the given kinds in the recording: `pci` (card number,
    expiry date, security code), `pii` (personal details such as names, phone
    numbers, addresses and other identifying numbers) and `phi` (health details such
    as medications, doses and conditions). Redaction works on English speech only.
    Redacted recordings are charged at the Deepgram speech-to-text rate.
    """

    record_timeout_secs: int
    """
    The number of seconds that Telnyx will wait for the recording to be stopped if
    silence is detected when `record` is specified. The timer only starts when the
    speech is detected. Please note that call transcription is used to detect
    silence and the related charge will be applied. The minimum value is 0. The
    default value is 0 (infinite).
    """

    record_track: Literal["both", "inbound", "outbound"]
    """The audio track to be recorded.

    Can be either `both`, `inbound` or `outbound`. If only single track is specified
    (`inbound`, `outbound`), `channels` configuration is ignored and it will be
    recorded as mono (single channel).
    """

    record_trim: Literal["trim-silence"]
    """
    When set to `trim-silence`, silence will be removed from the beginning and end
    of the recording.
    """

    send_silence_when_idle: bool
    """Generate silence RTP packets when no transmission available."""

    sip_headers: Iterable[SipHeaderParam]
    """SIP headers to be added to the SIP INVITE response.

    Currently only User-to-User header is supported.
    """

    sound_modifications: SoundModificationsParam
    """Use this field to modify sound effects, for example adjust the pitch."""

    stream_bidirectional_codec: StreamBidirectionalCodec
    """Indicates codec for bidirectional streaming RTP payloads.

    Used only with stream_bidirectional_mode=rtp. Case sensitive.
    """

    stream_bidirectional_mode: StreamBidirectionalMode
    """Configures method of bidirectional streaming (mp3, rtp)."""

    stream_bidirectional_target_legs: StreamBidirectionalTargetLegs
    """Specifies which call legs should receive the bidirectional stream audio."""

    stream_codec: StreamCodec
    """Specifies the codec to be used for the streamed audio.

    When set to 'default' or when transcoding is not possible, the codec from the
    call will be used.
    """

    stream_track: Literal["inbound_track", "outbound_track", "both_tracks"]
    """Specifies which track should be streamed."""

    stream_url: str
    """The destination WebSocket address where the stream is going to be delivered."""

    transcription: bool
    """Enable standalone call transcription upon call answer.

    The default value is false. Configure this feature with `transcription_config`.
    To configure speech recognition for an AI assistant, use
    `assistant.transcription` instead.
    """

    transcription_config: "TranscriptionStartRequestParam"

    webhook_retries_policies: Dict[str, WebhookRetriesPolicies]
    """A map of event types to retry policies.

    Each retry policy contains an array of `retries_ms` specifying the delays
    between retry attempts in milliseconds. Maximum 5 retries, total delay cannot
    exceed 60 seconds.
    """

    webhook_url: str
    """
    Use this field to override the URL for which Telnyx will send subsequent
    webhooks to for this call.
    """

    webhook_url_method: Literal["POST", "GET"]
    """HTTP request type used for `webhook_url`."""

    webhook_urls: Dict[str, SequenceNotStr[str]]
    """A map of event types to arrays of webhook URLs.

    When an event of the specified type occurs, the webhook URLs associated with
    that event type will be called instead of `webhook_url`. Events not mapped here
    will use the default `webhook_url`.
    """

    webhook_urls_method: Literal["POST", "GET"]
    """HTTP request method to invoke `webhook_urls`."""


class DeepfakeDetection(TypedDict, total=False):
    """Enables deepfake detection on the call.

    When enabled, audio from the remote party is streamed to a detection service that analyzes whether the voice is AI-generated. Results are delivered via the `call.deepfake_detection.result` webhook.
    """

    enabled: Required[bool]
    """Whether deepfake detection is enabled."""

    rtp_timeout: int
    """Maximum time in seconds to wait for RTP audio before timing out.

    If no audio is received within this window, detection stops with an error.
    """

    timeout: int
    """Maximum time in seconds to wait for a detection result before timing out."""


class WebhookRetriesPolicies(TypedDict, total=False):
    retries_ms: Iterable[int]
    """Array of delays in milliseconds between retry attempts.

    Total sum cannot exceed 60000ms.
    """


from .transcription_start_request_param import TranscriptionStartRequestParam
