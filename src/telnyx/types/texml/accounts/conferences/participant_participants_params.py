# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, Annotated, TypedDict

from ....._utils import PropertyInfo

__all__ = ["ParticipantParticipantsParams", "CustomHeader"]


class ParticipantParticipantsParams(TypedDict, total=False):
    account_sid: Required[str]

    amd_status_callback: Annotated[str, PropertyInfo(alias="AmdStatusCallback")]
    """The URL the result of answering machine detection will be sent to."""

    amd_status_callback_method: Annotated[Literal["GET", "POST"], PropertyInfo(alias="AmdStatusCallbackMethod")]
    """HTTP request type used for `AmdStatusCallback`. Defaults to `POST`."""

    application_sid: Annotated[str, PropertyInfo(alias="ApplicationSid")]
    """The SID of the TeXML application that will handle the new participant's call.

    Required unless joining an existing conference by its ConferenceSid.
    """

    beep: Annotated[Literal["true", "false", "onEnter", "onExit"], PropertyInfo(alias="Beep")]
    """
    Whether to play a notification beep to the conference when the participant
    enters and exits.
    """

    caller_id: Annotated[str, PropertyInfo(alias="CallerId")]
    """
    To be used as the caller id name (SIP From Display Name) presented to the
    destination (`To` number). The string should have a maximum of 128 characters,
    containing only letters, numbers, spaces, and `-_~!.+` special characters. If
    ommited, the display name will be the same as the number in the `From` field.
    """

    call_sid_to_coach: Annotated[str, PropertyInfo(alias="CallSidToCoach")]
    """The SID of the participant who is being coached.

    The participant being coached is the only participant who can hear the
    participant who is coaching.
    """

    cancel_playback_on_detect_message_end: Annotated[bool, PropertyInfo(alias="CancelPlaybackOnDetectMessageEnd")]
    """Whether to cancel ongoing playback on `greeting ended` detection.

    Defaults to `true`.
    """

    cancel_playback_on_machine_detection: Annotated[bool, PropertyInfo(alias="CancelPlaybackOnMachineDetection")]
    """Whether to cancel ongoing playback on `machine` detection. Defaults to `true`."""

    coaching: Annotated[bool, PropertyInfo(alias="Coaching")]
    """Whether the participant is coaching another call.

    When `true`, `CallSidToCoach` has to be given.
    """

    conference_record: Annotated[
        Literal["true", "false", "record-from-start", "do-not-record"], PropertyInfo(alias="ConferenceRecord")
    ]
    """Whether to record the conference the participant is joining.

    Defualts to `do-not-record`. The boolean values `true` and `false` are
    synonymous with `record-from-start` and `do-not-record` respectively.
    """

    conference_recording_redaction: Annotated[str, PropertyInfo(alias="ConferenceRecordingRedaction")]
    """
    Silences spoken details of the given kinds in the recording: one or more of
    `pci` (card number, expiry date, security code), `pii` (personal details such as
    names, phone numbers, addresses and other identifying numbers) and `phi` (health
    details such as medications, doses and conditions), separated by commas, for
    example `pci,pii`. Redaction works on English speech only. Redacted recordings
    are charged at the Deepgram speech-to-text rate.
    """

    conference_recording_status_callback: Annotated[str, PropertyInfo(alias="ConferenceRecordingStatusCallback")]
    """The URL the conference recording callbacks will be sent to."""

    conference_recording_status_callback_event: Annotated[
        str, PropertyInfo(alias="ConferenceRecordingStatusCallbackEvent")
    ]
    """
    The changes to the conference recording's state that should generate a call to
    `RecoridngStatusCallback`. Can be: `in-progress`, `completed` and `absent`.
    Separate multiple values with a space. Defaults to `completed`. `failed` and
    `absent` are synonymous.
    """

    conference_recording_status_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="ConferenceRecordingStatusCallbackMethod")
    ]
    """HTTP request type used for `ConferenceRecordingStatusCallback`.

    Defaults to `POST`.
    """

    conference_recording_timeout: Annotated[int, PropertyInfo(alias="ConferenceRecordingTimeout")]
    """
    The number of seconds that Telnyx will wait for the recording to be stopped if
    silence is detected. The timer only starts when the speech is detected. Please
    note that the transcription is used to detect silence and the related charge
    will be applied. The minimum value is 0. The default value is 0 (infinite)
    """

    conference_status_callback: Annotated[str, PropertyInfo(alias="ConferenceStatusCallback")]
    """The URL the conference callbacks will be sent to."""

    conference_status_callback_event: Annotated[str, PropertyInfo(alias="ConferenceStatusCallbackEvent")]
    """
    The changes to the conference's state that should generate a call to
    `ConferenceStatusCallback`. Can be: `start`, `end`, `join` and `leave`. Separate
    multiple values with a space. By default no callbacks are sent.
    """

    conference_status_callback_method: Annotated[
        Literal["GET", "POST"], PropertyInfo(alias="ConferenceStatusCallbackMethod")
    ]
    """HTTP request type used for `ConferenceStatusCallback`. Defaults to `POST`."""

    conference_trim: Annotated[Literal["trim-silence", "do-not-trim"], PropertyInfo(alias="ConferenceTrim")]
    """Whether to trim any leading and trailing silence from the conference recording.

    Defaults to `trim-silence`.
    """

    custom_headers: Annotated[Iterable[CustomHeader], PropertyInfo(alias="CustomHeaders")]
    """Custom HTTP headers to be sent with the call.

    Each header should be an object with 'name' and 'value' properties.
    """

    early_media: Annotated[bool, PropertyInfo(alias="EarlyMedia")]
    """
    Whether participant shall be bridged to conference before the participant
    answers (from early media if available). Defaults to `false`.
    """

    end_conference_on_exit: Annotated[bool, PropertyInfo(alias="EndConferenceOnExit")]
    """Whether to end the conference when the participant leaves. Defaults to `false`."""

    from_: Annotated[str, PropertyInfo(alias="From")]
    """The phone number of the party that initiated the call.

    Phone numbers are formatted with a `+` and country code.
    """

    label: Annotated[str, PropertyInfo(alias="Label")]
    """A unique label for the participant that will be added to the conference.

    The label can be used to reference the participant for updates via the TeXML
    REST API.
    """

    machine_detection: Annotated[Literal["Enable", "DetectMessageEnd"], PropertyInfo(alias="MachineDetection")]
    """Whether to detect if a human or an answering machine picked up the call.

    Use `Enable` if you would like to ne notified as soon as the called party is
    identified. Use `DetectMessageEnd`, if you would like to leave a message on an
    answering machine.
    """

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
    """
    How long answering machine detection should go on for before sending an
    `Unknown` result. Given in milliseconds.
    """

    max_participants: Annotated[int, PropertyInfo(alias="MaxParticipants")]
    """The maximum number of participants in the conference.

    Can be a positive integer from 2 to 800. The default value is 250.
    """

    muted: Annotated[bool, PropertyInfo(alias="Muted")]
    """Whether the participant should be muted."""

    preferred_codecs: Annotated[str, PropertyInfo(alias="PreferredCodecs")]
    """The list of comma-separated codecs to be offered on a call."""

    record: Annotated[bool, PropertyInfo(alias="Record")]
    """Whether to record the entire participant's call leg. Defaults to `false`."""

    recording_channels: Annotated[Literal["mono", "dual"], PropertyInfo(alias="RecordingChannels")]
    """The number of channels in the final recording. Defaults to `mono`."""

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

    recording_track: Annotated[Literal["inbound", "outbound", "both"], PropertyInfo(alias="RecordingTrack")]
    """The audio track to record for the call. The default is `both`."""

    sip_auth_password: Annotated[str, PropertyInfo(alias="SipAuthPassword")]
    """The password to use for SIP authentication."""

    sip_auth_username: Annotated[str, PropertyInfo(alias="SipAuthUsername")]
    """The username to use for SIP authentication."""

    start_conference_on_enter: Annotated[bool, PropertyInfo(alias="StartConferenceOnEnter")]
    """Whether to start the conference when the participant enters.

    Defaults to `true`.
    """

    status_callback: Annotated[str, PropertyInfo(alias="StatusCallback")]
    """URL destination for Telnyx to send status callback events to for the call."""

    status_callback_event: Annotated[str, PropertyInfo(alias="StatusCallbackEvent")]
    """The changes to the call's state that should generate a call to `StatusCallback`.

    Can be: `initiated`, `ringing`, `answered`, and `completed`. Separate multiple
    values with a space. The default value is `completed`.
    """

    status_callback_method: Annotated[Literal["GET", "POST"], PropertyInfo(alias="StatusCallbackMethod")]
    """HTTP request type used for `StatusCallback`."""

    time_limit: Annotated[int, PropertyInfo(alias="TimeLimit")]
    """The maximum duration of the call in seconds."""

    timeout_seconds: Annotated[int, PropertyInfo(alias="Timeout")]
    """
    The number of seconds that we should allow the phone to ring before assuming
    there is no answer. Can be an integer between 5 and 120, inclusive. The default
    value is 30.
    """

    to: Annotated[str, PropertyInfo(alias="To")]
    """The phone number of the called party.

    Phone numbers are formatted with a `+` and country code.
    """

    trim: Annotated[Literal["trim-silence", "do-not-trim"], PropertyInfo(alias="Trim")]
    """Whether to trim any leading and trailing silence from the recording.

    Defaults to `trim-silence`.
    """

    wait_url: Annotated[str, PropertyInfo(alias="WaitUrl")]
    """
    The URL to call for an audio file to play while the participant is waiting for
    the conference to start.
    """


class CustomHeader(TypedDict, total=False):
    name: Required[str]
    """The name of the custom header"""

    value: Required[str]
    """The value of the custom header"""
