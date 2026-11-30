# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ...._utils import PropertyInfo

__all__ = [
    "CallCallsParams",
    "Body",
    "BodyWithURL",
    "BodyWithURLCustomHeader",
    "BodyWithTeXml",
    "BodyWithTeXmlCustomHeader",
    "BodyApplicationDefault",
    "BodyApplicationDefaultCustomHeader",
]


class CallCallsParams(TypedDict, total=False):
    body: Required[Body]


class BodyWithURLCustomHeader(TypedDict, total=False):
    name: Required[str]
    """The name of the custom header"""

    value: Required[str]
    """The value of the custom header"""


class BodyWithURL(TypedDict, total=False):
    url: Required[Annotated[str, PropertyInfo(alias="Url")]]
    """The URL from which Telnyx will retrieve the TeXML call instructions."""

    application_sid: Annotated[str, PropertyInfo(alias="ApplicationSid")]
    """
    The ID of the TeXML Application that will handle the call, for example
    `1293384261075731499`. The `ApplicationSid` name is kept for Twilio API
    compatibility, but the value is the numeric ID of one of your TeXML Applications
    (see the TeXML Applications API or the Mission Control Portal), not a Twilio
    `AP...` SID. If `Url` and `Texml` are omitted, Telnyx fetches instructions from
    the XML Request URL configured on this application.
    """

    async_amd: Annotated[bool, PropertyInfo(alias="AsyncAmd")]
    """Select whether to perform answering machine detection in the background.

    By default execution is blocked until Answering Machine Detection is completed.
    """

    async_amd_status_callback: Annotated[str, PropertyInfo(alias="AsyncAmdStatusCallback")]
    """URL destination for Telnyx to send AMD callback events to for the call."""

    async_amd_status_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="AsyncAmdStatusCallbackMethod")
    ]
    """HTTP request type used for `AsyncAmdStatusCallback`.

    The default value is inherited from TeXML Application setting.
    """

    caller_id: Annotated[str, PropertyInfo(alias="CallerId")]
    """
    To be used as the caller id name (SIP From Display Name) presented to the
    destination (`To` number). The string should have a maximum of 128 characters,
    containing only letters, numbers, spaces, and `-_~!.+` special characters. If
    ommited, the display name will be the same as the number in the `From` field.
    """

    cancel_playback_on_detect_message_end: Annotated[bool, PropertyInfo(alias="CancelPlaybackOnDetectMessageEnd")]
    """Whether to cancel ongoing playback on `greeting ended` detection.

    Defaults to `true`.
    """

    cancel_playback_on_machine_detection: Annotated[bool, PropertyInfo(alias="CancelPlaybackOnMachineDetection")]
    """Whether to cancel ongoing playback on `machine` detection. Defaults to `true`."""

    custom_headers: Annotated[Iterable[BodyWithURLCustomHeader], PropertyInfo(alias="CustomHeaders")]
    """Custom HTTP headers to be sent with the call.

    Each header should be an object with 'name' and 'value' properties.
    """

    deepfake_detection: Annotated[Literal["Enable"], PropertyInfo(alias="DeepfakeDetection")]
    """Enables Deepfake Detection on the dialed call.

    When enabled, audio from the remote party is analyzed to determine whether the
    voice is AI-generated. Results are delivered asynchronously via a callback.
    """

    deepfake_detection_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="DeepfakeDetectionCallbackMethod")
    ]
    """HTTP request type used for `DeepfakeDetectionCallbackUrl`."""

    deepfake_detection_callback_url: Annotated[str, PropertyInfo(alias="DeepfakeDetectionCallbackUrl")]
    """
    URL destination for Telnyx to send deepfake detection callback events to for the
    call.
    """

    detection_mode: Annotated[
        Literal["Premium", "Regular", "PremiumCallScreening"], PropertyInfo(alias="DetectionMode")
    ]
    """
    Allows you to choose between Regular, Premium, and PremiumCallScreening
    detections. See
    https://developers.telnyx.com/docs/voice/programmable-voice/answering-machine-detection
    """

    fallback_url: Annotated[str, PropertyInfo(alias="FallbackUrl")]
    """
    A failover URL for which Telnyx will retrieve the TeXML call instructions if the
    `Url` is not responding.
    """

    from_: Annotated[str, PropertyInfo(alias="From")]
    """The phone number of the party that initiated the call.

    Phone numbers are formatted with a `+` and country code.
    """

    machine_detection: Annotated[
        Literal["Enable", "Disable", "DetectMessageEnd"], PropertyInfo(alias="MachineDetection")
    ]
    """Enables Answering Machine Detection."""

    machine_detection_beep_max_frequency: Annotated[int, PropertyInfo(alias="MachineDetectionBeepMaxFrequency")]
    """Highest frequency, in Hz, that a tone can reach and still be treated as a beep.

    Only used when MachineDetection is enabled.
    """

    machine_detection_beep_min_frequency: Annotated[int, PropertyInfo(alias="MachineDetectionBeepMinFrequency")]
    """Lowest frequency, in Hz, that a tone must reach to be treated as a beep.

    Raising it above 480 excludes North American ringback (440 + 480 Hz), which can
    otherwise be reported as a beep when the `freq_only` profile is in use. Only
    used when MachineDetection is enabled.
    """

    machine_detection_beep_min_tone_duration: Annotated[int, PropertyInfo(alias="MachineDetectionBeepMinToneDuration")]
    """Shortest tone, in milliseconds, that can be treated as a beep.

    Raising it rejects brief tones such as call-progress blips. Only used when
    MachineDetection is enabled.
    """

    machine_detection_beep_profile: Annotated[
        Literal["both", "freq_only"], PropertyInfo(alias="MachineDetectionBeepProfile")
    ]
    """Selects which detectors must validate a beep.

    `both` requires the amplitude and frequency detectors to agree. `freq_only` uses
    the frequency detector alone, for beeps whose volume is too unsteady for the
    default profile. Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_confirmation: Annotated[
        bool, PropertyInfo(alias="MachineDetectionBeepSpectralConfirmation")
    ]
    """
    When enabled, a candidate beep must pass an additional spectral check before it
    is reported. Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_min_purity: Annotated[
        float, PropertyInfo(alias="MachineDetectionBeepSpectralMinPurity")
    ]
    """Minimum spectral purity, from 0 to 1, for a tone to be treated as a beep.

    Raising it rejects mixed tones such as ringback, which combines two frequencies.
    Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_reject_fax_cng: Annotated[
        bool, PropertyInfo(alias="MachineDetectionBeepSpectralRejectFaxCng")
    ]
    """When enabled, the fax CNG tone is rejected rather than reported as a beep.

    Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_window: Annotated[int, PropertyInfo(alias="MachineDetectionBeepSpectralWindow")]
    """Length of the spectral confirmation window, in milliseconds.

    Only used when MachineDetection is enabled.
    """

    machine_detection_prompt_end_timeout: Annotated[int, PropertyInfo(alias="MachineDetectionPromptEndTimeout")]
    """
    Silence duration threshold after a call screening prompt before ending prompt
    detection, in milliseconds. Used when `DetectionMode` is `PremiumCallScreening`.
    """

    machine_detection_silence_timeout: Annotated[int, PropertyInfo(alias="MachineDetectionSilenceTimeout")]
    """If initial silence duration is greater than this value, consider it a machine.

    Ignored when `premium` detection is used.
    """

    machine_detection_speech_end_threshold: Annotated[int, PropertyInfo(alias="MachineDetectionSpeechEndThreshold")]
    """
    Silence duration threshold after a greeting message or voice for it be
    considered human. Ignored when `premium` detection is used.
    """

    machine_detection_speech_threshold: Annotated[int, PropertyInfo(alias="MachineDetectionSpeechThreshold")]
    """Maximum threshold of a human greeting.

    If greeting longer than this value, considered machine. Ignored when `premium`
    detection is used.
    """

    machine_detection_timeout: Annotated[int, PropertyInfo(alias="MachineDetectionTimeout")]
    """Maximum timeout threshold in milliseconds for overall detection."""

    media_encryption: Annotated[Literal["disabled", "SRTP", "DTLS"], PropertyInfo(alias="MediaEncryption")]
    """Defines whether media should be encrypted on the call.

    When set to `SRTP`, the call will use Secure Real-time Transport Protocol for
    media encryption. When set to `DTLS`, the call will use DTLS for media
    encryption. Only supported for SIP destinations.
    """

    preferred_codecs: Annotated[str, PropertyInfo(alias="PreferredCodecs")]
    """The list of comma-separated codecs to be offered on a call."""

    record: Annotated[bool, PropertyInfo(alias="Record")]
    """Whether to record the entire participant's call leg. Defaults to `false`."""

    recording_channels: Annotated[Literal["mono", "dual"], PropertyInfo(alias="RecordingChannels")]
    """The number of channels in the final recording. Defaults to `mono`."""

    recording_redaction: Annotated[str, PropertyInfo(alias="RecordingRedaction")]
    """
    Silences spoken details of the given kinds in the recording: one or more of
    `pci` (card number, expiry date, security code), `pii` (personal details such as
    names, phone numbers, addresses and other identifying numbers) and `phi` (health
    details such as medications, doses and conditions), separated by commas, for
    example `pci,pii`. Redaction works on English speech only. Redacted recordings
    are charged at the Deepgram speech-to-text rate.
    """

    recording_status_callback: Annotated[str, PropertyInfo(alias="RecordingStatusCallback")]
    """The URL the recording callbacks will be sent to."""

    recording_status_callback_event: Annotated[str, PropertyInfo(alias="RecordingStatusCallbackEvent")]
    """
    The changes to the recording's state that should generate a call to
    `RecoridngStatusCallback`. Can be: `in-progress`, `completed` and `absent`.
    Separate multiple values with a space. Defaults to `completed`.
    """

    recording_status_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="RecordingStatusCallbackMethod")
    ]
    """HTTP request type used for `RecordingStatusCallback`. Defaults to `POST`."""

    recording_timeout: Annotated[int, PropertyInfo(alias="RecordingTimeout")]
    """
    The number of seconds that Telnyx will wait for the recording to be stopped if
    silence is detected. The timer only starts when the speech is detected. Please
    note that the transcription is used to detect silence and the related charge
    will be applied. The minimum value is 0. The default value is 0 (infinite)
    """

    recording_track: Annotated[Literal["inbound", "outbound", "both"], PropertyInfo(alias="RecordingTrack")]
    """The audio track to record for the call. The default is `both`."""

    send_digits: Annotated[str, PropertyInfo(alias="SendDigits")]
    """DTMF digits to send automatically after the called party answers, e.g.

    to reach an extension behind an IVR. Allowed characters: `0-9`, `A-D`, `w` (0.5s
    pause), `W` (1s pause), `*`, `#`. Maximum 64 characters.
    """

    send_recording_url: Annotated[bool, PropertyInfo(alias="SendRecordingUrl")]
    """Whether to send RecordingUrl in webhooks."""

    sip_auth_password: Annotated[str, PropertyInfo(alias="SipAuthPassword")]
    """The password to use for SIP authentication."""

    sip_auth_username: Annotated[str, PropertyInfo(alias="SipAuthUsername")]
    """The username to use for SIP authentication."""

    sip_region: Annotated[
        Literal["US", "Europe", "Canada", "Australia", "Middle East"], PropertyInfo(alias="SipRegion")
    ]
    """Defines the SIP region to be used for the call."""

    status_callback: Annotated[str, PropertyInfo(alias="StatusCallback")]
    """URL destination for Telnyx to send status callback events to for the call."""

    status_callback_event: Annotated[str, PropertyInfo(alias="StatusCallbackEvent")]
    """The call events for which Telnyx should send a webhook.

    Multiple events can be defined when separated by a space.
    """

    status_callback_method: Annotated[Literal["GET", "POST"], PropertyInfo(alias="StatusCallbackMethod")]
    """HTTP request type used for `StatusCallback`."""

    stream_auth_token: Annotated[str, PropertyInfo(alias="StreamAuthToken")]
    """An authentication token for the WebSocket server.

    It is sent as the `x-telnyx-streaming-auth-token` header of the WebSocket
    handshake and repeated as `connected.x-telnyx-streaming-auth-token` in the
    `connected` event. Maximum length is 4000 characters. Requires `StreamUrl`.
    """

    stream_bidirectional_codec: Annotated[
        Literal["PCMU", "PCMA", "G722", "OPUS", "AMR-WB", "L16"], PropertyInfo(alias="StreamBidirectionalCodec")
    ]
    """Indicates the codec for bidirectional streaming RTP payloads.

    Used only with `StreamBidirectionalMode=rtp`. Case sensitive. Requires
    `StreamUrl`.
    """

    stream_bidirectional_mode: Annotated[Literal["mp3", "rtp"], PropertyInfo(alias="StreamBidirectionalMode")]
    """Configures the method of bidirectional streaming: `mp3` or `rtp`.

    Requires `StreamUrl`.
    """

    stream_bidirectional_sampling_rate: Annotated[
        Literal[8000, 16000, 22050, 24000, 48000], PropertyInfo(alias="StreamBidirectionalSamplingRate")
    ]
    """Audio sampling rate for bidirectional streaming, in Hz. Requires `StreamUrl`."""

    stream_codec: Annotated[
        Literal["PCMU", "PCMA", "G722", "OPUS", "AMR-WB", "L16", "default"], PropertyInfo(alias="StreamCodec")
    ]
    """Specifies the codec to be used for the streamed audio.

    When set to `default` or when transcoding is not possible, the codec from the
    call will be used. Requires `StreamUrl`.
    """

    stream_establish_before_call_originate: Annotated[bool, PropertyInfo(alias="StreamEstablishBeforeCallOriginate")]
    """
    Establishes the WebSocket connection before the destination is dialed, so no
    audio is missed while the connection is set up. If the WebSocket connection
    can't be established, the call is not placed and the request fails with a `422`
    error. `StreamUrl` is required when this is `true`.
    """

    stream_track: Annotated[
        Literal["inbound_track", "outbound_track", "both_tracks"], PropertyInfo(alias="StreamTrack")
    ]
    """Specifies which track should be streamed. Requires `StreamUrl`."""

    stream_url: Annotated[str, PropertyInfo(alias="StreamUrl")]
    """
    The destination WebSocket address where the call's media stream is delivered,
    for example `wss://www.example.com/websocket`. When set, a media stream is
    started on the outbound call. Required when any other `Stream*` parameter is
    set. Can't be combined with `SuperviseCallSid`.
    """

    supervise_call_sid: Annotated[str, PropertyInfo(alias="SuperviseCallSid")]
    """The call control ID of the existing call to supervise.

    When provided, the created leg will be added to the specified call in
    supervising mode. Status callbacks and action callbacks will NOT be sent for the
    supervising leg.
    """

    supervising_role: Annotated[Literal["barge", "whisper", "monitor"], PropertyInfo(alias="SupervisingRole")]
    """The supervising role for the new leg.

    Determines the audio behavior: barge (hear both sides), whisper (only hear
    supervisor), monitor (hear both sides but supervisor muted). Default: barge
    """

    texml: Annotated[Optional[str], PropertyInfo(alias="Texml")]

    time_limit: Annotated[int, PropertyInfo(alias="TimeLimit")]
    """The maximum duration of the call in seconds.

    The minimum value is 30 and the maximum value is 14400 (4 hours). Default is
    14400 seconds.
    """

    timeout: Annotated[int, PropertyInfo(alias="Timeout")]
    """
    The number of seconds to wait for the called party to answer the call before the
    call is canceled. The minimum value is 5 and the maximum value is 120. Default
    is 30 seconds.
    """

    to: Annotated[str, PropertyInfo(alias="To")]
    """The phone number of the called party.

    Phone numbers are formatted with a `+` and country code.
    """

    trim: Annotated[Literal["trim-silence", "do-not-trim"], PropertyInfo(alias="Trim")]
    """Whether to trim any leading and trailing silence from the recording.

    Defaults to `trim-silence`.
    """

    url_method: Annotated[Literal["GET", "POST"], PropertyInfo(alias="UrlMethod")]
    """HTTP request type used for `Url`.

    The default value is inherited from TeXML Application setting.
    """


class BodyWithTeXmlCustomHeader(TypedDict, total=False):
    name: Required[str]
    """The name of the custom header"""

    value: Required[str]
    """The value of the custom header"""


class BodyWithTeXml(TypedDict, total=False):
    texml: Required[Annotated[str, PropertyInfo(alias="Texml")]]
    """TeXML to be used as instructions for the call.

    If provided, the call will execute these instructions instead of fetching from
    the Url.
    """

    application_sid: Annotated[str, PropertyInfo(alias="ApplicationSid")]
    """
    The ID of the TeXML Application that will handle the call, for example
    `1293384261075731499`. The `ApplicationSid` name is kept for Twilio API
    compatibility, but the value is the numeric ID of one of your TeXML Applications
    (see the TeXML Applications API or the Mission Control Portal), not a Twilio
    `AP...` SID. If `Url` and `Texml` are omitted, Telnyx fetches instructions from
    the XML Request URL configured on this application.
    """

    async_amd: Annotated[bool, PropertyInfo(alias="AsyncAmd")]
    """Select whether to perform answering machine detection in the background.

    By default execution is blocked until Answering Machine Detection is completed.
    """

    async_amd_status_callback: Annotated[str, PropertyInfo(alias="AsyncAmdStatusCallback")]
    """URL destination for Telnyx to send AMD callback events to for the call."""

    async_amd_status_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="AsyncAmdStatusCallbackMethod")
    ]
    """HTTP request type used for `AsyncAmdStatusCallback`.

    The default value is inherited from TeXML Application setting.
    """

    caller_id: Annotated[str, PropertyInfo(alias="CallerId")]
    """
    To be used as the caller id name (SIP From Display Name) presented to the
    destination (`To` number). The string should have a maximum of 128 characters,
    containing only letters, numbers, spaces, and `-_~!.+` special characters. If
    ommited, the display name will be the same as the number in the `From` field.
    """

    cancel_playback_on_detect_message_end: Annotated[bool, PropertyInfo(alias="CancelPlaybackOnDetectMessageEnd")]
    """Whether to cancel ongoing playback on `greeting ended` detection.

    Defaults to `true`.
    """

    cancel_playback_on_machine_detection: Annotated[bool, PropertyInfo(alias="CancelPlaybackOnMachineDetection")]
    """Whether to cancel ongoing playback on `machine` detection. Defaults to `true`."""

    custom_headers: Annotated[Iterable[BodyWithTeXmlCustomHeader], PropertyInfo(alias="CustomHeaders")]
    """Custom HTTP headers to be sent with the call.

    Each header should be an object with 'name' and 'value' properties.
    """

    deepfake_detection: Annotated[Literal["Enable"], PropertyInfo(alias="DeepfakeDetection")]
    """Enables Deepfake Detection on the dialed call.

    When enabled, audio from the remote party is analyzed to determine whether the
    voice is AI-generated. Results are delivered asynchronously via a callback.
    """

    deepfake_detection_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="DeepfakeDetectionCallbackMethod")
    ]
    """HTTP request type used for `DeepfakeDetectionCallbackUrl`."""

    deepfake_detection_callback_url: Annotated[str, PropertyInfo(alias="DeepfakeDetectionCallbackUrl")]
    """
    URL destination for Telnyx to send deepfake detection callback events to for the
    call.
    """

    detection_mode: Annotated[
        Literal["Premium", "Regular", "PremiumCallScreening"], PropertyInfo(alias="DetectionMode")
    ]
    """
    Allows you to choose between Regular, Premium, and PremiumCallScreening
    detections. See
    https://developers.telnyx.com/docs/voice/programmable-voice/answering-machine-detection
    """

    fallback_url: Annotated[str, PropertyInfo(alias="FallbackUrl")]
    """
    A failover URL for which Telnyx will retrieve the TeXML call instructions if the
    `Url` is not responding.
    """

    from_: Annotated[str, PropertyInfo(alias="From")]
    """The phone number of the party that initiated the call.

    Phone numbers are formatted with a `+` and country code.
    """

    machine_detection: Annotated[
        Literal["Enable", "Disable", "DetectMessageEnd"], PropertyInfo(alias="MachineDetection")
    ]
    """Enables Answering Machine Detection."""

    machine_detection_beep_max_frequency: Annotated[int, PropertyInfo(alias="MachineDetectionBeepMaxFrequency")]
    """Highest frequency, in Hz, that a tone can reach and still be treated as a beep.

    Only used when MachineDetection is enabled.
    """

    machine_detection_beep_min_frequency: Annotated[int, PropertyInfo(alias="MachineDetectionBeepMinFrequency")]
    """Lowest frequency, in Hz, that a tone must reach to be treated as a beep.

    Raising it above 480 excludes North American ringback (440 + 480 Hz), which can
    otherwise be reported as a beep when the `freq_only` profile is in use. Only
    used when MachineDetection is enabled.
    """

    machine_detection_beep_min_tone_duration: Annotated[int, PropertyInfo(alias="MachineDetectionBeepMinToneDuration")]
    """Shortest tone, in milliseconds, that can be treated as a beep.

    Raising it rejects brief tones such as call-progress blips. Only used when
    MachineDetection is enabled.
    """

    machine_detection_beep_profile: Annotated[
        Literal["both", "freq_only"], PropertyInfo(alias="MachineDetectionBeepProfile")
    ]
    """Selects which detectors must validate a beep.

    `both` requires the amplitude and frequency detectors to agree. `freq_only` uses
    the frequency detector alone, for beeps whose volume is too unsteady for the
    default profile. Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_confirmation: Annotated[
        bool, PropertyInfo(alias="MachineDetectionBeepSpectralConfirmation")
    ]
    """
    When enabled, a candidate beep must pass an additional spectral check before it
    is reported. Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_min_purity: Annotated[
        float, PropertyInfo(alias="MachineDetectionBeepSpectralMinPurity")
    ]
    """Minimum spectral purity, from 0 to 1, for a tone to be treated as a beep.

    Raising it rejects mixed tones such as ringback, which combines two frequencies.
    Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_reject_fax_cng: Annotated[
        bool, PropertyInfo(alias="MachineDetectionBeepSpectralRejectFaxCng")
    ]
    """When enabled, the fax CNG tone is rejected rather than reported as a beep.

    Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_window: Annotated[int, PropertyInfo(alias="MachineDetectionBeepSpectralWindow")]
    """Length of the spectral confirmation window, in milliseconds.

    Only used when MachineDetection is enabled.
    """

    machine_detection_prompt_end_timeout: Annotated[int, PropertyInfo(alias="MachineDetectionPromptEndTimeout")]
    """
    Silence duration threshold after a call screening prompt before ending prompt
    detection, in milliseconds. Used when `DetectionMode` is `PremiumCallScreening`.
    """

    machine_detection_silence_timeout: Annotated[int, PropertyInfo(alias="MachineDetectionSilenceTimeout")]
    """If initial silence duration is greater than this value, consider it a machine.

    Ignored when `premium` detection is used.
    """

    machine_detection_speech_end_threshold: Annotated[int, PropertyInfo(alias="MachineDetectionSpeechEndThreshold")]
    """
    Silence duration threshold after a greeting message or voice for it be
    considered human. Ignored when `premium` detection is used.
    """

    machine_detection_speech_threshold: Annotated[int, PropertyInfo(alias="MachineDetectionSpeechThreshold")]
    """Maximum threshold of a human greeting.

    If greeting longer than this value, considered machine. Ignored when `premium`
    detection is used.
    """

    machine_detection_timeout: Annotated[int, PropertyInfo(alias="MachineDetectionTimeout")]
    """Maximum timeout threshold in milliseconds for overall detection."""

    media_encryption: Annotated[Literal["disabled", "SRTP", "DTLS"], PropertyInfo(alias="MediaEncryption")]
    """Defines whether media should be encrypted on the call.

    When set to `SRTP`, the call will use Secure Real-time Transport Protocol for
    media encryption. When set to `DTLS`, the call will use DTLS for media
    encryption. Only supported for SIP destinations.
    """

    preferred_codecs: Annotated[str, PropertyInfo(alias="PreferredCodecs")]
    """The list of comma-separated codecs to be offered on a call."""

    record: Annotated[bool, PropertyInfo(alias="Record")]
    """Whether to record the entire participant's call leg. Defaults to `false`."""

    recording_channels: Annotated[Literal["mono", "dual"], PropertyInfo(alias="RecordingChannels")]
    """The number of channels in the final recording. Defaults to `mono`."""

    recording_redaction: Annotated[str, PropertyInfo(alias="RecordingRedaction")]
    """
    Silences spoken details of the given kinds in the recording: one or more of
    `pci` (card number, expiry date, security code), `pii` (personal details such as
    names, phone numbers, addresses and other identifying numbers) and `phi` (health
    details such as medications, doses and conditions), separated by commas, for
    example `pci,pii`. Redaction works on English speech only. Redacted recordings
    are charged at the Deepgram speech-to-text rate.
    """

    recording_status_callback: Annotated[str, PropertyInfo(alias="RecordingStatusCallback")]
    """The URL the recording callbacks will be sent to."""

    recording_status_callback_event: Annotated[str, PropertyInfo(alias="RecordingStatusCallbackEvent")]
    """
    The changes to the recording's state that should generate a call to
    `RecoridngStatusCallback`. Can be: `in-progress`, `completed` and `absent`.
    Separate multiple values with a space. Defaults to `completed`.
    """

    recording_status_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="RecordingStatusCallbackMethod")
    ]
    """HTTP request type used for `RecordingStatusCallback`. Defaults to `POST`."""

    recording_timeout: Annotated[int, PropertyInfo(alias="RecordingTimeout")]
    """
    The number of seconds that Telnyx will wait for the recording to be stopped if
    silence is detected. The timer only starts when the speech is detected. Please
    note that the transcription is used to detect silence and the related charge
    will be applied. The minimum value is 0. The default value is 0 (infinite)
    """

    recording_track: Annotated[Literal["inbound", "outbound", "both"], PropertyInfo(alias="RecordingTrack")]
    """The audio track to record for the call. The default is `both`."""

    send_digits: Annotated[str, PropertyInfo(alias="SendDigits")]
    """DTMF digits to send automatically after the called party answers, e.g.

    to reach an extension behind an IVR. Allowed characters: `0-9`, `A-D`, `w` (0.5s
    pause), `W` (1s pause), `*`, `#`. Maximum 64 characters.
    """

    send_recording_url: Annotated[bool, PropertyInfo(alias="SendRecordingUrl")]
    """Whether to send RecordingUrl in webhooks."""

    sip_auth_password: Annotated[str, PropertyInfo(alias="SipAuthPassword")]
    """The password to use for SIP authentication."""

    sip_auth_username: Annotated[str, PropertyInfo(alias="SipAuthUsername")]
    """The username to use for SIP authentication."""

    sip_region: Annotated[
        Literal["US", "Europe", "Canada", "Australia", "Middle East"], PropertyInfo(alias="SipRegion")
    ]
    """Defines the SIP region to be used for the call."""

    status_callback: Annotated[str, PropertyInfo(alias="StatusCallback")]
    """URL destination for Telnyx to send status callback events to for the call."""

    status_callback_event: Annotated[str, PropertyInfo(alias="StatusCallbackEvent")]
    """The call events for which Telnyx should send a webhook.

    Multiple events can be defined when separated by a space.
    """

    status_callback_method: Annotated[Literal["GET", "POST"], PropertyInfo(alias="StatusCallbackMethod")]
    """HTTP request type used for `StatusCallback`."""

    stream_auth_token: Annotated[str, PropertyInfo(alias="StreamAuthToken")]
    """An authentication token for the WebSocket server.

    It is sent as the `x-telnyx-streaming-auth-token` header of the WebSocket
    handshake and repeated as `connected.x-telnyx-streaming-auth-token` in the
    `connected` event. Maximum length is 4000 characters. Requires `StreamUrl`.
    """

    stream_bidirectional_codec: Annotated[
        Literal["PCMU", "PCMA", "G722", "OPUS", "AMR-WB", "L16"], PropertyInfo(alias="StreamBidirectionalCodec")
    ]
    """Indicates the codec for bidirectional streaming RTP payloads.

    Used only with `StreamBidirectionalMode=rtp`. Case sensitive. Requires
    `StreamUrl`.
    """

    stream_bidirectional_mode: Annotated[Literal["mp3", "rtp"], PropertyInfo(alias="StreamBidirectionalMode")]
    """Configures the method of bidirectional streaming: `mp3` or `rtp`.

    Requires `StreamUrl`.
    """

    stream_bidirectional_sampling_rate: Annotated[
        Literal[8000, 16000, 22050, 24000, 48000], PropertyInfo(alias="StreamBidirectionalSamplingRate")
    ]
    """Audio sampling rate for bidirectional streaming, in Hz. Requires `StreamUrl`."""

    stream_codec: Annotated[
        Literal["PCMU", "PCMA", "G722", "OPUS", "AMR-WB", "L16", "default"], PropertyInfo(alias="StreamCodec")
    ]
    """Specifies the codec to be used for the streamed audio.

    When set to `default` or when transcoding is not possible, the codec from the
    call will be used. Requires `StreamUrl`.
    """

    stream_establish_before_call_originate: Annotated[bool, PropertyInfo(alias="StreamEstablishBeforeCallOriginate")]
    """
    Establishes the WebSocket connection before the destination is dialed, so no
    audio is missed while the connection is set up. If the WebSocket connection
    can't be established, the call is not placed and the request fails with a `422`
    error. `StreamUrl` is required when this is `true`.
    """

    stream_track: Annotated[
        Literal["inbound_track", "outbound_track", "both_tracks"], PropertyInfo(alias="StreamTrack")
    ]
    """Specifies which track should be streamed. Requires `StreamUrl`."""

    stream_url: Annotated[str, PropertyInfo(alias="StreamUrl")]
    """
    The destination WebSocket address where the call's media stream is delivered,
    for example `wss://www.example.com/websocket`. When set, a media stream is
    started on the outbound call. Required when any other `Stream*` parameter is
    set. Can't be combined with `SuperviseCallSid`.
    """

    supervise_call_sid: Annotated[str, PropertyInfo(alias="SuperviseCallSid")]
    """The call control ID of the existing call to supervise.

    When provided, the created leg will be added to the specified call in
    supervising mode. Status callbacks and action callbacks will NOT be sent for the
    supervising leg.
    """

    supervising_role: Annotated[Literal["barge", "whisper", "monitor"], PropertyInfo(alias="SupervisingRole")]
    """The supervising role for the new leg.

    Determines the audio behavior: barge (hear both sides), whisper (only hear
    supervisor), monitor (hear both sides but supervisor muted). Default: barge
    """

    time_limit: Annotated[int, PropertyInfo(alias="TimeLimit")]
    """The maximum duration of the call in seconds.

    The minimum value is 30 and the maximum value is 14400 (4 hours). Default is
    14400 seconds.
    """

    timeout: Annotated[int, PropertyInfo(alias="Timeout")]
    """
    The number of seconds to wait for the called party to answer the call before the
    call is canceled. The minimum value is 5 and the maximum value is 120. Default
    is 30 seconds.
    """

    to: Annotated[str, PropertyInfo(alias="To")]
    """The phone number of the called party.

    Phone numbers are formatted with a `+` and country code.
    """

    trim: Annotated[Literal["trim-silence", "do-not-trim"], PropertyInfo(alias="Trim")]
    """Whether to trim any leading and trailing silence from the recording.

    Defaults to `trim-silence`.
    """

    url: Annotated[Optional[str], PropertyInfo(alias="Url")]

    url_method: Annotated[Literal["GET", "POST"], PropertyInfo(alias="UrlMethod")]
    """HTTP request type used for `Url`.

    The default value is inherited from TeXML Application setting.
    """


class BodyApplicationDefaultCustomHeader(TypedDict, total=False):
    name: Required[str]
    """The name of the custom header"""

    value: Required[str]
    """The value of the custom header"""


class BodyApplicationDefault(TypedDict, total=False):
    application_sid: Annotated[str, PropertyInfo(alias="ApplicationSid")]
    """
    The ID of the TeXML Application that will handle the call, for example
    `1293384261075731499`. The `ApplicationSid` name is kept for Twilio API
    compatibility, but the value is the numeric ID of one of your TeXML Applications
    (see the TeXML Applications API or the Mission Control Portal), not a Twilio
    `AP...` SID. If `Url` and `Texml` are omitted, Telnyx fetches instructions from
    the XML Request URL configured on this application.
    """

    async_amd: Annotated[bool, PropertyInfo(alias="AsyncAmd")]
    """Select whether to perform answering machine detection in the background.

    By default execution is blocked until Answering Machine Detection is completed.
    """

    async_amd_status_callback: Annotated[str, PropertyInfo(alias="AsyncAmdStatusCallback")]
    """URL destination for Telnyx to send AMD callback events to for the call."""

    async_amd_status_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="AsyncAmdStatusCallbackMethod")
    ]
    """HTTP request type used for `AsyncAmdStatusCallback`.

    The default value is inherited from TeXML Application setting.
    """

    caller_id: Annotated[str, PropertyInfo(alias="CallerId")]
    """
    To be used as the caller id name (SIP From Display Name) presented to the
    destination (`To` number). The string should have a maximum of 128 characters,
    containing only letters, numbers, spaces, and `-_~!.+` special characters. If
    ommited, the display name will be the same as the number in the `From` field.
    """

    cancel_playback_on_detect_message_end: Annotated[bool, PropertyInfo(alias="CancelPlaybackOnDetectMessageEnd")]
    """Whether to cancel ongoing playback on `greeting ended` detection.

    Defaults to `true`.
    """

    cancel_playback_on_machine_detection: Annotated[bool, PropertyInfo(alias="CancelPlaybackOnMachineDetection")]
    """Whether to cancel ongoing playback on `machine` detection. Defaults to `true`."""

    custom_headers: Annotated[Iterable[BodyApplicationDefaultCustomHeader], PropertyInfo(alias="CustomHeaders")]
    """Custom HTTP headers to be sent with the call.

    Each header should be an object with 'name' and 'value' properties.
    """

    deepfake_detection: Annotated[Literal["Enable"], PropertyInfo(alias="DeepfakeDetection")]
    """Enables Deepfake Detection on the dialed call.

    When enabled, audio from the remote party is analyzed to determine whether the
    voice is AI-generated. Results are delivered asynchronously via a callback.
    """

    deepfake_detection_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="DeepfakeDetectionCallbackMethod")
    ]
    """HTTP request type used for `DeepfakeDetectionCallbackUrl`."""

    deepfake_detection_callback_url: Annotated[str, PropertyInfo(alias="DeepfakeDetectionCallbackUrl")]
    """
    URL destination for Telnyx to send deepfake detection callback events to for the
    call.
    """

    detection_mode: Annotated[
        Literal["Premium", "Regular", "PremiumCallScreening"], PropertyInfo(alias="DetectionMode")
    ]
    """
    Allows you to choose between Regular, Premium, and PremiumCallScreening
    detections. See
    https://developers.telnyx.com/docs/voice/programmable-voice/answering-machine-detection
    """

    fallback_url: Annotated[str, PropertyInfo(alias="FallbackUrl")]
    """
    A failover URL for which Telnyx will retrieve the TeXML call instructions if the
    `Url` is not responding.
    """

    from_: Annotated[str, PropertyInfo(alias="From")]
    """The phone number of the party that initiated the call.

    Phone numbers are formatted with a `+` and country code.
    """

    machine_detection: Annotated[
        Literal["Enable", "Disable", "DetectMessageEnd"], PropertyInfo(alias="MachineDetection")
    ]
    """Enables Answering Machine Detection."""

    machine_detection_beep_max_frequency: Annotated[int, PropertyInfo(alias="MachineDetectionBeepMaxFrequency")]
    """Highest frequency, in Hz, that a tone can reach and still be treated as a beep.

    Only used when MachineDetection is enabled.
    """

    machine_detection_beep_min_frequency: Annotated[int, PropertyInfo(alias="MachineDetectionBeepMinFrequency")]
    """Lowest frequency, in Hz, that a tone must reach to be treated as a beep.

    Raising it above 480 excludes North American ringback (440 + 480 Hz), which can
    otherwise be reported as a beep when the `freq_only` profile is in use. Only
    used when MachineDetection is enabled.
    """

    machine_detection_beep_min_tone_duration: Annotated[int, PropertyInfo(alias="MachineDetectionBeepMinToneDuration")]
    """Shortest tone, in milliseconds, that can be treated as a beep.

    Raising it rejects brief tones such as call-progress blips. Only used when
    MachineDetection is enabled.
    """

    machine_detection_beep_profile: Annotated[
        Literal["both", "freq_only"], PropertyInfo(alias="MachineDetectionBeepProfile")
    ]
    """Selects which detectors must validate a beep.

    `both` requires the amplitude and frequency detectors to agree. `freq_only` uses
    the frequency detector alone, for beeps whose volume is too unsteady for the
    default profile. Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_confirmation: Annotated[
        bool, PropertyInfo(alias="MachineDetectionBeepSpectralConfirmation")
    ]
    """
    When enabled, a candidate beep must pass an additional spectral check before it
    is reported. Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_min_purity: Annotated[
        float, PropertyInfo(alias="MachineDetectionBeepSpectralMinPurity")
    ]
    """Minimum spectral purity, from 0 to 1, for a tone to be treated as a beep.

    Raising it rejects mixed tones such as ringback, which combines two frequencies.
    Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_reject_fax_cng: Annotated[
        bool, PropertyInfo(alias="MachineDetectionBeepSpectralRejectFaxCng")
    ]
    """When enabled, the fax CNG tone is rejected rather than reported as a beep.

    Only used when MachineDetection is enabled.
    """

    machine_detection_beep_spectral_window: Annotated[int, PropertyInfo(alias="MachineDetectionBeepSpectralWindow")]
    """Length of the spectral confirmation window, in milliseconds.

    Only used when MachineDetection is enabled.
    """

    machine_detection_prompt_end_timeout: Annotated[int, PropertyInfo(alias="MachineDetectionPromptEndTimeout")]
    """
    Silence duration threshold after a call screening prompt before ending prompt
    detection, in milliseconds. Used when `DetectionMode` is `PremiumCallScreening`.
    """

    machine_detection_silence_timeout: Annotated[int, PropertyInfo(alias="MachineDetectionSilenceTimeout")]
    """If initial silence duration is greater than this value, consider it a machine.

    Ignored when `premium` detection is used.
    """

    machine_detection_speech_end_threshold: Annotated[int, PropertyInfo(alias="MachineDetectionSpeechEndThreshold")]
    """
    Silence duration threshold after a greeting message or voice for it be
    considered human. Ignored when `premium` detection is used.
    """

    machine_detection_speech_threshold: Annotated[int, PropertyInfo(alias="MachineDetectionSpeechThreshold")]
    """Maximum threshold of a human greeting.

    If greeting longer than this value, considered machine. Ignored when `premium`
    detection is used.
    """

    machine_detection_timeout: Annotated[int, PropertyInfo(alias="MachineDetectionTimeout")]
    """Maximum timeout threshold in milliseconds for overall detection."""

    media_encryption: Annotated[Literal["disabled", "SRTP", "DTLS"], PropertyInfo(alias="MediaEncryption")]
    """Defines whether media should be encrypted on the call.

    When set to `SRTP`, the call will use Secure Real-time Transport Protocol for
    media encryption. When set to `DTLS`, the call will use DTLS for media
    encryption. Only supported for SIP destinations.
    """

    preferred_codecs: Annotated[str, PropertyInfo(alias="PreferredCodecs")]
    """The list of comma-separated codecs to be offered on a call."""

    record: Annotated[bool, PropertyInfo(alias="Record")]
    """Whether to record the entire participant's call leg. Defaults to `false`."""

    recording_channels: Annotated[Literal["mono", "dual"], PropertyInfo(alias="RecordingChannels")]
    """The number of channels in the final recording. Defaults to `mono`."""

    recording_redaction: Annotated[str, PropertyInfo(alias="RecordingRedaction")]
    """
    Silences spoken details of the given kinds in the recording: one or more of
    `pci` (card number, expiry date, security code), `pii` (personal details such as
    names, phone numbers, addresses and other identifying numbers) and `phi` (health
    details such as medications, doses and conditions), separated by commas, for
    example `pci,pii`. Redaction works on English speech only. Redacted recordings
    are charged at the Deepgram speech-to-text rate.
    """

    recording_status_callback: Annotated[str, PropertyInfo(alias="RecordingStatusCallback")]
    """The URL the recording callbacks will be sent to."""

    recording_status_callback_event: Annotated[str, PropertyInfo(alias="RecordingStatusCallbackEvent")]
    """
    The changes to the recording's state that should generate a call to
    `RecoridngStatusCallback`. Can be: `in-progress`, `completed` and `absent`.
    Separate multiple values with a space. Defaults to `completed`.
    """

    recording_status_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="RecordingStatusCallbackMethod")
    ]
    """HTTP request type used for `RecordingStatusCallback`. Defaults to `POST`."""

    recording_timeout: Annotated[int, PropertyInfo(alias="RecordingTimeout")]
    """
    The number of seconds that Telnyx will wait for the recording to be stopped if
    silence is detected. The timer only starts when the speech is detected. Please
    note that the transcription is used to detect silence and the related charge
    will be applied. The minimum value is 0. The default value is 0 (infinite)
    """

    recording_track: Annotated[Literal["inbound", "outbound", "both"], PropertyInfo(alias="RecordingTrack")]
    """The audio track to record for the call. The default is `both`."""

    send_digits: Annotated[str, PropertyInfo(alias="SendDigits")]
    """DTMF digits to send automatically after the called party answers, e.g.

    to reach an extension behind an IVR. Allowed characters: `0-9`, `A-D`, `w` (0.5s
    pause), `W` (1s pause), `*`, `#`. Maximum 64 characters.
    """

    send_recording_url: Annotated[bool, PropertyInfo(alias="SendRecordingUrl")]
    """Whether to send RecordingUrl in webhooks."""

    sip_auth_password: Annotated[str, PropertyInfo(alias="SipAuthPassword")]
    """The password to use for SIP authentication."""

    sip_auth_username: Annotated[str, PropertyInfo(alias="SipAuthUsername")]
    """The username to use for SIP authentication."""

    sip_region: Annotated[
        Literal["US", "Europe", "Canada", "Australia", "Middle East"], PropertyInfo(alias="SipRegion")
    ]
    """Defines the SIP region to be used for the call."""

    status_callback: Annotated[str, PropertyInfo(alias="StatusCallback")]
    """URL destination for Telnyx to send status callback events to for the call."""

    status_callback_event: Annotated[str, PropertyInfo(alias="StatusCallbackEvent")]
    """The call events for which Telnyx should send a webhook.

    Multiple events can be defined when separated by a space.
    """

    status_callback_method: Annotated[Literal["GET", "POST"], PropertyInfo(alias="StatusCallbackMethod")]
    """HTTP request type used for `StatusCallback`."""

    stream_auth_token: Annotated[str, PropertyInfo(alias="StreamAuthToken")]
    """An authentication token for the WebSocket server.

    It is sent as the `x-telnyx-streaming-auth-token` header of the WebSocket
    handshake and repeated as `connected.x-telnyx-streaming-auth-token` in the
    `connected` event. Maximum length is 4000 characters. Requires `StreamUrl`.
    """

    stream_bidirectional_codec: Annotated[
        Literal["PCMU", "PCMA", "G722", "OPUS", "AMR-WB", "L16"], PropertyInfo(alias="StreamBidirectionalCodec")
    ]
    """Indicates the codec for bidirectional streaming RTP payloads.

    Used only with `StreamBidirectionalMode=rtp`. Case sensitive. Requires
    `StreamUrl`.
    """

    stream_bidirectional_mode: Annotated[Literal["mp3", "rtp"], PropertyInfo(alias="StreamBidirectionalMode")]
    """Configures the method of bidirectional streaming: `mp3` or `rtp`.

    Requires `StreamUrl`.
    """

    stream_bidirectional_sampling_rate: Annotated[
        Literal[8000, 16000, 22050, 24000, 48000], PropertyInfo(alias="StreamBidirectionalSamplingRate")
    ]
    """Audio sampling rate for bidirectional streaming, in Hz. Requires `StreamUrl`."""

    stream_codec: Annotated[
        Literal["PCMU", "PCMA", "G722", "OPUS", "AMR-WB", "L16", "default"], PropertyInfo(alias="StreamCodec")
    ]
    """Specifies the codec to be used for the streamed audio.

    When set to `default` or when transcoding is not possible, the codec from the
    call will be used. Requires `StreamUrl`.
    """

    stream_establish_before_call_originate: Annotated[bool, PropertyInfo(alias="StreamEstablishBeforeCallOriginate")]
    """
    Establishes the WebSocket connection before the destination is dialed, so no
    audio is missed while the connection is set up. If the WebSocket connection
    can't be established, the call is not placed and the request fails with a `422`
    error. `StreamUrl` is required when this is `true`.
    """

    stream_track: Annotated[
        Literal["inbound_track", "outbound_track", "both_tracks"], PropertyInfo(alias="StreamTrack")
    ]
    """Specifies which track should be streamed. Requires `StreamUrl`."""

    stream_url: Annotated[str, PropertyInfo(alias="StreamUrl")]
    """
    The destination WebSocket address where the call's media stream is delivered,
    for example `wss://www.example.com/websocket`. When set, a media stream is
    started on the outbound call. Required when any other `Stream*` parameter is
    set. Can't be combined with `SuperviseCallSid`.
    """

    supervise_call_sid: Annotated[str, PropertyInfo(alias="SuperviseCallSid")]
    """The call control ID of the existing call to supervise.

    When provided, the created leg will be added to the specified call in
    supervising mode. Status callbacks and action callbacks will NOT be sent for the
    supervising leg.
    """

    supervising_role: Annotated[Literal["barge", "whisper", "monitor"], PropertyInfo(alias="SupervisingRole")]
    """The supervising role for the new leg.

    Determines the audio behavior: barge (hear both sides), whisper (only hear
    supervisor), monitor (hear both sides but supervisor muted). Default: barge
    """

    texml: Annotated[Optional[str], PropertyInfo(alias="Texml")]

    time_limit: Annotated[int, PropertyInfo(alias="TimeLimit")]
    """The maximum duration of the call in seconds.

    The minimum value is 30 and the maximum value is 14400 (4 hours). Default is
    14400 seconds.
    """

    timeout: Annotated[int, PropertyInfo(alias="Timeout")]
    """
    The number of seconds to wait for the called party to answer the call before the
    call is canceled. The minimum value is 5 and the maximum value is 120. Default
    is 30 seconds.
    """

    to: Annotated[str, PropertyInfo(alias="To")]
    """The phone number of the called party.

    Phone numbers are formatted with a `+` and country code.
    """

    trim: Annotated[Literal["trim-silence", "do-not-trim"], PropertyInfo(alias="Trim")]
    """Whether to trim any leading and trailing silence from the recording.

    Defaults to `trim-silence`.
    """

    url: Annotated[Optional[str], PropertyInfo(alias="Url")]

    url_method: Annotated[Literal["GET", "POST"], PropertyInfo(alias="UrlMethod")]
    """HTTP request type used for `Url`.

    The default value is inherited from TeXML Application setting.
    """


Body: TypeAlias = Union[BodyWithURL, BodyWithTeXml, BodyApplicationDefault]
