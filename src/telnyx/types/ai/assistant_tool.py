# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Dict, List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from pydantic import Field as FieldInfo

from ..._utils import PropertyInfo
from ..._models import BaseModel
from .retrieval_tool import RetrievalTool
from .pay_tool_params import PayToolParams
from .hangup_tool_params import HangupToolParams
from .vision_tool_params import VisionToolParams
from .openai.function_definition import FunctionDefinition
from .update_dynamic_variables_tool_params import UpdateDynamicVariablesToolParams
from .inference_embedding_webhook_tool_params import InferenceEmbeddingWebhookToolParams

__all__ = [
    "AssistantTool",
    "Function",
    "ClientSideTool",
    "ClientSideToolClientSideTool",
    "ClientSideToolClientSideToolParameters",
    "Handoff",
    "HandoffHandoff",
    "HandoffHandoffAIAssistant",
    "Hangup",
    "Transfer",
    "TransferTransfer",
    "TransferTransferTargetsTargetsList",
    "TransferTransferBridgeBeep",
    "TransferTransferCustomHeader",
    "TransferTransferVoicemailDetection",
    "TransferTransferVoicemailDetectionDetectionConfig",
    "TransferTransferVoicemailDetectionOnVoicemailDetected",
    "TransferTransferVoicemailDetectionOnVoicemailDetectedVoicemailMessage",
    "TransferTransferWarmTransferAcceptance",
    "Invite",
    "InviteInvite",
    "InviteInviteCustomHeader",
    "InviteInviteTargetsTargetsList",
    "InviteInviteVoicemailDetection",
    "InviteInviteVoicemailDetectionOnVoicemailDetected",
    "Refer",
    "ReferRefer",
    "ReferReferTarget",
    "ReferReferCustomHeader",
    "ReferReferSipHeader",
    "SendDtmf",
    "SendMessage",
    "SendMessageSendMessage",
    "SkipTurn",
    "SkipTurnSkipTurn",
    "Vision",
    "Pay",
    "UpdateDynamicVariables",
]


class Function(BaseModel):
    function: FunctionDefinition

    type: Literal["function"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class ClientSideToolClientSideToolParameters(BaseModel):
    """The parameters the tool accepts, described as a JSON Schema object.

    See the [JSON Schema reference](https://json-schema.org/understanding-json-schema) for documentation about the format
    """

    properties: Optional[Dict[str, object]] = None
    """The properties of the parameters."""

    required: Optional[List[str]] = None
    """The required properties of the parameters."""

    type: Optional[Literal["object"]] = None


class ClientSideToolClientSideTool(BaseModel):
    description: str
    """The description of the tool."""

    name: str
    """The name of the tool."""

    parameters: ClientSideToolClientSideToolParameters
    """The parameters the tool accepts, described as a JSON Schema object.

    See the
    [JSON Schema reference](https://json-schema.org/understanding-json-schema) for
    documentation about the format
    """


class ClientSideTool(BaseModel):
    client_side_tool: ClientSideToolClientSideTool

    type: Literal["client_side_tool"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class HandoffHandoffAIAssistant(BaseModel):
    id: str
    """The ID of the assistant to hand off to."""

    name: str
    """Helpful name for giving context on when to handoff to the assistant."""


class HandoffHandoff(BaseModel):
    ai_assistants: List[HandoffHandoffAIAssistant]
    """List of possible assistants that can receive a handoff."""

    voice_mode: Optional[Literal["unified", "distinct"]] = None
    """
    With the unified voice mode all assistants share the same voice, making the
    handoff transparent to the user. With the distinct voice mode all assistants
    retain their voice configuration, providing the experience of a conference call
    with a team of assistants.
    """


class Handoff(BaseModel):
    """
    The handoff tool allows the assistant to hand off control of the conversation to another AI assistant. By default, this will happen transparently to the end user.
    """

    handoff: HandoffHandoff

    type: Literal["handoff"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class Hangup(BaseModel):
    hangup: HangupToolParams

    type: Literal["hangup"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class TransferTransferTargetsTargetsList(BaseModel):
    to: str
    """The destination number or SIP URI of the call."""

    extension: Optional[str] = None
    """DTMF digits to send automatically after the transfer destination answers.

    Useful for reaching an extension behind an IVR (e.g. `"200"` to dial extension
    200 once the called party picks up). Allowed characters: `0-9`, `A-D`, `w` (0.5s
    pause), `W` (1s pause), `*`, `#`. Maximum 64 characters. When omitted, no
    automatic DTMF is sent.
    """

    media_encryption: Optional[Literal["disabled", "SRTP", "DTLS"]] = None
    """Media encryption for the transfer leg: `SRTP` (SDES-SRTP) or `DTLS` (DTLS-SRTP).

    Applies when `to` is a SIP URI; ignored for phone numbers.
    """

    message: Optional[str] = None
    """The warm transfer message to deliver to this specific target.

    When set, it takes precedence over the message the assistant composes from
    `warm_transfer_instructions`.
    """

    name: Optional[str] = None
    """The name of the target."""

    sip_auth_password: Optional[str] = None
    """SIP Authentication password used for SIP challenges.

    Applies when `to` is a SIP URI.
    """

    sip_auth_username: Optional[str] = None
    """SIP Authentication username used for SIP challenges.

    Applies when `to` is a SIP URI.
    """

    sip_transport_protocol: Optional[Literal["UDP", "TCP", "TLS"]] = None
    """SIP signaling transport for the transfer leg.

    Use `TLS` for endpoints that only accept TLS (typically on port 5061), such as
    Cisco Webex. Applies when `to` is a SIP URI; ignored for phone numbers.
    """


class TransferTransferBridgeBeep(BaseModel):
    """
    Plays a short beep once the transfer completes and the calls are bridged, so the transfer destination knows the caller is now on the line. The warm transfer message plays before the bridge; this marks the moment the caller actually joins. Works with and without `warm_transfer_acceptance`.
    """

    enabled: Optional[bool] = None
    """Whether to play the beep when the calls are bridged."""

    target_legs: Optional[Literal["self", "both"]] = None
    """Who hears the beep.

    `self` plays it to the transfer destination only; `both` plays it to the
    destination and the original caller.
    """


class TransferTransferCustomHeader(BaseModel):
    name: Optional[str] = None

    value: Optional[str] = None
    """The value of the header.

    Note that we support mustache templating for the value. For example you can use
    `{{#integration_secret}}test-secret{{/integration_secret}}` to pass the value of
    the integration secret.
    """


class TransferTransferVoicemailDetectionDetectionConfig(BaseModel):
    """Advanced AMD detection configuration parameters.

    All values are optional - Telnyx will use defaults if not specified.
    """

    after_greeting_silence_millis: Optional[int] = None
    """Duration of silence after greeting detection before finalizing the result."""

    between_words_silence_millis: Optional[int] = None
    """Maximum silence duration between words during greeting."""

    greeting_duration_millis: Optional[int] = None
    """Expected duration of greeting speech."""

    greeting_silence_duration_millis: Optional[int] = None
    """
    Duration of silence after the greeting to wait before considering the greeting
    complete.
    """

    greeting_total_analysis_time_millis: Optional[int] = None
    """Maximum time to spend analyzing the greeting."""

    initial_silence_millis: Optional[int] = None
    """Maximum silence duration at the start of the call before speech."""

    maximum_number_of_words: Optional[int] = None
    """Maximum number of words expected in a human greeting."""

    maximum_word_length_millis: Optional[int] = None
    """Maximum duration of a single word."""

    min_word_length_millis: Optional[int] = None
    """Minimum duration for audio to be considered a word."""

    silence_threshold: Optional[int] = None
    """Audio level threshold for silence detection."""

    total_analysis_time_millis: Optional[int] = None
    """Total time allowed for AMD analysis."""


class TransferTransferVoicemailDetectionOnVoicemailDetectedVoicemailMessage(BaseModel):
    """Configuration for the voicemail message to leave.

    Only applicable when action is 'leave_message_and_stop_transfer'.
    """

    message: Optional[str] = None
    """The specific message to leave as voicemail (converted to speech).

    Only applicable when type is 'message'.
    """

    type: Optional[Literal["message", "warm_transfer_instructions"]] = None
    """The type of voicemail message.

    Use 'message' to leave a specific TTS message, or 'warm_transfer_instructions'
    to play the warm transfer audio.
    """


class TransferTransferVoicemailDetectionOnVoicemailDetected(BaseModel):
    """Action to take when voicemail is detected on the transferred call."""

    action: Optional[Literal["stop_transfer", "leave_message_and_stop_transfer"]] = None
    """The action to take when voicemail is detected.

    'stop_transfer' hangs up immediately. 'leave_message_and_stop_transfer' leaves a
    message then hangs up.
    """

    voicemail_message: Optional[TransferTransferVoicemailDetectionOnVoicemailDetectedVoicemailMessage] = None
    """Configuration for the voicemail message to leave.

    Only applicable when action is 'leave_message_and_stop_transfer'.
    """


class TransferTransferVoicemailDetection(BaseModel):
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on the transferred call. Allows the assistant to detect when a voicemail system answers the transferred call and take appropriate action.
    """

    detection_config: Optional[TransferTransferVoicemailDetectionDetectionConfig] = None
    """Advanced AMD detection configuration parameters.

    All values are optional - Telnyx will use defaults if not specified.
    """

    detection_mode: Optional[Literal["disabled", "premium"]] = None
    """The AMD detection mode to use.

    'premium' enables premium answering machine detection. 'disabled' turns off AMD
    detection.
    """

    on_voicemail_detected: Optional[TransferTransferVoicemailDetectionOnVoicemailDetected] = None
    """Action to take when voicemail is detected on the transferred call."""


class TransferTransferWarmTransferAcceptance(BaseModel):
    """
    Requires the transfer destination to accept the call before the caller is bridged. When enabled, the assistant speaks privately with the destination after they answer — delivering the warm transfer message and asking whether they take the call — while the caller keeps hearing ringback. The assistant then finalizes the transfer with the built-in `complete_transfer` tool: an accept bridges the calls, a decline hangs up the destination and returns the assistant to the caller with the reason the destination gave. Requires either `warm_transfer_instructions` or a `message` on every target, otherwise the assistant fails to save. Only available for calls started with `ai_assistant_start`; single-caller conversations only (a conference or additional invited participants fall back to a regular warm transfer).
    """

    enabled: Optional[bool] = None
    """Whether the destination must accept the transfer before the calls are bridged."""

    end_user_target_context_mode: Optional[Literal["private", "shared"]] = None
    """
    Controls whether the private exchange between the assistant and the transfer
    destination is kept out of the conversation. With `private` (default) the
    exchange never reaches the conversation history, AI conversations, webhooks or
    insights, and the transfer tool result is rewritten with the outcome only. With
    `shared` the exchange stays in the conversation like any other messages.
    """

    require_acceptance: Optional[bool] = None
    """Fail closed when the acceptance consult cannot run.

    Off by default: if the consult cannot be set up for any reason — including where
    acceptance is unavailable at all (`gather_using_ai`, Conversation Relay or web
    calls, a conference, or additional invited participants) — the transfer degrades
    to a plain warm transfer (the warm transfer message is played to the destination
    as audio and the calls are bridged anyway). Set to true to treat those paths as
    a decline instead: the destination is disconnected without being asked, the
    assistant returns to the caller, and no bridge happens without an acceptance.
    Only consult-setup failures are affected; the destination must still explicitly
    accept on every consult that does run.
    """

    timeout_secs: Optional[int] = None
    """
    How long, in seconds, the destination has to accept the transfer, counted from
    when the private consult starts (right after the destination answers, or after
    `warm_message_delay_ms`). The caller keeps hearing ringback the whole time. If
    no acceptance arrives in time, the destination is hung up and the assistant
    returns to the caller (the transfer fails as a timeout). Raise it for
    destinations that answer before a human is on the line, such as a call-center
    queue/ACD or an IVR playing hold audio; keep it as short as practical, since the
    caller waits on ringback until it expires.
    """


class TransferTransfer(BaseModel):
    from_: str = FieldInfo(alias="from")
    """Number or SIP URI placing the call."""

    targets: Union[List[TransferTransferTargetsTargetsList], str]
    """The different possible targets of the transfer.

    The assistant will be able to choose one of the targets to transfer the call to.
    This can also be a dynamic variable string like `{{ targets }}` where `targets`
    is returned by the dynamic variables webhook and resolves to an array of target
    objects at runtime.
    """

    bridge_beep: Optional[TransferTransferBridgeBeep] = None
    """
    Plays a short beep once the transfer completes and the calls are bridged, so the
    transfer destination knows the caller is now on the line. The warm transfer
    message plays before the bridge; this marks the moment the caller actually
    joins. Works with and without `warm_transfer_acceptance`.
    """

    custom_headers: Optional[List[TransferTransferCustomHeader]] = None
    """Custom headers to be added to the SIP INVITE for the transfer command."""

    description: Optional[str] = None
    """A description of the transfer tool.

    By default, Telnyx generates this automatically based on the configured targets.
    Typically only set when importing an assistant from another provider that
    allowed a custom description; in that case the provided value is preserved. Most
    users should leave this empty and let Telnyx manage it.
    """

    dial_timeout_secs: Optional[int] = None
    """
    How long, in seconds, the dialled destination may keep ringing before the
    transfer leg is hung up. Mirrors the Call Control dial command's `timeout_secs`
    (minimum 5, maximum 600); when omitted, the transfer default of 30 seconds
    applies. The warm-transfer acceptance `timeout_secs` is the separate post-answer
    consult timer.
    """

    diversion: Optional[str] = None
    """
    The number the inbound call was received on, forwarded so an unverified
    non-Telnyx `from` can be used as the caller id -- typically to transfer out as
    the original caller by pairing `from: "{{telnyx_end_user_target}}"` with
    `diversion: "{{telnyx_agent_target}}"`. The caller id is only accepted while
    that number is still on an active inbound call to this `diversion` number, and
    the `diversion` number must be one you own or have verified.
    """

    sip_region: Optional[Literal["US", "Europe", "Canada", "Australia", "Middle East"]] = None
    """
    SIP edge region the transfer leg egresses from (the Call Control dial command's
    `sip_region`). When omitted, the default `US` region is used; the platform
    validates the value.
    """

    voicemail_detection: Optional[TransferTransferVoicemailDetection] = None
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on the
    transferred call. Allows the assistant to detect when a voicemail system answers
    the transferred call and take appropriate action.
    """

    warm_message_delay_ms: Optional[int] = None
    """
    Optional delay in milliseconds before playing the warm message audio when the
    transferred call is answered. When set, the audio_url is not included in the
    dial command; instead, playback starts after the specified delay. When not set,
    existing behavior (audio_url in dial) is preserved.
    """

    warm_transfer_acceptance: Optional[TransferTransferWarmTransferAcceptance] = None
    """
    Requires the transfer destination to accept the call before the caller is
    bridged. When enabled, the assistant speaks privately with the destination after
    they answer — delivering the warm transfer message and asking whether they take
    the call — while the caller keeps hearing ringback. The assistant then finalizes
    the transfer with the built-in `complete_transfer` tool: an accept bridges the
    calls, a decline hangs up the destination and returns the assistant to the
    caller with the reason the destination gave. Requires either
    `warm_transfer_instructions` or a `message` on every target, otherwise the
    assistant fails to save. Only available for calls started with
    `ai_assistant_start`; single-caller conversations only (a conference or
    additional invited participants fall back to a regular warm transfer).
    """

    warm_transfer_instructions: Optional[str] = None
    """
    Natural language instructions for your agent for how to provide context for the
    transfer recipient.
    """


class Transfer(BaseModel):
    transfer: TransferTransfer

    type: Literal["transfer"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class InviteInviteCustomHeader(BaseModel):
    name: Optional[str] = None

    value: Optional[str] = None
    """The value of the header.

    Note that we support mustache templating for the value. For example you can use
    `{{#integration_secret}}test-secret{{/integration_secret}}` to pass the value of
    the integration secret.
    """


class InviteInviteTargetsTargetsList(BaseModel):
    to: str
    """The destination number or SIP URI of the call."""

    name: Optional[str] = None
    """The name of the target."""


class InviteInviteVoicemailDetectionOnVoicemailDetected(BaseModel):
    """Action to take when voicemail is detected on the invited call."""

    action: Optional[Literal["stop_invite"]] = None
    """The action to take when voicemail is detected."""


class InviteInviteVoicemailDetection(BaseModel):
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on the invited call.
    """

    detection_mode: Optional[Literal["disabled", "premium"]] = None
    """The AMD detection mode to use.

    'premium' enables premium answering machine detection. 'disabled' turns off AMD
    detection.
    """

    on_voicemail_detected: Optional[InviteInviteVoicemailDetectionOnVoicemailDetected] = None
    """Action to take when voicemail is detected on the invited call."""


class InviteInvite(BaseModel):
    from_: str = FieldInfo(alias="from")
    """Number or SIP URI placing the call."""

    custom_headers: Optional[List[InviteInviteCustomHeader]] = None
    """Custom headers to be added to the SIP INVITE for the invite command."""

    targets: Union[List[InviteInviteTargetsTargetsList], str, None] = None
    """The different possible targets of the invite.

    The assistant will be able to choose one of the targets to invite to the call.
    This can also be a dynamic variable string like `{{ targets }}` where `targets`
    is returned by the dynamic variables webhook and resolves to an array of target
    objects at runtime. If omitted or null, the invite tool can still be configured
    and targets may be supplied dynamically at runtime.
    """

    voicemail_detection: Optional[InviteInviteVoicemailDetection] = None
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on the
    invited call.
    """


class Invite(BaseModel):
    invite: InviteInvite

    type: Literal["invite"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class ReferReferTarget(BaseModel):
    name: str
    """The name of the target."""

    sip_address: str
    """The SIP URI to which the call will be referred."""

    sip_auth_password: Optional[str] = None
    """SIP Authentication password used for SIP challenges."""

    sip_auth_username: Optional[str] = None
    """SIP Authentication username used for SIP challenges."""


class ReferReferCustomHeader(BaseModel):
    name: Optional[str] = None

    value: Optional[str] = None
    """The value of the header.

    Note that we support mustache templating for the value. For example you can use
    `{{#integration_secret}}test-secret{{/integration_secret}}` to pass the value of
    the integration secret.
    """


class ReferReferSipHeader(BaseModel):
    name: Optional[Literal["User-to-User", "Diversion"]] = None

    value: Optional[str] = None
    """The value of the header.

    Note that we support mustache templating for the value. For example you can use
    `{{#integration_secret}}test-secret{{/integration_secret}}` to pass the value of
    the integration secret.
    """


class ReferRefer(BaseModel):
    targets: List[ReferReferTarget]
    """The different possible targets of the SIP refer.

    The assistant will be able to choose one of the targets to refer the call to.
    """

    custom_headers: Optional[List[ReferReferCustomHeader]] = None
    """Custom headers to be added to the SIP REFER."""

    sip_headers: Optional[List[ReferReferSipHeader]] = None
    """SIP headers to be added to the SIP REFER.

    Currently only User-to-User and Diversion headers are supported.
    """


class Refer(BaseModel):
    refer: ReferRefer

    type: Literal["refer"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class SendDtmf(BaseModel):
    send_dtmf: Dict[str, object]

    type: Literal["send_dtmf"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class SendMessageSendMessage(BaseModel):
    message_template: Optional[str] = None
    """
    Optional message template with dynamic variable support using mustache syntax
    (e.g., {{variable_name}}). When set, the assistant will use this template for
    the SMS body instead of generating one. Dynamic variables like
    {{telnyx_end_user_target}}, {{telnyx_agent_target}}, and custom webhook-provided
    variables will be resolved at runtime.
    """

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]


class SendMessage(BaseModel):
    """
    The send_message tool allows the assistant to send SMS or MMS messages to the end user. The 'to' and 'from' addresses are automatically determined from the conversation context, and the message text is generated by the assistant unless a message_template is provided for runtime variable substitution.
    """

    send_message: SendMessageSendMessage

    type: Literal["send_message"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class SkipTurnSkipTurn(BaseModel):
    description: Optional[str] = None
    """The description of the function that will be passed to the assistant."""


class SkipTurn(BaseModel):
    skip_turn: SkipTurnSkipTurn

    type: Literal["skip_turn"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class Vision(BaseModel):
    """
    Lets the assistant look at recent image frames the client sent into the conversation (for example webcam or screen-share frames). Frames are sent with `conversation.item.create` and `item.buffer: true`; they never trigger a response on their own. The assistant decides when to look and which frames it needs. Requires a model that supports image input.
    """

    type: Literal["vision"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """

    vision: Optional[VisionToolParams] = None


class Pay(BaseModel):
    """
    The pay tool allows the assistant to collect card payments from the caller via DTMF during the conversation. Recording is automatically paused while the pay tool is active and resumes when the payment flow completes. The connector_name must reference a pay connector configured in the Telnyx API.
    """

    pay: PayToolParams

    type: Literal["pay"]

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


class UpdateDynamicVariables(BaseModel):
    """
    The update_dynamic_variables tool lets the assistant write values into the conversation's dynamic-variables context during the call. Updated variables are available to later `{{variable}}` interpolation (prompts, speak nodes, message templates) and to flow edge conditions. Declare each variable the assistant is allowed to set under `updatable_variables`.
    """

    type: Literal["update_dynamic_variables"]

    update_dynamic_variables: UpdateDynamicVariablesToolParams
    """Configuration for an update_dynamic_variables tool."""

    shared: Optional[bool] = None
    """Whether this tool comes from the shared Tools Library.

    Responses merge shared tools into `tools` with `shared: true`; inline tools
    carry `shared: false`. Read-only: set by the server, not accepted in requests.
    When updating an assistant, omit `shared: true` tools from the request `tools`
    array and manage them through `tool_ids` instead — re-sending their definitions
    creates an inline duplicate (rejected with error code 10015 when the type allows
    only one instance per assistant).
    """


AssistantTool: TypeAlias = Annotated[
    Union[
        Function,
        InferenceEmbeddingWebhookToolParams,
        ClientSideTool,
        RetrievalTool,
        Handoff,
        Hangup,
        Transfer,
        Invite,
        Refer,
        SendDtmf,
        SendMessage,
        SkipTurn,
        Vision,
        Pay,
        UpdateDynamicVariables,
    ],
    PropertyInfo(discriminator="type"),
]
