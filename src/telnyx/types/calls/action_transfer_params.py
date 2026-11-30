# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Iterable
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo
from ..sip_header_param import SipHeaderParam
from ..custom_sip_header_param import CustomSipHeaderParam
from ..sound_modifications_param import SoundModificationsParam

__all__ = ["ActionTransferParams", "AnsweringMachineDetectionConfig", "WebhookRetriesPolicies"]


class ActionTransferParams(TypedDict, total=False):
    to: Required[str]
    """The DID or SIP URI to dial out to.

    For SIP URI destinations, append `;secure=true` or `;secure=srtp` to enable SRTP
    media encryption for that endpoint, or `;secure=dtls` to enable DTLS media
    encryption for that endpoint. If `media_encryption` is set to `SRTP` or `DTLS`,
    it takes precedence over any per-endpoint `secure` URI parameter. You may also
    append a comma followed by DTMF digits (e.g. `+18004247767,200`) to play those
    digits as DTMF once the transfer destination answers — equivalent to setting
    `send_digits_on_answer` separately. If both are present, the explicit
    `send_digits_on_answer` parameter takes precedence.
    """

    answering_machine_detection: Literal[
        "premium",
        "premium_ios_call_screening_detection",
        "detect",
        "detect_beep",
        "detect_words",
        "greeting_end",
        "disabled",
    ]
    """Enables Answering Machine Detection.

    When a call is answered, Telnyx runs real-time detection to determine if it was
    picked up by a human or a machine and sends an `call.machine.detection.ended`
    webhook with the analysis result. If 'greeting_end' or 'detect_words' is used
    and a 'machine' is detected, you will receive another
    'call.machine.greeting.ended' webhook when the answering machine greeting ends
    with a beep or silence. If `detect_beep` is used, you will only receive
    'call.machine.greeting.ended' if a beep is detected. If
    `answering_machine_detection` is set to `premium_ios_call_screening_detection`,
    Premium AMD runs with iOS Call Screening support: after an initial `machine`
    result, Telnyx listens for the iOS call-screening prompt to end or for an Apple
    Call Screening tone, sends `call.machine.premium.greeting.ended` with
    `result=prompt_ended` or `call.machine.premium.call_screening.detected` with
    `result=screening` respectively. When the Apple Call Screening tone is detected,
    Premium AMD is restarted on the screened call and a
    `call.machine.premium.detection.ended` webhook with the post-screening
    classification follows.
    """

    answering_machine_detection_config: AnsweringMachineDetectionConfig
    """
    Optional configuration parameters to modify 'answering_machine_detection'
    performance. Only `total_analysis_time_millis` and `greeting_duration_millis`
    parameters are applicable when `premium` is selected as
    answering_machine_detection. `prompt_end_timeout_millis` is additionally
    applicable when `premium_ios_call_screening_detection` is selected.
    """

    audio_url: str
    """
    The URL of a file to be played back when the transfer destination answers before
    bridging the call. The URL can point to either a WAV or MP3 file. media_name and
    audio_url cannot be used together in one request.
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

    custom_headers: Iterable[CustomSipHeaderParam]
    """Custom headers to be added to the SIP INVITE."""

    diversion: str
    """The `to` number of an active inbound call, in +E164 format.

    Telnyx checks whether there is currently an active inbound call where `to`
    matches this `diversion` value and `from` matches the `from` number supplied for
    this request. If such a call exists, the `from` number is treated as verified
    (since it is already on an active inbound call to you) and can be used as the
    caller id for this outbound call.
    """

    early_media: bool
    """If set to false, early media will not be passed to the originating leg."""

    from_: Annotated[str, PropertyInfo(alias="from")]
    """
    The `from` number to be used as the caller id presented to the destination (`to`
    number). The number should be in +E164 format. This attribute will default to
    the `to` number of the original call if omitted.
    """

    from_display_name: str
    """
    The `from_display_name` string to be used as the caller id name (SIP From
    Display Name) presented to the destination (`to` number). The string should have
    a maximum of 128 characters, containing only letters, numbers, spaces, and
    -\\__~!.+ special characters. If ommited, the display name will be the same as the
    number in the `from` field.
    """

    media_encryption: Literal["disabled", "SRTP", "DTLS"]
    """Defines whether media should be encrypted on the new call leg.

    For SIP URI destinations, media encryption can also be requested per endpoint
    with the `secure` URI parameter: `;secure=true` or `;secure=srtp` enables SRTP,
    and `;secure=dtls` enables DTLS. This parameter, when set to `SRTP` or `DTLS`,
    takes precedence over the per-endpoint `secure` value.
    """

    media_name: str
    """
    The media_name of a file to be played back when the transfer destination answers
    before bridging the call. The media_name must point to a file previously
    uploaded to api.telnyx.com/v2/media by the same user/organization. The file must
    either be a WAV or MP3 file.
    """

    mute_dtmf: Literal["none", "both", "self", "opposite"]
    """When enabled, DTMF tones are not passed to the call participant.

    The webhooks containing the DTMF information will be sent.
    """

    park_after_unbridge: str
    """Specifies behavior after the bridge ends (i.e.

    the opposite leg either hangs up or is transferred). If supplied with the value
    `self`, the current leg will be parked after unbridge. If not set, the default
    behavior is to hang up the leg.
    """

    preferred_codecs: str
    """
    The list of comma-separated codecs in order of preference to be used during the
    call. The codecs supported are `G722`, `PCMU`, `PCMA`, `G729`, `OPUS`, `VP8`,
    `H264`, `AMR-WB`.
    """

    privacy: Literal["id", "none"]
    """Indicates the privacy level to be used for the call.

    When set to `id`, caller ID information (name and number) will be hidden from
    the called party. When set to `none` or omitted, caller ID will be shown
    normally.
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

    route_to_mobile: bool
    """
    When set to true, routes the call directly to the mobile device associated with
    the destination Telnyx Mobile number, bypassing Inbound Calls Interception
    configured in the Telnyx Portal under Mobile Numbers → select the number → Voice
    → Call Interception. Use this when transferring an intercepted call to the
    mobile device to prevent the call from being intercepted again. Defaults to
    false.
    """

    send_digits_on_answer: str
    """DTMF digits to send automatically after the transfer destination answers.

    Useful for reaching an extension behind an IVR (e.g. `"200"` to dial extension
    200 once the called party picks up). Allowed characters: `0-9`, `A-D`, `w` (0.5s
    pause), `W` (1s pause), `*`, `#`. Maximum 64 characters. When omitted, no
    automatic DTMF is sent. May also be supplied inline by appending `,<digits>` to
    `to` (e.g. `to=+18004247767,200`); if both forms are present, this explicit
    field takes precedence.
    """

    sip_auth_password: str
    """SIP Authentication password used for SIP challenges."""

    sip_auth_username: str
    """SIP Authentication username used for SIP challenges."""

    sip_headers: Iterable[SipHeaderParam]
    """SIP headers to be added to the SIP INVITE.

    Currently only User-to-User header is supported.
    """

    sip_region: Literal["US", "Europe", "Canada", "Australia", "Middle East"]
    """Defines the SIP region to be used for the call."""

    sip_transport_protocol: Literal["UDP", "TCP", "TLS"]
    """Defines SIP transport protocol to be used on the call."""

    sound_modifications: SoundModificationsParam
    """Use this field to modify sound effects, for example adjust the pitch."""

    target_leg_client_state: str
    """Use this field to add state to every subsequent webhook for the new leg.

    It must be a valid Base-64 encoded string.
    """

    time_limit_secs: int
    """Sets the maximum duration of a Call Control Leg in seconds.

    If the time limit is reached, the call will hangup and a `call.hangup` webhook
    with a `hangup_cause` of `time_limit` will be sent. For example, by setting a
    time limit of 120 seconds, a Call Leg will be automatically terminated two
    minutes after being answered. The default time limit is 14400 seconds or 4 hours
    and this is also the maximum allowed call length.
    """

    timeout_secs: int
    """
    The number of seconds that Telnyx will wait for the call to be answered by the
    destination to which it is being transferred. If the timeout is reached before
    an answer is received, the call will hangup and a `call.hangup` webhook with a
    `hangup_cause` of `timeout` will be sent. Minimum value is 5 seconds. Maximum
    value is 600 seconds.
    """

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


class AnsweringMachineDetectionConfig(TypedDict, total=False):
    """
    Optional configuration parameters to modify 'answering_machine_detection' performance. Only `total_analysis_time_millis` and `greeting_duration_millis` parameters are applicable when `premium` is selected as answering_machine_detection. `prompt_end_timeout_millis` is additionally applicable when `premium_ios_call_screening_detection` is selected.
    """

    after_greeting_silence_millis: int
    """
    Silence duration threshold after a greeting message or voice for it be
    considered human.
    """

    beep_detection_profile: Literal["both", "freq_only"]
    """Selects which detectors must validate a beep.

    `both` requires the amplitude and frequency detectors to agree. `freq_only` uses
    the frequency detector alone, for beeps whose volume is too unsteady for the
    default profile.
    """

    beep_max_frequency_hz: int
    """Highest frequency, in Hz, that a tone can reach and still be treated as a beep.

    Only used when beep detection is active.
    """

    beep_min_frequency_hz: int
    """Lowest frequency, in Hz, that a tone must reach to be treated as a beep.

    Raising it above 480 excludes North American ringback (440 + 480 Hz), which can
    otherwise be reported as a beep when the `freq_only` profile is in use. Only
    used when beep detection is active.
    """

    beep_min_tone_duration_millis: int
    """Shortest tone, in milliseconds, that can be treated as a beep.

    Raising it rejects brief tones such as call-progress blips. Only used when beep
    detection is active.
    """

    beep_spectral_confirmation: bool
    """
    When enabled, a candidate beep must pass an additional spectral check before it
    is reported. Only used when beep detection is active.
    """

    beep_spectral_min_purity: float
    """Minimum spectral purity, from 0 to 1, for a tone to be treated as a beep.

    Raising it rejects mixed tones such as ringback, which combines two frequencies.
    Only used when beep detection is active.
    """

    beep_spectral_reject_fax_cng: bool
    """When enabled, the fax CNG tone is rejected rather than reported as a beep.

    Only used when beep detection is active.
    """

    beep_spectral_window_millis: int
    """Length of the spectral confirmation window, in milliseconds.

    Only used when beep detection is active.
    """

    between_words_silence_millis: int
    """Maximum threshold for silence between words."""

    greeting_duration_millis: int
    """Maximum threshold of a human greeting.

    If greeting longer than this value, considered machine.
    """

    greeting_silence_duration_millis: int
    """If machine already detected, maximum threshold for silence between words.

    If exceeded, the greeting is considered ended.
    """

    greeting_total_analysis_time_millis: int
    """
    If machine already detected, maximum timeout threshold to determine the end of
    the machine greeting.
    """

    initial_silence_millis: int
    """If initial silence duration is greater than this value, consider it a machine."""

    maximum_number_of_words: int
    """If number of detected words is greater than this value, consder it a machine."""

    maximum_word_length_millis: int
    """If a single word lasts longer than this threshold, consider it a machine."""

    prompt_end_timeout_millis: int
    """
    Maximum time Telnyx waits, in milliseconds, for the iOS call-screening prompt to
    end after Premium AMD initially detects a `machine`. Used when
    `answering_machine_detection` is `premium_ios_call_screening_detection`.
    Defaults to 5000 milliseconds.
    """

    silence_threshold: int
    """Minimum noise threshold for any analysis."""

    total_analysis_time_millis: int
    """Maximum timeout threshold for overall detection."""


class WebhookRetriesPolicies(TypedDict, total=False):
    retries_ms: Iterable[int]
    """Array of delays in milliseconds between retry attempts.

    Total sum cannot exceed 60000ms.
    """
