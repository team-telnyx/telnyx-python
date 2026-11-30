# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal

import httpx

from ....._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ....._utils import path_template, maybe_transform, async_maybe_transform
from ....._compat import cached_property
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....._base_client import make_request_options
from .....types.texml.accounts.conferences import participant_update_params, participant_participants_params
from .....types.texml.accounts.conferences.participant_resource import ParticipantResource
from .....types.texml.accounts.conferences.participant_participants_response import ParticipantParticipantsResponse
from .....types.texml.accounts.conferences.participant_retrieve_participants_response import (
    ParticipantRetrieveParticipantsResponse,
)

__all__ = ["ParticipantsResource", "AsyncParticipantsResource"]


class ParticipantsResource(SyncAPIResource):
    """TeXML REST Commands"""

    @cached_property
    def with_raw_response(self) -> ParticipantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return ParticipantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ParticipantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return ParticipantsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        call_sid_or_participant_label: str,
        *,
        account_sid: str,
        conference_sid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantResource:
        """
        Returns a single conference participant resource by call SID or participant
        label.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        if not call_sid_or_participant_label:
            raise ValueError(
                f"Expected a non-empty value for `call_sid_or_participant_label` but received {call_sid_or_participant_label!r}"
            )
        return self._get(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants/{call_sid_or_participant_label}",
                account_sid=account_sid,
                conference_sid=conference_sid,
                call_sid_or_participant_label=call_sid_or_participant_label,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantResource,
        )

    def update(
        self,
        call_sid_or_participant_label: str,
        *,
        account_sid: str,
        conference_sid: str,
        announce_method: Literal["GET", "POST"] | Omit = omit,
        announce_url: str | Omit = omit,
        beep_on_exit: bool | Omit = omit,
        call_sid_to_coach: str | Omit = omit,
        coaching: bool | Omit = omit,
        end_conference_on_exit: bool | Omit = omit,
        hold: bool | Omit = omit,
        hold_method: Literal["GET", "POST"] | Omit = omit,
        hold_url: str | Omit = omit,
        muted: bool | Omit = omit,
        wait_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantResource:
        """
        Updates the specified conference participant, for example muting or holding
        them, and returns the updated participant.

        Args:
          announce_method: The HTTP method used to call the `AnnounceUrl`. Defaults to `POST`.

          announce_url: The URL to call to announce something to the participant. The URL may return an
              MP3 fileo a WAV file, or a TwiML document that contains `<Play>`, `<Say>`,
              `<Pause>`, or `<Redirect>` verbs.

          beep_on_exit: Whether to play a notification beep to the conference when the participant
              exits.

          call_sid_to_coach: The SID of the participant who is being coached. The participant being coached
              is the only participant who can hear the participant who is coaching.

          coaching: Whether the participant is coaching another call. When `true`, `CallSidToCoach`
              has to be given.

          end_conference_on_exit: Whether to end the conference when the participant leaves.

          hold: Whether the participant should be on hold.

          hold_method: The HTTP method to use when calling the `HoldUrl`.

          hold_url: The URL to be called using the `HoldMethod` for music that plays when the
              participant is on hold. The URL may return an MP3 file, a WAV file, or a TwiML
              document that contains `<Play>`, `<Say>`, `<Pause>`, or `<Redirect>` verbs.

          muted: Whether the participant should be muted.

          wait_url: The URL to call for an audio file to play while the participant is waiting for
              the conference to start.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        if not call_sid_or_participant_label:
            raise ValueError(
                f"Expected a non-empty value for `call_sid_or_participant_label` but received {call_sid_or_participant_label!r}"
            )
        return self._post(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants/{call_sid_or_participant_label}",
                account_sid=account_sid,
                conference_sid=conference_sid,
                call_sid_or_participant_label=call_sid_or_participant_label,
            ),
            body=maybe_transform(
                {
                    "announce_method": announce_method,
                    "announce_url": announce_url,
                    "beep_on_exit": beep_on_exit,
                    "call_sid_to_coach": call_sid_to_coach,
                    "coaching": coaching,
                    "end_conference_on_exit": end_conference_on_exit,
                    "hold": hold,
                    "hold_method": hold_method,
                    "hold_url": hold_url,
                    "muted": muted,
                    "wait_url": wait_url,
                },
                participant_update_params.ParticipantUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantResource,
        )

    def delete(
        self,
        call_sid_or_participant_label: str,
        *,
        account_sid: str,
        conference_sid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes the specified participant from the conference, ending their leg of the
        call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        if not call_sid_or_participant_label:
            raise ValueError(
                f"Expected a non-empty value for `call_sid_or_participant_label` but received {call_sid_or_participant_label!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants/{call_sid_or_participant_label}",
                account_sid=account_sid,
                conference_sid=conference_sid,
                call_sid_or_participant_label=call_sid_or_participant_label,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def participants(
        self,
        conference_sid: str,
        *,
        account_sid: str,
        amd_status_callback: str | Omit = omit,
        amd_status_callback_method: Literal["GET", "POST"] | Omit = omit,
        application_sid: str | Omit = omit,
        beep: Literal["true", "false", "onEnter", "onExit"] | Omit = omit,
        caller_id: str | Omit = omit,
        call_sid_to_coach: str | Omit = omit,
        cancel_playback_on_detect_message_end: bool | Omit = omit,
        cancel_playback_on_machine_detection: bool | Omit = omit,
        coaching: bool | Omit = omit,
        conference_record: Literal["true", "false", "record-from-start", "do-not-record"] | Omit = omit,
        conference_recording_redaction: str | Omit = omit,
        conference_recording_status_callback: str | Omit = omit,
        conference_recording_status_callback_event: str | Omit = omit,
        conference_recording_status_callback_method: Literal["GET", "POST"] | Omit = omit,
        conference_recording_timeout: int | Omit = omit,
        conference_status_callback: str | Omit = omit,
        conference_status_callback_event: str | Omit = omit,
        conference_status_callback_method: Literal["GET", "POST"] | Omit = omit,
        conference_trim: Literal["trim-silence", "do-not-trim"] | Omit = omit,
        custom_headers: Iterable[participant_participants_params.CustomHeader] | Omit = omit,
        early_media: bool | Omit = omit,
        end_conference_on_exit: bool | Omit = omit,
        from_: str | Omit = omit,
        label: str | Omit = omit,
        machine_detection: Literal["Enable", "DetectMessageEnd"] | Omit = omit,
        machine_detection_beep_max_frequency: int | Omit = omit,
        machine_detection_beep_min_frequency: int | Omit = omit,
        machine_detection_beep_min_tone_duration: int | Omit = omit,
        machine_detection_beep_profile: Literal["both", "freq_only"] | Omit = omit,
        machine_detection_beep_spectral_confirmation: bool | Omit = omit,
        machine_detection_beep_spectral_min_purity: float | Omit = omit,
        machine_detection_beep_spectral_reject_fax_cng: bool | Omit = omit,
        machine_detection_beep_spectral_window: int | Omit = omit,
        machine_detection_silence_timeout: int | Omit = omit,
        machine_detection_speech_end_threshold: int | Omit = omit,
        machine_detection_speech_threshold: int | Omit = omit,
        machine_detection_timeout: int | Omit = omit,
        max_participants: int | Omit = omit,
        muted: bool | Omit = omit,
        preferred_codecs: str | Omit = omit,
        record: bool | Omit = omit,
        recording_channels: Literal["mono", "dual"] | Omit = omit,
        recording_status_callback: str | Omit = omit,
        recording_status_callback_event: str | Omit = omit,
        recording_status_callback_method: Literal["GET", "POST"] | Omit = omit,
        recording_track: Literal["inbound", "outbound", "both"] | Omit = omit,
        sip_auth_password: str | Omit = omit,
        sip_auth_username: str | Omit = omit,
        start_conference_on_enter: bool | Omit = omit,
        status_callback: str | Omit = omit,
        status_callback_event: str | Omit = omit,
        status_callback_method: Literal["GET", "POST"] | Omit = omit,
        time_limit: int | Omit = omit,
        timeout_seconds: int | Omit = omit,
        to: str | Omit = omit,
        trim: Literal["trim-silence", "do-not-trim"] | Omit = omit,
        wait_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantParticipantsResponse:
        """
        Dials a new participant into the specified conference and returns the created
        participant resource.

        Args:
          amd_status_callback: The URL the result of answering machine detection will be sent to.

          amd_status_callback_method: HTTP request type used for `AmdStatusCallback`. Defaults to `POST`.

          application_sid: The SID of the TeXML application that will handle the new participant's call.
              Required unless joining an existing conference by its ConferenceSid.

          beep: Whether to play a notification beep to the conference when the participant
              enters and exits.

          caller_id: To be used as the caller id name (SIP From Display Name) presented to the
              destination (`To` number). The string should have a maximum of 128 characters,
              containing only letters, numbers, spaces, and `-_~!.+` special characters. If
              ommited, the display name will be the same as the number in the `From` field.

          call_sid_to_coach: The SID of the participant who is being coached. The participant being coached
              is the only participant who can hear the participant who is coaching.

          cancel_playback_on_detect_message_end: Whether to cancel ongoing playback on `greeting ended` detection. Defaults to
              `true`.

          cancel_playback_on_machine_detection: Whether to cancel ongoing playback on `machine` detection. Defaults to `true`.

          coaching: Whether the participant is coaching another call. When `true`, `CallSidToCoach`
              has to be given.

          conference_record: Whether to record the conference the participant is joining. Defualts to
              `do-not-record`. The boolean values `true` and `false` are synonymous with
              `record-from-start` and `do-not-record` respectively.

          conference_recording_redaction: Silences spoken details of the given kinds in the recording: one or more of
              `pci` (card number, expiry date, security code), `pii` (personal details such as
              names, phone numbers, addresses and other identifying numbers) and `phi` (health
              details such as medications, doses and conditions), separated by commas, for
              example `pci,pii`. Redaction works on English speech only. Redacted recordings
              are charged at the Deepgram speech-to-text rate.

          conference_recording_status_callback: The URL the conference recording callbacks will be sent to.

          conference_recording_status_callback_event: The changes to the conference recording's state that should generate a call to
              `RecoridngStatusCallback`. Can be: `in-progress`, `completed` and `absent`.
              Separate multiple values with a space. Defaults to `completed`. `failed` and
              `absent` are synonymous.

          conference_recording_status_callback_method: HTTP request type used for `ConferenceRecordingStatusCallback`. Defaults to
              `POST`.

          conference_recording_timeout: The number of seconds that Telnyx will wait for the recording to be stopped if
              silence is detected. The timer only starts when the speech is detected. Please
              note that the transcription is used to detect silence and the related charge
              will be applied. The minimum value is 0. The default value is 0 (infinite)

          conference_status_callback: The URL the conference callbacks will be sent to.

          conference_status_callback_event: The changes to the conference's state that should generate a call to
              `ConferenceStatusCallback`. Can be: `start`, `end`, `join` and `leave`. Separate
              multiple values with a space. By default no callbacks are sent.

          conference_status_callback_method: HTTP request type used for `ConferenceStatusCallback`. Defaults to `POST`.

          conference_trim: Whether to trim any leading and trailing silence from the conference recording.
              Defaults to `trim-silence`.

          custom_headers: Custom HTTP headers to be sent with the call. Each header should be an object
              with 'name' and 'value' properties.

          early_media: Whether participant shall be bridged to conference before the participant
              answers (from early media if available). Defaults to `false`.

          end_conference_on_exit: Whether to end the conference when the participant leaves. Defaults to `false`.

          from_: The phone number of the party that initiated the call. Phone numbers are
              formatted with a `+` and country code.

          label: A unique label for the participant that will be added to the conference. The
              label can be used to reference the participant for updates via the TeXML REST
              API.

          machine_detection: Whether to detect if a human or an answering machine picked up the call. Use
              `Enable` if you would like to ne notified as soon as the called party is
              identified. Use `DetectMessageEnd`, if you would like to leave a message on an
              answering machine.

          machine_detection_beep_max_frequency: Highest frequency, in Hz, that a tone can reach and still be treated as a beep.
              Only used when MachineDetection is enabled.

          machine_detection_beep_min_frequency: Lowest frequency, in Hz, that a tone must reach to be treated as a beep. Raising
              it above 480 excludes North American ringback (440 + 480 Hz), which can
              otherwise be reported as a beep when the `freq_only` profile is in use. Only
              used when MachineDetection is enabled.

          machine_detection_beep_min_tone_duration: Shortest tone, in milliseconds, that can be treated as a beep. Raising it
              rejects brief tones such as call-progress blips. Only used when MachineDetection
              is enabled.

          machine_detection_beep_profile: Selects which detectors must validate a beep. `both` requires the amplitude and
              frequency detectors to agree. `freq_only` uses the frequency detector alone, for
              beeps whose volume is too unsteady for the default profile. Only used when
              MachineDetection is enabled.

          machine_detection_beep_spectral_confirmation: When enabled, a candidate beep must pass an additional spectral check before it
              is reported. Only used when MachineDetection is enabled.

          machine_detection_beep_spectral_min_purity: Minimum spectral purity, from 0 to 1, for a tone to be treated as a beep.
              Raising it rejects mixed tones such as ringback, which combines two frequencies.
              Only used when MachineDetection is enabled.

          machine_detection_beep_spectral_reject_fax_cng: When enabled, the fax CNG tone is rejected rather than reported as a beep. Only
              used when MachineDetection is enabled.

          machine_detection_beep_spectral_window: Length of the spectral confirmation window, in milliseconds. Only used when
              MachineDetection is enabled.

          machine_detection_silence_timeout: If initial silence duration is greater than this value, consider it a machine.
              Ignored when `premium` detection is used.

          machine_detection_speech_end_threshold: Silence duration threshold after a greeting message or voice for it be
              considered human. Ignored when `premium` detection is used.

          machine_detection_speech_threshold: Maximum threshold of a human greeting. If greeting longer than this value,
              considered machine. Ignored when `premium` detection is used.

          machine_detection_timeout: How long answering machine detection should go on for before sending an
              `Unknown` result. Given in milliseconds.

          max_participants: The maximum number of participants in the conference. Can be a positive integer
              from 2 to 800. The default value is 250.

          muted: Whether the participant should be muted.

          preferred_codecs: The list of comma-separated codecs to be offered on a call.

          record: Whether to record the entire participant's call leg. Defaults to `false`.

          recording_channels: The number of channels in the final recording. Defaults to `mono`.

          recording_status_callback: The URL the recording callbacks will be sent to.

          recording_status_callback_event: The changes to the recording's state that should generate a call to
              `RecoridngStatusCallback`. Can be: `in-progress`, `completed` and `absent`.
              Separate multiple values with a space. Defaults to `completed`.

          recording_status_callback_method: HTTP request type used for `RecordingStatusCallback`. Defaults to `POST`.

          recording_track: The audio track to record for the call. The default is `both`.

          sip_auth_password: The password to use for SIP authentication.

          sip_auth_username: The username to use for SIP authentication.

          start_conference_on_enter: Whether to start the conference when the participant enters. Defaults to `true`.

          status_callback: URL destination for Telnyx to send status callback events to for the call.

          status_callback_event: The changes to the call's state that should generate a call to `StatusCallback`.
              Can be: `initiated`, `ringing`, `answered`, and `completed`. Separate multiple
              values with a space. The default value is `completed`.

          status_callback_method: HTTP request type used for `StatusCallback`.

          time_limit: The maximum duration of the call in seconds.

          timeout_seconds: The number of seconds that we should allow the phone to ring before assuming
              there is no answer. Can be an integer between 5 and 120, inclusive. The default
              value is 30.

          to: The phone number of the called party. Phone numbers are formatted with a `+` and
              country code.

          trim: Whether to trim any leading and trailing silence from the recording. Defaults to
              `trim-silence`.

          wait_url: The URL to call for an audio file to play while the participant is waiting for
              the conference to start.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        return self._post(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants",
                account_sid=account_sid,
                conference_sid=conference_sid,
            ),
            body=maybe_transform(
                {
                    "amd_status_callback": amd_status_callback,
                    "amd_status_callback_method": amd_status_callback_method,
                    "application_sid": application_sid,
                    "beep": beep,
                    "caller_id": caller_id,
                    "call_sid_to_coach": call_sid_to_coach,
                    "cancel_playback_on_detect_message_end": cancel_playback_on_detect_message_end,
                    "cancel_playback_on_machine_detection": cancel_playback_on_machine_detection,
                    "coaching": coaching,
                    "conference_record": conference_record,
                    "conference_recording_redaction": conference_recording_redaction,
                    "conference_recording_status_callback": conference_recording_status_callback,
                    "conference_recording_status_callback_event": conference_recording_status_callback_event,
                    "conference_recording_status_callback_method": conference_recording_status_callback_method,
                    "conference_recording_timeout": conference_recording_timeout,
                    "conference_status_callback": conference_status_callback,
                    "conference_status_callback_event": conference_status_callback_event,
                    "conference_status_callback_method": conference_status_callback_method,
                    "conference_trim": conference_trim,
                    "custom_headers": custom_headers,
                    "early_media": early_media,
                    "end_conference_on_exit": end_conference_on_exit,
                    "from_": from_,
                    "label": label,
                    "machine_detection": machine_detection,
                    "machine_detection_beep_max_frequency": machine_detection_beep_max_frequency,
                    "machine_detection_beep_min_frequency": machine_detection_beep_min_frequency,
                    "machine_detection_beep_min_tone_duration": machine_detection_beep_min_tone_duration,
                    "machine_detection_beep_profile": machine_detection_beep_profile,
                    "machine_detection_beep_spectral_confirmation": machine_detection_beep_spectral_confirmation,
                    "machine_detection_beep_spectral_min_purity": machine_detection_beep_spectral_min_purity,
                    "machine_detection_beep_spectral_reject_fax_cng": machine_detection_beep_spectral_reject_fax_cng,
                    "machine_detection_beep_spectral_window": machine_detection_beep_spectral_window,
                    "machine_detection_silence_timeout": machine_detection_silence_timeout,
                    "machine_detection_speech_end_threshold": machine_detection_speech_end_threshold,
                    "machine_detection_speech_threshold": machine_detection_speech_threshold,
                    "machine_detection_timeout": machine_detection_timeout,
                    "max_participants": max_participants,
                    "muted": muted,
                    "preferred_codecs": preferred_codecs,
                    "record": record,
                    "recording_channels": recording_channels,
                    "recording_status_callback": recording_status_callback,
                    "recording_status_callback_event": recording_status_callback_event,
                    "recording_status_callback_method": recording_status_callback_method,
                    "recording_track": recording_track,
                    "sip_auth_password": sip_auth_password,
                    "sip_auth_username": sip_auth_username,
                    "start_conference_on_enter": start_conference_on_enter,
                    "status_callback": status_callback,
                    "status_callback_event": status_callback_event,
                    "status_callback_method": status_callback_method,
                    "time_limit": time_limit,
                    "timeout_seconds": timeout_seconds,
                    "to": to,
                    "trim": trim,
                    "wait_url": wait_url,
                },
                participant_participants_params.ParticipantParticipantsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantParticipantsResponse,
        )

    def retrieve_participants(
        self,
        conference_sid: str,
        *,
        account_sid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantRetrieveParticipantsResponse:
        """
        Returns the list of participants currently in the specified conference.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        return self._get(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants",
                account_sid=account_sid,
                conference_sid=conference_sid,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantRetrieveParticipantsResponse,
        )


class AsyncParticipantsResource(AsyncAPIResource):
    """TeXML REST Commands"""

    @cached_property
    def with_raw_response(self) -> AsyncParticipantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncParticipantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncParticipantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncParticipantsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        call_sid_or_participant_label: str,
        *,
        account_sid: str,
        conference_sid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantResource:
        """
        Returns a single conference participant resource by call SID or participant
        label.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        if not call_sid_or_participant_label:
            raise ValueError(
                f"Expected a non-empty value for `call_sid_or_participant_label` but received {call_sid_or_participant_label!r}"
            )
        return await self._get(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants/{call_sid_or_participant_label}",
                account_sid=account_sid,
                conference_sid=conference_sid,
                call_sid_or_participant_label=call_sid_or_participant_label,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantResource,
        )

    async def update(
        self,
        call_sid_or_participant_label: str,
        *,
        account_sid: str,
        conference_sid: str,
        announce_method: Literal["GET", "POST"] | Omit = omit,
        announce_url: str | Omit = omit,
        beep_on_exit: bool | Omit = omit,
        call_sid_to_coach: str | Omit = omit,
        coaching: bool | Omit = omit,
        end_conference_on_exit: bool | Omit = omit,
        hold: bool | Omit = omit,
        hold_method: Literal["GET", "POST"] | Omit = omit,
        hold_url: str | Omit = omit,
        muted: bool | Omit = omit,
        wait_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantResource:
        """
        Updates the specified conference participant, for example muting or holding
        them, and returns the updated participant.

        Args:
          announce_method: The HTTP method used to call the `AnnounceUrl`. Defaults to `POST`.

          announce_url: The URL to call to announce something to the participant. The URL may return an
              MP3 fileo a WAV file, or a TwiML document that contains `<Play>`, `<Say>`,
              `<Pause>`, or `<Redirect>` verbs.

          beep_on_exit: Whether to play a notification beep to the conference when the participant
              exits.

          call_sid_to_coach: The SID of the participant who is being coached. The participant being coached
              is the only participant who can hear the participant who is coaching.

          coaching: Whether the participant is coaching another call. When `true`, `CallSidToCoach`
              has to be given.

          end_conference_on_exit: Whether to end the conference when the participant leaves.

          hold: Whether the participant should be on hold.

          hold_method: The HTTP method to use when calling the `HoldUrl`.

          hold_url: The URL to be called using the `HoldMethod` for music that plays when the
              participant is on hold. The URL may return an MP3 file, a WAV file, or a TwiML
              document that contains `<Play>`, `<Say>`, `<Pause>`, or `<Redirect>` verbs.

          muted: Whether the participant should be muted.

          wait_url: The URL to call for an audio file to play while the participant is waiting for
              the conference to start.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        if not call_sid_or_participant_label:
            raise ValueError(
                f"Expected a non-empty value for `call_sid_or_participant_label` but received {call_sid_or_participant_label!r}"
            )
        return await self._post(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants/{call_sid_or_participant_label}",
                account_sid=account_sid,
                conference_sid=conference_sid,
                call_sid_or_participant_label=call_sid_or_participant_label,
            ),
            body=await async_maybe_transform(
                {
                    "announce_method": announce_method,
                    "announce_url": announce_url,
                    "beep_on_exit": beep_on_exit,
                    "call_sid_to_coach": call_sid_to_coach,
                    "coaching": coaching,
                    "end_conference_on_exit": end_conference_on_exit,
                    "hold": hold,
                    "hold_method": hold_method,
                    "hold_url": hold_url,
                    "muted": muted,
                    "wait_url": wait_url,
                },
                participant_update_params.ParticipantUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantResource,
        )

    async def delete(
        self,
        call_sid_or_participant_label: str,
        *,
        account_sid: str,
        conference_sid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Removes the specified participant from the conference, ending their leg of the
        call.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        if not call_sid_or_participant_label:
            raise ValueError(
                f"Expected a non-empty value for `call_sid_or_participant_label` but received {call_sid_or_participant_label!r}"
            )
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants/{call_sid_or_participant_label}",
                account_sid=account_sid,
                conference_sid=conference_sid,
                call_sid_or_participant_label=call_sid_or_participant_label,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def participants(
        self,
        conference_sid: str,
        *,
        account_sid: str,
        amd_status_callback: str | Omit = omit,
        amd_status_callback_method: Literal["GET", "POST"] | Omit = omit,
        application_sid: str | Omit = omit,
        beep: Literal["true", "false", "onEnter", "onExit"] | Omit = omit,
        caller_id: str | Omit = omit,
        call_sid_to_coach: str | Omit = omit,
        cancel_playback_on_detect_message_end: bool | Omit = omit,
        cancel_playback_on_machine_detection: bool | Omit = omit,
        coaching: bool | Omit = omit,
        conference_record: Literal["true", "false", "record-from-start", "do-not-record"] | Omit = omit,
        conference_recording_redaction: str | Omit = omit,
        conference_recording_status_callback: str | Omit = omit,
        conference_recording_status_callback_event: str | Omit = omit,
        conference_recording_status_callback_method: Literal["GET", "POST"] | Omit = omit,
        conference_recording_timeout: int | Omit = omit,
        conference_status_callback: str | Omit = omit,
        conference_status_callback_event: str | Omit = omit,
        conference_status_callback_method: Literal["GET", "POST"] | Omit = omit,
        conference_trim: Literal["trim-silence", "do-not-trim"] | Omit = omit,
        custom_headers: Iterable[participant_participants_params.CustomHeader] | Omit = omit,
        early_media: bool | Omit = omit,
        end_conference_on_exit: bool | Omit = omit,
        from_: str | Omit = omit,
        label: str | Omit = omit,
        machine_detection: Literal["Enable", "DetectMessageEnd"] | Omit = omit,
        machine_detection_beep_max_frequency: int | Omit = omit,
        machine_detection_beep_min_frequency: int | Omit = omit,
        machine_detection_beep_min_tone_duration: int | Omit = omit,
        machine_detection_beep_profile: Literal["both", "freq_only"] | Omit = omit,
        machine_detection_beep_spectral_confirmation: bool | Omit = omit,
        machine_detection_beep_spectral_min_purity: float | Omit = omit,
        machine_detection_beep_spectral_reject_fax_cng: bool | Omit = omit,
        machine_detection_beep_spectral_window: int | Omit = omit,
        machine_detection_silence_timeout: int | Omit = omit,
        machine_detection_speech_end_threshold: int | Omit = omit,
        machine_detection_speech_threshold: int | Omit = omit,
        machine_detection_timeout: int | Omit = omit,
        max_participants: int | Omit = omit,
        muted: bool | Omit = omit,
        preferred_codecs: str | Omit = omit,
        record: bool | Omit = omit,
        recording_channels: Literal["mono", "dual"] | Omit = omit,
        recording_status_callback: str | Omit = omit,
        recording_status_callback_event: str | Omit = omit,
        recording_status_callback_method: Literal["GET", "POST"] | Omit = omit,
        recording_track: Literal["inbound", "outbound", "both"] | Omit = omit,
        sip_auth_password: str | Omit = omit,
        sip_auth_username: str | Omit = omit,
        start_conference_on_enter: bool | Omit = omit,
        status_callback: str | Omit = omit,
        status_callback_event: str | Omit = omit,
        status_callback_method: Literal["GET", "POST"] | Omit = omit,
        time_limit: int | Omit = omit,
        timeout_seconds: int | Omit = omit,
        to: str | Omit = omit,
        trim: Literal["trim-silence", "do-not-trim"] | Omit = omit,
        wait_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantParticipantsResponse:
        """
        Dials a new participant into the specified conference and returns the created
        participant resource.

        Args:
          amd_status_callback: The URL the result of answering machine detection will be sent to.

          amd_status_callback_method: HTTP request type used for `AmdStatusCallback`. Defaults to `POST`.

          application_sid: The SID of the TeXML application that will handle the new participant's call.
              Required unless joining an existing conference by its ConferenceSid.

          beep: Whether to play a notification beep to the conference when the participant
              enters and exits.

          caller_id: To be used as the caller id name (SIP From Display Name) presented to the
              destination (`To` number). The string should have a maximum of 128 characters,
              containing only letters, numbers, spaces, and `-_~!.+` special characters. If
              ommited, the display name will be the same as the number in the `From` field.

          call_sid_to_coach: The SID of the participant who is being coached. The participant being coached
              is the only participant who can hear the participant who is coaching.

          cancel_playback_on_detect_message_end: Whether to cancel ongoing playback on `greeting ended` detection. Defaults to
              `true`.

          cancel_playback_on_machine_detection: Whether to cancel ongoing playback on `machine` detection. Defaults to `true`.

          coaching: Whether the participant is coaching another call. When `true`, `CallSidToCoach`
              has to be given.

          conference_record: Whether to record the conference the participant is joining. Defualts to
              `do-not-record`. The boolean values `true` and `false` are synonymous with
              `record-from-start` and `do-not-record` respectively.

          conference_recording_redaction: Silences spoken details of the given kinds in the recording: one or more of
              `pci` (card number, expiry date, security code), `pii` (personal details such as
              names, phone numbers, addresses and other identifying numbers) and `phi` (health
              details such as medications, doses and conditions), separated by commas, for
              example `pci,pii`. Redaction works on English speech only. Redacted recordings
              are charged at the Deepgram speech-to-text rate.

          conference_recording_status_callback: The URL the conference recording callbacks will be sent to.

          conference_recording_status_callback_event: The changes to the conference recording's state that should generate a call to
              `RecoridngStatusCallback`. Can be: `in-progress`, `completed` and `absent`.
              Separate multiple values with a space. Defaults to `completed`. `failed` and
              `absent` are synonymous.

          conference_recording_status_callback_method: HTTP request type used for `ConferenceRecordingStatusCallback`. Defaults to
              `POST`.

          conference_recording_timeout: The number of seconds that Telnyx will wait for the recording to be stopped if
              silence is detected. The timer only starts when the speech is detected. Please
              note that the transcription is used to detect silence and the related charge
              will be applied. The minimum value is 0. The default value is 0 (infinite)

          conference_status_callback: The URL the conference callbacks will be sent to.

          conference_status_callback_event: The changes to the conference's state that should generate a call to
              `ConferenceStatusCallback`. Can be: `start`, `end`, `join` and `leave`. Separate
              multiple values with a space. By default no callbacks are sent.

          conference_status_callback_method: HTTP request type used for `ConferenceStatusCallback`. Defaults to `POST`.

          conference_trim: Whether to trim any leading and trailing silence from the conference recording.
              Defaults to `trim-silence`.

          custom_headers: Custom HTTP headers to be sent with the call. Each header should be an object
              with 'name' and 'value' properties.

          early_media: Whether participant shall be bridged to conference before the participant
              answers (from early media if available). Defaults to `false`.

          end_conference_on_exit: Whether to end the conference when the participant leaves. Defaults to `false`.

          from_: The phone number of the party that initiated the call. Phone numbers are
              formatted with a `+` and country code.

          label: A unique label for the participant that will be added to the conference. The
              label can be used to reference the participant for updates via the TeXML REST
              API.

          machine_detection: Whether to detect if a human or an answering machine picked up the call. Use
              `Enable` if you would like to ne notified as soon as the called party is
              identified. Use `DetectMessageEnd`, if you would like to leave a message on an
              answering machine.

          machine_detection_beep_max_frequency: Highest frequency, in Hz, that a tone can reach and still be treated as a beep.
              Only used when MachineDetection is enabled.

          machine_detection_beep_min_frequency: Lowest frequency, in Hz, that a tone must reach to be treated as a beep. Raising
              it above 480 excludes North American ringback (440 + 480 Hz), which can
              otherwise be reported as a beep when the `freq_only` profile is in use. Only
              used when MachineDetection is enabled.

          machine_detection_beep_min_tone_duration: Shortest tone, in milliseconds, that can be treated as a beep. Raising it
              rejects brief tones such as call-progress blips. Only used when MachineDetection
              is enabled.

          machine_detection_beep_profile: Selects which detectors must validate a beep. `both` requires the amplitude and
              frequency detectors to agree. `freq_only` uses the frequency detector alone, for
              beeps whose volume is too unsteady for the default profile. Only used when
              MachineDetection is enabled.

          machine_detection_beep_spectral_confirmation: When enabled, a candidate beep must pass an additional spectral check before it
              is reported. Only used when MachineDetection is enabled.

          machine_detection_beep_spectral_min_purity: Minimum spectral purity, from 0 to 1, for a tone to be treated as a beep.
              Raising it rejects mixed tones such as ringback, which combines two frequencies.
              Only used when MachineDetection is enabled.

          machine_detection_beep_spectral_reject_fax_cng: When enabled, the fax CNG tone is rejected rather than reported as a beep. Only
              used when MachineDetection is enabled.

          machine_detection_beep_spectral_window: Length of the spectral confirmation window, in milliseconds. Only used when
              MachineDetection is enabled.

          machine_detection_silence_timeout: If initial silence duration is greater than this value, consider it a machine.
              Ignored when `premium` detection is used.

          machine_detection_speech_end_threshold: Silence duration threshold after a greeting message or voice for it be
              considered human. Ignored when `premium` detection is used.

          machine_detection_speech_threshold: Maximum threshold of a human greeting. If greeting longer than this value,
              considered machine. Ignored when `premium` detection is used.

          machine_detection_timeout: How long answering machine detection should go on for before sending an
              `Unknown` result. Given in milliseconds.

          max_participants: The maximum number of participants in the conference. Can be a positive integer
              from 2 to 800. The default value is 250.

          muted: Whether the participant should be muted.

          preferred_codecs: The list of comma-separated codecs to be offered on a call.

          record: Whether to record the entire participant's call leg. Defaults to `false`.

          recording_channels: The number of channels in the final recording. Defaults to `mono`.

          recording_status_callback: The URL the recording callbacks will be sent to.

          recording_status_callback_event: The changes to the recording's state that should generate a call to
              `RecoridngStatusCallback`. Can be: `in-progress`, `completed` and `absent`.
              Separate multiple values with a space. Defaults to `completed`.

          recording_status_callback_method: HTTP request type used for `RecordingStatusCallback`. Defaults to `POST`.

          recording_track: The audio track to record for the call. The default is `both`.

          sip_auth_password: The password to use for SIP authentication.

          sip_auth_username: The username to use for SIP authentication.

          start_conference_on_enter: Whether to start the conference when the participant enters. Defaults to `true`.

          status_callback: URL destination for Telnyx to send status callback events to for the call.

          status_callback_event: The changes to the call's state that should generate a call to `StatusCallback`.
              Can be: `initiated`, `ringing`, `answered`, and `completed`. Separate multiple
              values with a space. The default value is `completed`.

          status_callback_method: HTTP request type used for `StatusCallback`.

          time_limit: The maximum duration of the call in seconds.

          timeout_seconds: The number of seconds that we should allow the phone to ring before assuming
              there is no answer. Can be an integer between 5 and 120, inclusive. The default
              value is 30.

          to: The phone number of the called party. Phone numbers are formatted with a `+` and
              country code.

          trim: Whether to trim any leading and trailing silence from the recording. Defaults to
              `trim-silence`.

          wait_url: The URL to call for an audio file to play while the participant is waiting for
              the conference to start.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        return await self._post(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants",
                account_sid=account_sid,
                conference_sid=conference_sid,
            ),
            body=await async_maybe_transform(
                {
                    "amd_status_callback": amd_status_callback,
                    "amd_status_callback_method": amd_status_callback_method,
                    "application_sid": application_sid,
                    "beep": beep,
                    "caller_id": caller_id,
                    "call_sid_to_coach": call_sid_to_coach,
                    "cancel_playback_on_detect_message_end": cancel_playback_on_detect_message_end,
                    "cancel_playback_on_machine_detection": cancel_playback_on_machine_detection,
                    "coaching": coaching,
                    "conference_record": conference_record,
                    "conference_recording_redaction": conference_recording_redaction,
                    "conference_recording_status_callback": conference_recording_status_callback,
                    "conference_recording_status_callback_event": conference_recording_status_callback_event,
                    "conference_recording_status_callback_method": conference_recording_status_callback_method,
                    "conference_recording_timeout": conference_recording_timeout,
                    "conference_status_callback": conference_status_callback,
                    "conference_status_callback_event": conference_status_callback_event,
                    "conference_status_callback_method": conference_status_callback_method,
                    "conference_trim": conference_trim,
                    "custom_headers": custom_headers,
                    "early_media": early_media,
                    "end_conference_on_exit": end_conference_on_exit,
                    "from_": from_,
                    "label": label,
                    "machine_detection": machine_detection,
                    "machine_detection_beep_max_frequency": machine_detection_beep_max_frequency,
                    "machine_detection_beep_min_frequency": machine_detection_beep_min_frequency,
                    "machine_detection_beep_min_tone_duration": machine_detection_beep_min_tone_duration,
                    "machine_detection_beep_profile": machine_detection_beep_profile,
                    "machine_detection_beep_spectral_confirmation": machine_detection_beep_spectral_confirmation,
                    "machine_detection_beep_spectral_min_purity": machine_detection_beep_spectral_min_purity,
                    "machine_detection_beep_spectral_reject_fax_cng": machine_detection_beep_spectral_reject_fax_cng,
                    "machine_detection_beep_spectral_window": machine_detection_beep_spectral_window,
                    "machine_detection_silence_timeout": machine_detection_silence_timeout,
                    "machine_detection_speech_end_threshold": machine_detection_speech_end_threshold,
                    "machine_detection_speech_threshold": machine_detection_speech_threshold,
                    "machine_detection_timeout": machine_detection_timeout,
                    "max_participants": max_participants,
                    "muted": muted,
                    "preferred_codecs": preferred_codecs,
                    "record": record,
                    "recording_channels": recording_channels,
                    "recording_status_callback": recording_status_callback,
                    "recording_status_callback_event": recording_status_callback_event,
                    "recording_status_callback_method": recording_status_callback_method,
                    "recording_track": recording_track,
                    "sip_auth_password": sip_auth_password,
                    "sip_auth_username": sip_auth_username,
                    "start_conference_on_enter": start_conference_on_enter,
                    "status_callback": status_callback,
                    "status_callback_event": status_callback_event,
                    "status_callback_method": status_callback_method,
                    "time_limit": time_limit,
                    "timeout_seconds": timeout_seconds,
                    "to": to,
                    "trim": trim,
                    "wait_url": wait_url,
                },
                participant_participants_params.ParticipantParticipantsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantParticipantsResponse,
        )

    async def retrieve_participants(
        self,
        conference_sid: str,
        *,
        account_sid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ParticipantRetrieveParticipantsResponse:
        """
        Returns the list of participants currently in the specified conference.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not account_sid:
            raise ValueError(f"Expected a non-empty value for `account_sid` but received {account_sid!r}")
        if not conference_sid:
            raise ValueError(f"Expected a non-empty value for `conference_sid` but received {conference_sid!r}")
        return await self._get(
            path_template(
                "/texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants",
                account_sid=account_sid,
                conference_sid=conference_sid,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ParticipantRetrieveParticipantsResponse,
        )


class ParticipantsResourceWithRawResponse:
    def __init__(self, participants: ParticipantsResource) -> None:
        self._participants = participants

        self.retrieve = to_raw_response_wrapper(
            participants.retrieve,
        )
        self.update = to_raw_response_wrapper(
            participants.update,
        )
        self.delete = to_raw_response_wrapper(
            participants.delete,
        )
        self.participants = to_raw_response_wrapper(
            participants.participants,
        )
        self.retrieve_participants = to_raw_response_wrapper(
            participants.retrieve_participants,
        )


class AsyncParticipantsResourceWithRawResponse:
    def __init__(self, participants: AsyncParticipantsResource) -> None:
        self._participants = participants

        self.retrieve = async_to_raw_response_wrapper(
            participants.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            participants.update,
        )
        self.delete = async_to_raw_response_wrapper(
            participants.delete,
        )
        self.participants = async_to_raw_response_wrapper(
            participants.participants,
        )
        self.retrieve_participants = async_to_raw_response_wrapper(
            participants.retrieve_participants,
        )


class ParticipantsResourceWithStreamingResponse:
    def __init__(self, participants: ParticipantsResource) -> None:
        self._participants = participants

        self.retrieve = to_streamed_response_wrapper(
            participants.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            participants.update,
        )
        self.delete = to_streamed_response_wrapper(
            participants.delete,
        )
        self.participants = to_streamed_response_wrapper(
            participants.participants,
        )
        self.retrieve_participants = to_streamed_response_wrapper(
            participants.retrieve_participants,
        )


class AsyncParticipantsResourceWithStreamingResponse:
    def __init__(self, participants: AsyncParticipantsResource) -> None:
        self._participants = participants

        self.retrieve = async_to_streamed_response_wrapper(
            participants.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            participants.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            participants.delete,
        )
        self.participants = async_to_streamed_response_wrapper(
            participants.participants,
        )
        self.retrieve_participants = async_to_streamed_response_wrapper(
            participants.retrieve_participants,
        )
