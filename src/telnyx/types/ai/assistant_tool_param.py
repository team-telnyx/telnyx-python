# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Dict, Union, Iterable, Optional, ForwardRef
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from ..._types import SequenceNotStr

__all__ = [
    "AssistantToolParam",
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


class Function(TypedDict, total=False):
    function: Required["FunctionDefinitionParam"]

    type: Required[Literal["function"]]


class ClientSideToolClientSideToolParameters(TypedDict, total=False):
    """The parameters the tool accepts, described as a JSON Schema object.

    See the [JSON Schema reference](https://json-schema.org/understanding-json-schema) for documentation about the format
    """

    properties: Dict[str, object]
    """The properties of the parameters."""

    required: SequenceNotStr[str]
    """The required properties of the parameters."""

    type: Literal["object"]


class ClientSideToolClientSideTool(TypedDict, total=False):
    description: Required[str]
    """The description of the tool."""

    name: Required[str]
    """The name of the tool."""

    parameters: Required[ClientSideToolClientSideToolParameters]
    """The parameters the tool accepts, described as a JSON Schema object.

    See the
    [JSON Schema reference](https://json-schema.org/understanding-json-schema) for
    documentation about the format
    """


class ClientSideTool(TypedDict, total=False):
    client_side_tool: Required[ClientSideToolClientSideTool]

    type: Required[Literal["client_side_tool"]]


class HandoffHandoffAIAssistant(TypedDict, total=False):
    id: Required[str]
    """The ID of the assistant to hand off to."""

    name: Required[str]
    """Helpful name for giving context on when to handoff to the assistant."""


class HandoffHandoff(TypedDict, total=False):
    ai_assistants: Required[Iterable[HandoffHandoffAIAssistant]]
    """List of possible assistants that can receive a handoff."""

    voice_mode: Literal["unified", "distinct"]
    """
    With the unified voice mode all assistants share the same voice, making the
    handoff transparent to the user. With the distinct voice mode all assistants
    retain their voice configuration, providing the experience of a conference call
    with a team of assistants.
    """


class Handoff(TypedDict, total=False):
    """
    The handoff tool allows the assistant to hand off control of the conversation to another AI assistant. By default, this will happen transparently to the end user.
    """

    handoff: Required[HandoffHandoff]

    type: Required[Literal["handoff"]]


class Hangup(TypedDict, total=False):
    hangup: Required["HangupToolParamsParam"]

    type: Required[Literal["hangup"]]


class TransferTransferTargetsTargetsList(TypedDict, total=False):
    to: Required[str]
    """The destination number or SIP URI of the call."""

    extension: str
    """DTMF digits to send automatically after the transfer destination answers.

    Useful for reaching an extension behind an IVR (e.g. `"200"` to dial extension
    200 once the called party picks up). Allowed characters: `0-9`, `A-D`, `w` (0.5s
    pause), `W` (1s pause), `*`, `#`. Maximum 64 characters. When omitted, no
    automatic DTMF is sent.
    """

    media_encryption: Literal["disabled", "SRTP", "DTLS"]
    """Media encryption for the transfer leg: `SRTP` (SDES-SRTP) or `DTLS` (DTLS-SRTP).

    Applies when `to` is a SIP URI; ignored for phone numbers.
    """

    message: str
    """The warm transfer message to deliver to this specific target.

    When set, it takes precedence over the message the assistant composes from
    `warm_transfer_instructions`.
    """

    name: str
    """The name of the target."""

    sip_auth_password: str
    """SIP Authentication password used for SIP challenges.

    Applies when `to` is a SIP URI.
    """

    sip_auth_username: str
    """SIP Authentication username used for SIP challenges.

    Applies when `to` is a SIP URI.
    """

    sip_transport_protocol: Literal["UDP", "TCP", "TLS"]
    """SIP signaling transport for the transfer leg.

    Use `TLS` for endpoints that only accept TLS (typically on port 5061), such as
    Cisco Webex. Applies when `to` is a SIP URI; ignored for phone numbers.
    """


class TransferTransferBridgeBeep(TypedDict, total=False):
    """
    Plays a short beep once the transfer completes and the calls are bridged, so the transfer destination knows the caller is now on the line. The warm transfer message plays before the bridge; this marks the moment the caller actually joins. Works with and without `warm_transfer_acceptance`.
    """

    enabled: bool
    """Whether to play the beep when the calls are bridged."""

    target_legs: Literal["self", "both"]
    """Who hears the beep.

    `self` plays it to the transfer destination only; `both` plays it to the
    destination and the original caller.
    """


class TransferTransferCustomHeader(TypedDict, total=False):
    name: str

    value: str
    """The value of the header.

    Note that we support mustache templating for the value. For example you can use
    `{{#integration_secret}}test-secret{{/integration_secret}}` to pass the value of
    the integration secret.
    """


class TransferTransferVoicemailDetectionDetectionConfig(TypedDict, total=False):
    """Advanced AMD detection configuration parameters.

    All values are optional - Telnyx will use defaults if not specified.
    """

    after_greeting_silence_millis: int
    """Duration of silence after greeting detection before finalizing the result."""

    between_words_silence_millis: int
    """Maximum silence duration between words during greeting."""

    greeting_duration_millis: int
    """Expected duration of greeting speech."""

    greeting_silence_duration_millis: int
    """
    Duration of silence after the greeting to wait before considering the greeting
    complete.
    """

    greeting_total_analysis_time_millis: int
    """Maximum time to spend analyzing the greeting."""

    initial_silence_millis: int
    """Maximum silence duration at the start of the call before speech."""

    maximum_number_of_words: int
    """Maximum number of words expected in a human greeting."""

    maximum_word_length_millis: int
    """Maximum duration of a single word."""

    min_word_length_millis: int
    """Minimum duration for audio to be considered a word."""

    silence_threshold: int
    """Audio level threshold for silence detection."""

    total_analysis_time_millis: int
    """Total time allowed for AMD analysis."""


class TransferTransferVoicemailDetectionOnVoicemailDetectedVoicemailMessage(TypedDict, total=False):
    """Configuration for the voicemail message to leave.

    Only applicable when action is 'leave_message_and_stop_transfer'.
    """

    message: str
    """The specific message to leave as voicemail (converted to speech).

    Only applicable when type is 'message'.
    """

    type: Literal["message", "warm_transfer_instructions"]
    """The type of voicemail message.

    Use 'message' to leave a specific TTS message, or 'warm_transfer_instructions'
    to play the warm transfer audio.
    """


class TransferTransferVoicemailDetectionOnVoicemailDetected(TypedDict, total=False):
    """Action to take when voicemail is detected on the transferred call."""

    action: Literal["stop_transfer", "leave_message_and_stop_transfer"]
    """The action to take when voicemail is detected.

    'stop_transfer' hangs up immediately. 'leave_message_and_stop_transfer' leaves a
    message then hangs up.
    """

    voicemail_message: TransferTransferVoicemailDetectionOnVoicemailDetectedVoicemailMessage
    """Configuration for the voicemail message to leave.

    Only applicable when action is 'leave_message_and_stop_transfer'.
    """


class TransferTransferVoicemailDetection(TypedDict, total=False):
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on the transferred call. Allows the assistant to detect when a voicemail system answers the transferred call and take appropriate action.
    """

    detection_config: TransferTransferVoicemailDetectionDetectionConfig
    """Advanced AMD detection configuration parameters.

    All values are optional - Telnyx will use defaults if not specified.
    """

    detection_mode: Literal["disabled", "premium"]
    """The AMD detection mode to use.

    'premium' enables premium answering machine detection. 'disabled' turns off AMD
    detection.
    """

    on_voicemail_detected: TransferTransferVoicemailDetectionOnVoicemailDetected
    """Action to take when voicemail is detected on the transferred call."""


class TransferTransferWarmTransferAcceptance(TypedDict, total=False):
    """
    Requires the transfer destination to accept the call before the caller is bridged. When enabled, the assistant speaks privately with the destination after they answer — delivering the warm transfer message and asking whether they take the call — while the caller keeps hearing ringback. The assistant then finalizes the transfer with the built-in `complete_transfer` tool: an accept bridges the calls, a decline hangs up the destination and returns the assistant to the caller with the reason the destination gave. Requires either `warm_transfer_instructions` or a `message` on every target, otherwise the assistant fails to save. Only available for calls started with `ai_assistant_start`; single-caller conversations only (a conference or additional invited participants fall back to a regular warm transfer).
    """

    enabled: bool
    """Whether the destination must accept the transfer before the calls are bridged."""

    end_user_target_context_mode: Literal["private", "shared"]
    """
    Controls whether the private exchange between the assistant and the transfer
    destination is kept out of the conversation. With `private` (default) the
    exchange never reaches the conversation history, AI conversations, webhooks or
    insights, and the transfer tool result is rewritten with the outcome only. With
    `shared` the exchange stays in the conversation like any other messages.
    """

    require_acceptance: bool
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

    timeout_secs: int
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


_TransferTransferReservedKeywords = TypedDict(
    "_TransferTransferReservedKeywords",
    {
        "from": str,
    },
    total=False,
)


class TransferTransfer(_TransferTransferReservedKeywords, total=False):
    targets: Required[Union[Iterable[TransferTransferTargetsTargetsList], str]]
    """The different possible targets of the transfer.

    The assistant will be able to choose one of the targets to transfer the call to.
    This can also be a dynamic variable string like `{{ targets }}` where `targets`
    is returned by the dynamic variables webhook and resolves to an array of target
    objects at runtime.
    """

    bridge_beep: TransferTransferBridgeBeep
    """
    Plays a short beep once the transfer completes and the calls are bridged, so the
    transfer destination knows the caller is now on the line. The warm transfer
    message plays before the bridge; this marks the moment the caller actually
    joins. Works with and without `warm_transfer_acceptance`.
    """

    custom_headers: Iterable[TransferTransferCustomHeader]
    """Custom headers to be added to the SIP INVITE for the transfer command."""

    description: str
    """A description of the transfer tool.

    By default, Telnyx generates this automatically based on the configured targets.
    Typically only set when importing an assistant from another provider that
    allowed a custom description; in that case the provided value is preserved. Most
    users should leave this empty and let Telnyx manage it.
    """

    dial_timeout_secs: int
    """
    How long, in seconds, the dialled destination may keep ringing before the
    transfer leg is hung up. Mirrors the Call Control dial command's `timeout_secs`
    (minimum 5, maximum 600); when omitted, the transfer default of 30 seconds
    applies. The warm-transfer acceptance `timeout_secs` is the separate post-answer
    consult timer.
    """

    diversion: str
    """
    The number the inbound call was received on, forwarded so an unverified
    non-Telnyx `from` can be used as the caller id -- typically to transfer out as
    the original caller by pairing `from: "{{telnyx_end_user_target}}"` with
    `diversion: "{{telnyx_agent_target}}"`. The caller id is only accepted while
    that number is still on an active inbound call to this `diversion` number, and
    the `diversion` number must be one you own or have verified.
    """

    sip_region: Literal["US", "Europe", "Canada", "Australia", "Middle East"]
    """
    SIP edge region the transfer leg egresses from (the Call Control dial command's
    `sip_region`). When omitted, the default `US` region is used; the platform
    validates the value.
    """

    voicemail_detection: TransferTransferVoicemailDetection
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on the
    transferred call. Allows the assistant to detect when a voicemail system answers
    the transferred call and take appropriate action.
    """

    warm_message_delay_ms: Optional[int]
    """
    Optional delay in milliseconds before playing the warm message audio when the
    transferred call is answered. When set, the audio_url is not included in the
    dial command; instead, playback starts after the specified delay. When not set,
    existing behavior (audio_url in dial) is preserved.
    """

    warm_transfer_acceptance: TransferTransferWarmTransferAcceptance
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

    warm_transfer_instructions: str
    """
    Natural language instructions for your agent for how to provide context for the
    transfer recipient.
    """


class Transfer(TypedDict, total=False):
    transfer: Required[TransferTransfer]

    type: Required[Literal["transfer"]]


class InviteInviteCustomHeader(TypedDict, total=False):
    name: str

    value: str
    """The value of the header.

    Note that we support mustache templating for the value. For example you can use
    `{{#integration_secret}}test-secret{{/integration_secret}}` to pass the value of
    the integration secret.
    """


class InviteInviteTargetsTargetsList(TypedDict, total=False):
    to: Required[str]
    """The destination number or SIP URI of the call."""

    name: str
    """The name of the target."""


class InviteInviteVoicemailDetectionOnVoicemailDetected(TypedDict, total=False):
    """Action to take when voicemail is detected on the invited call."""

    action: Literal["stop_invite"]
    """The action to take when voicemail is detected."""


class InviteInviteVoicemailDetection(TypedDict, total=False):
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on the invited call.
    """

    detection_mode: Literal["disabled", "premium"]
    """The AMD detection mode to use.

    'premium' enables premium answering machine detection. 'disabled' turns off AMD
    detection.
    """

    on_voicemail_detected: InviteInviteVoicemailDetectionOnVoicemailDetected
    """Action to take when voicemail is detected on the invited call."""


_InviteInviteReservedKeywords = TypedDict(
    "_InviteInviteReservedKeywords",
    {
        "from": str,
    },
    total=False,
)


class InviteInvite(_InviteInviteReservedKeywords, total=False):
    custom_headers: Iterable[InviteInviteCustomHeader]
    """Custom headers to be added to the SIP INVITE for the invite command."""

    targets: Union[Iterable[InviteInviteTargetsTargetsList], str, None]
    """The different possible targets of the invite.

    The assistant will be able to choose one of the targets to invite to the call.
    This can also be a dynamic variable string like `{{ targets }}` where `targets`
    is returned by the dynamic variables webhook and resolves to an array of target
    objects at runtime. If omitted or null, the invite tool can still be configured
    and targets may be supplied dynamically at runtime.
    """

    voicemail_detection: InviteInviteVoicemailDetection
    """
    Configuration for voicemail detection (AMD - Answering Machine Detection) on the
    invited call.
    """


class Invite(TypedDict, total=False):
    invite: Required[InviteInvite]

    type: Required[Literal["invite"]]


class ReferReferTarget(TypedDict, total=False):
    name: Required[str]
    """The name of the target."""

    sip_address: Required[str]
    """The SIP URI to which the call will be referred."""

    sip_auth_password: str
    """SIP Authentication password used for SIP challenges."""

    sip_auth_username: str
    """SIP Authentication username used for SIP challenges."""


class ReferReferCustomHeader(TypedDict, total=False):
    name: str

    value: str
    """The value of the header.

    Note that we support mustache templating for the value. For example you can use
    `{{#integration_secret}}test-secret{{/integration_secret}}` to pass the value of
    the integration secret.
    """


class ReferReferSipHeader(TypedDict, total=False):
    name: Literal["User-to-User", "Diversion"]

    value: str
    """The value of the header.

    Note that we support mustache templating for the value. For example you can use
    `{{#integration_secret}}test-secret{{/integration_secret}}` to pass the value of
    the integration secret.
    """


class ReferRefer(TypedDict, total=False):
    targets: Required[Iterable[ReferReferTarget]]
    """The different possible targets of the SIP refer.

    The assistant will be able to choose one of the targets to refer the call to.
    """

    custom_headers: Iterable[ReferReferCustomHeader]
    """Custom headers to be added to the SIP REFER."""

    sip_headers: Iterable[ReferReferSipHeader]
    """SIP headers to be added to the SIP REFER.

    Currently only User-to-User and Diversion headers are supported.
    """


class Refer(TypedDict, total=False):
    refer: Required[ReferRefer]

    type: Required[Literal["refer"]]


class SendDtmf(TypedDict, total=False):
    send_dtmf: Required[Dict[str, object]]

    type: Required[Literal["send_dtmf"]]


class SendMessageSendMessage(TypedDict, total=False, extra_items=object):  # type: ignore[call-arg]
    message_template: Optional[str]
    """
    Optional message template with dynamic variable support using mustache syntax
    (e.g., {{variable_name}}). When set, the assistant will use this template for
    the SMS body instead of generating one. Dynamic variables like
    {{telnyx_end_user_target}}, {{telnyx_agent_target}}, and custom webhook-provided
    variables will be resolved at runtime.
    """


class SendMessage(TypedDict, total=False):
    """
    The send_message tool allows the assistant to send SMS or MMS messages to the end user. The 'to' and 'from' addresses are automatically determined from the conversation context, and the message text is generated by the assistant unless a message_template is provided for runtime variable substitution.
    """

    send_message: Required[SendMessageSendMessage]

    type: Required[Literal["send_message"]]


class SkipTurnSkipTurn(TypedDict, total=False):
    description: str
    """The description of the function that will be passed to the assistant."""


class SkipTurn(TypedDict, total=False):
    skip_turn: Required[SkipTurnSkipTurn]

    type: Required[Literal["skip_turn"]]


class Vision(TypedDict, total=False):
    """
    Lets the assistant look at recent image frames the client sent into the conversation (for example webcam or screen-share frames). Frames are sent with `conversation.item.create` and `item.buffer: true`; they never trigger a response on their own. The assistant decides when to look and which frames it needs. Requires a model that supports image input.
    """

    type: Required[Literal["vision"]]

    vision: "VisionToolParamsParam"


class Pay(TypedDict, total=False):
    """
    The pay tool allows the assistant to collect card payments from the caller via DTMF during the conversation. Recording is automatically paused while the pay tool is active and resumes when the payment flow completes. The connector_name must reference a pay connector configured in the Telnyx API.
    """

    pay: Required["PayToolParamsParam"]

    type: Required[Literal["pay"]]


class UpdateDynamicVariables(TypedDict, total=False):
    """
    The update_dynamic_variables tool lets the assistant write values into the conversation's dynamic-variables context during the call. Updated variables are available to later `{{variable}}` interpolation (prompts, speak nodes, message templates) and to flow edge conditions. Declare each variable the assistant is allowed to set under `updatable_variables`.
    """

    type: Required[Literal["update_dynamic_variables"]]

    update_dynamic_variables: Required["UpdateDynamicVariablesToolParamsParam"]
    """Configuration for an update_dynamic_variables tool."""


if TYPE_CHECKING:
    AssistantToolParam: TypeAlias = Union[
        Function,
        "InferenceEmbeddingWebhookToolParamsParam",
        ClientSideTool,
        "RetrievalToolParam",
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
    ]
else:
    AssistantToolParam = Union[
        Function,
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).InferenceEmbeddingWebhookToolParamsParam"),
        ClientSideTool,
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).RetrievalToolParam"),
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
    ]

from .retrieval_tool_param import RetrievalToolParam
from .pay_tool_params_param import PayToolParamsParam
from .hangup_tool_params_param import HangupToolParamsParam
from .vision_tool_params_param import VisionToolParamsParam
from .openai.function_definition_param import FunctionDefinitionParam
from .update_dynamic_variables_tool_params_param import UpdateDynamicVariablesToolParamsParam
from .inference_embedding_webhook_tool_params_param import InferenceEmbeddingWebhookToolParamsParam
