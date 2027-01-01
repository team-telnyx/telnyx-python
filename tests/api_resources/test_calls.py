# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types import (
    CallDialResponse,
    CallRetrieveStatusResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCalls:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_dial(self, client: Telnyx) -> None:
        call = client.calls.dial(
            connection_id="7267xxxxxxxxxxxxxx",
            from_="+18005550101",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        )
        assert_matches_type(CallDialResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_dial_with_all_params(self, client: Telnyx) -> None:
        call = client.calls.dial(
            connection_id="7267xxxxxxxxxxxxxx",
            from_="+18005550101",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
            answering_machine_detection="detect",
            answering_machine_detection_config={
                "after_greeting_silence_millis": 1000,
                "beep_detection_profile": "freq_only",
                "beep_max_frequency_hz": 2000,
                "beep_min_frequency_hz": 550,
                "beep_min_tone_duration_millis": 300,
                "beep_spectral_confirmation": True,
                "beep_spectral_min_purity": 0.8,
                "beep_spectral_reject_fax_cng": True,
                "beep_spectral_window_millis": 100,
                "between_words_silence_millis": 1000,
                "greeting_duration_millis": 1000,
                "greeting_silence_duration_millis": 2000,
                "greeting_total_analysis_time_millis": 50000,
                "initial_silence_millis": 1000,
                "maximum_number_of_words": 1000,
                "maximum_word_length_millis": 2000,
                "prompt_end_timeout_millis": 30000,
                "silence_threshold": 512,
                "total_analysis_time_millis": 5000,
            },
            assistant={
                "id": "id",
                "dynamic_variables": {
                    "customer_name": "John",
                    "account_id": "ACC-12345",
                },
                "external_llm": {
                    "authentication_method": "token",
                    "base_url": "base_url",
                    "certificate_ref": "certificate_ref",
                    "forward_metadata": True,
                    "llm_api_key_ref": "llm_api_key_ref",
                    "model": "model",
                    "token_retrieval_url": "token_retrieval_url",
                },
                "fallback_config": {
                    "external_llm": {
                        "authentication_method": "token",
                        "base_url": "base_url",
                        "certificate_ref": "certificate_ref",
                        "forward_metadata": True,
                        "llm_api_key_ref": "llm_api_key_ref",
                        "model": "model",
                        "token_retrieval_url": "token_retrieval_url",
                    },
                    "llm_api_key_ref": "llm_api_key_ref",
                    "model": "model",
                },
                "greeting": "greeting",
                "instructions": "You are a friendly voice assistant.",
                "llm_api_key_ref": "my_llm_api_key",
                "mcp_servers": [{"foo": "bar"}],
                "model": "gpt-4o",
                "name": "name",
                "observability_settings": {"foo": "bar"},
                "openai_api_key_ref": "my_openai_api_key",
                "tools": [
                    {
                        "book_appointment": {
                            "api_key_ref": "my_calcom_api_key",
                            "event_type_id": 0,
                            "attendee_name": "attendee_name",
                            "attendee_timezone": "attendee_timezone",
                        },
                        "type": "book_appointment",
                    }
                ],
                "transcription": {
                    "api_key_ref": "api_key_ref",
                    "language": "language",
                    "model": "distil-whisper/distil-large-v2",
                },
                "voice_settings": {
                    "voice": "voice",
                    "api_key_ref": "api_key_ref",
                    "background_audio": {
                        "type": "predefined_media",
                        "value": "silence",
                        "volume": 0.1,
                    },
                    "expressive_mode": True,
                    "language_boost": "auto",
                    "similarity_boost": 0,
                    "speed": 0,
                    "style": 0,
                    "temperature": 0,
                    "use_speaker_boost": True,
                    "voice_speed": 0,
                },
            },
            audio_url="http://www.example.com/sounds/greeting.wav",
            billing_group_id="f5586561-8ff0-4291-a0ac-84fe544797bd",
            bridge_intent=True,
            bridge_on_answer=True,
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            conference_config={
                "id": "0ccc7b54-4df3-4bca-a65a-3da1ecc777f0",
                "beep_enabled": "on_exit",
                "conference_name": "telnyx-conference",
                "early_media": False,
                "end_conference_on_exit": True,
                "hold": True,
                "hold_audio_url": "http://example.com/message.wav",
                "hold_media_name": "my_media_uploaded_to_media_storage_api",
                "mute": True,
                "soft_end_conference_on_exit": True,
                "start_conference_on_create": False,
                "start_conference_on_enter": True,
                "supervisor_role": "whisper",
                "whisper_call_control_ids": [
                    "v2:Sg1xxxQ_U3ixxxyXT_VDNI3xxxazZdg6Vxxxs4-GNYxxxVaJPOhFMRQ",
                    "v2:qqpb0mmvd-ovhhBr0BUQQn0fld5jIboaaX3-De0DkqXHzbf8d75xkw",
                ],
            },
            conversation_relay_config={
                "url": "wss://example.com/conversation-relay",
                "custom_parameters": {"customer_id": "bar"},
                "dtmf_detection": True,
                "events": ["speaker-events", "tokens-played"],
                "greeting": "Hi! Ask me anything!",
                "interruptible": "speech",
                "interruptible_greeting": "dtmf",
                "interruption_settings": {
                    "enable": True,
                    "interruptible": "speech",
                    "interruptible_greeting": "speech",
                    "welcome_greeting_interruptible": "speech",
                },
                "language": "en-US",
                "languages": [
                    {
                        "language": "en-US",
                        "speech_model": "nova-3",
                        "transcription_engine": "Deepgram",
                        "transcription_engine_config": {
                            "eager_eot_threshold": 0.5,
                            "eot_threshold": 0.5,
                            "interim_results": True,
                        },
                        "transcription_provider": "Deepgram",
                        "tts_provider": "telnyx",
                        "voice": "Telnyx.Ultra.alloy",
                        "voice_settings": {
                            "type": "elevenlabs",
                            "api_key_ref": "my_elevenlabs_api_key",
                            "background_audio": {
                                "type": "predefined_media",
                                "value": "office",
                                "volume": 0.5,
                            },
                        },
                    }
                ],
                "provider": "elevenlabs",
                "structured_provider": {
                    "voice_id": "bar",
                    "model_id": "bar",
                },
                "transcription_engine": "Google",
                "transcription_engine_config": {
                    "eager_eot_threshold": 0.5,
                    "eot_threshold": 0.5,
                    "interim_results": True,
                },
                "tts_provider": "telnyx",
                "voice": "Telnyx.KokoroTTS.af",
                "voice_settings": {
                    "type": "elevenlabs",
                    "api_key_ref": "my_elevenlabs_api_key",
                    "background_audio": {
                        "type": "predefined_media",
                        "value": "office",
                        "volume": 0.5,
                    },
                },
            },
            custom_headers=[
                {
                    "name": "head_1",
                    "value": "val_1",
                },
                {
                    "name": "head_2",
                    "value": "val_2",
                },
            ],
            deepfake_detection={
                "enabled": True,
                "rtp_timeout": 30,
                "timeout": 15,
            },
            dialogflow_config={
                "analyze_sentiment": False,
                "partial_automated_agent_reply": False,
            },
            diversion="+18005550101",
            enable_dialogflow=False,
            enable_reconnect=True,
            from_display_name="Company Name",
            link_to="ilditnZK_eVysupV21KzmzN_sM29ygfauQojpm4BgFtfX5hXAcjotg==",
            media_encryption="SRTP",
            media_name="my_media_uploaded_to_media_storage_api",
            park_after_unbridge="self",
            preferred_codecs="G722,PCMU,PCMA,G729,OPUS,VP8,H264",
            prevent_double_bridge=True,
            privacy="id",
            record="record-from-answer",
            record_channels="single",
            record_custom_file_name="my_recording_file_name",
            record_format="wav",
            record_max_length=1000,
            record_redaction=["pci", "pii"],
            record_timeout_secs=100,
            record_track="outbound",
            record_trim="trim-silence",
            retry_on_timeout=True,
            route_to_mobile=True,
            send_digits_on_answer="wwww200",
            send_silence_when_idle=True,
            sip_auth_password="password",
            sip_auth_username="username",
            sip_headers=[
                {
                    "name": "User-to-User",
                    "value": "12345",
                }
            ],
            sip_region="Canada",
            sip_transport_protocol="TLS",
            sound_modifications={
                "octaves": 0.1,
                "pitch": 0.8,
                "semitone": -2,
                "track": "both",
            },
            stream_auth_token="your-auth-token",
            stream_bidirectional_codec="G722",
            stream_bidirectional_mode="rtp",
            stream_bidirectional_sampling_rate=16000,
            stream_bidirectional_target_legs="both",
            stream_codec="PCMA",
            stream_establish_before_call_originate=True,
            stream_track="both_tracks",
            stream_url="wss://www.example.com/websocket",
            supervise_call_control_id="v3:MdI91X4lWFEs7IgbBEOT9M4AigoY08M0WWZFISt1Yw2axZ_IiE4pqg",
            supervisor_role="barge",
            time_limit_secs=60,
            timeout_secs=60,
            transcription=True,
            transcription_config={
                "client_state": "aGF2ZSBhIG5pY2UgZGF5ID1d",
                "command_id": "891510ac-f3e4-11e8-af5b-de00688a4901",
                "transcription_engine": "Google",
                "transcription_engine_config": {
                    "enable_speaker_diarization": True,
                    "hints": ["string"],
                    "interim_results": True,
                    "language": "en",
                    "max_speaker_count": 4,
                    "min_speaker_count": 4,
                    "model": "latest_long",
                    "profanity_filter": True,
                    "speech_context": [
                        {
                            "boost": 1,
                            "phrases": ["string"],
                        }
                    ],
                    "transcription_engine": "Google",
                    "use_enhanced": True,
                },
                "transcription_tracks": "both",
            },
            webhook_retries_policies={"call.hangup": {"retries_ms": [1000, 2000, 5000]}},
            webhook_url="https://www.example.com/server-b/",
            webhook_url_method="POST",
            webhook_urls={
                "call.hangup": ["https://www.example.com/webhooks/hangup"],
                "call.bridge": ["https://www.example.com/webhooks/bridge"],
            },
            webhook_urls_method="POST",
        )
        assert_matches_type(CallDialResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_dial(self, client: Telnyx) -> None:
        response = client.calls.with_raw_response.dial(
            connection_id="7267xxxxxxxxxxxxxx",
            from_="+18005550101",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallDialResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_dial(self, client: Telnyx) -> None:
        with client.calls.with_streaming_response.dial(
            connection_id="7267xxxxxxxxxxxxxx",
            from_="+18005550101",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallDialResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_status(self, client: Telnyx) -> None:
        call = client.calls.retrieve_status(
            "call_control_id",
        )
        assert_matches_type(CallRetrieveStatusResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_status(self, client: Telnyx) -> None:
        response = client.calls.with_raw_response.retrieve_status(
            "call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = response.parse()
        assert_matches_type(CallRetrieveStatusResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_status(self, client: Telnyx) -> None:
        with client.calls.with_streaming_response.retrieve_status(
            "call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = response.parse()
            assert_matches_type(CallRetrieveStatusResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_status(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.with_raw_response.retrieve_status(
                "",
            )


class TestAsyncCalls:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_dial(self, async_client: AsyncTelnyx) -> None:
        call = await async_client.calls.dial(
            connection_id="7267xxxxxxxxxxxxxx",
            from_="+18005550101",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        )
        assert_matches_type(CallDialResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_dial_with_all_params(self, async_client: AsyncTelnyx) -> None:
        call = await async_client.calls.dial(
            connection_id="7267xxxxxxxxxxxxxx",
            from_="+18005550101",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
            answering_machine_detection="detect",
            answering_machine_detection_config={
                "after_greeting_silence_millis": 1000,
                "beep_detection_profile": "freq_only",
                "beep_max_frequency_hz": 2000,
                "beep_min_frequency_hz": 550,
                "beep_min_tone_duration_millis": 300,
                "beep_spectral_confirmation": True,
                "beep_spectral_min_purity": 0.8,
                "beep_spectral_reject_fax_cng": True,
                "beep_spectral_window_millis": 100,
                "between_words_silence_millis": 1000,
                "greeting_duration_millis": 1000,
                "greeting_silence_duration_millis": 2000,
                "greeting_total_analysis_time_millis": 50000,
                "initial_silence_millis": 1000,
                "maximum_number_of_words": 1000,
                "maximum_word_length_millis": 2000,
                "prompt_end_timeout_millis": 30000,
                "silence_threshold": 512,
                "total_analysis_time_millis": 5000,
            },
            assistant={
                "id": "id",
                "dynamic_variables": {
                    "customer_name": "John",
                    "account_id": "ACC-12345",
                },
                "external_llm": {
                    "authentication_method": "token",
                    "base_url": "base_url",
                    "certificate_ref": "certificate_ref",
                    "forward_metadata": True,
                    "llm_api_key_ref": "llm_api_key_ref",
                    "model": "model",
                    "token_retrieval_url": "token_retrieval_url",
                },
                "fallback_config": {
                    "external_llm": {
                        "authentication_method": "token",
                        "base_url": "base_url",
                        "certificate_ref": "certificate_ref",
                        "forward_metadata": True,
                        "llm_api_key_ref": "llm_api_key_ref",
                        "model": "model",
                        "token_retrieval_url": "token_retrieval_url",
                    },
                    "llm_api_key_ref": "llm_api_key_ref",
                    "model": "model",
                },
                "greeting": "greeting",
                "instructions": "You are a friendly voice assistant.",
                "llm_api_key_ref": "my_llm_api_key",
                "mcp_servers": [{"foo": "bar"}],
                "model": "gpt-4o",
                "name": "name",
                "observability_settings": {"foo": "bar"},
                "openai_api_key_ref": "my_openai_api_key",
                "tools": [
                    {
                        "book_appointment": {
                            "api_key_ref": "my_calcom_api_key",
                            "event_type_id": 0,
                            "attendee_name": "attendee_name",
                            "attendee_timezone": "attendee_timezone",
                        },
                        "type": "book_appointment",
                    }
                ],
                "transcription": {
                    "api_key_ref": "api_key_ref",
                    "language": "language",
                    "model": "distil-whisper/distil-large-v2",
                },
                "voice_settings": {
                    "voice": "voice",
                    "api_key_ref": "api_key_ref",
                    "background_audio": {
                        "type": "predefined_media",
                        "value": "silence",
                        "volume": 0.1,
                    },
                    "expressive_mode": True,
                    "language_boost": "auto",
                    "similarity_boost": 0,
                    "speed": 0,
                    "style": 0,
                    "temperature": 0,
                    "use_speaker_boost": True,
                    "voice_speed": 0,
                },
            },
            audio_url="http://www.example.com/sounds/greeting.wav",
            billing_group_id="f5586561-8ff0-4291-a0ac-84fe544797bd",
            bridge_intent=True,
            bridge_on_answer=True,
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            conference_config={
                "id": "0ccc7b54-4df3-4bca-a65a-3da1ecc777f0",
                "beep_enabled": "on_exit",
                "conference_name": "telnyx-conference",
                "early_media": False,
                "end_conference_on_exit": True,
                "hold": True,
                "hold_audio_url": "http://example.com/message.wav",
                "hold_media_name": "my_media_uploaded_to_media_storage_api",
                "mute": True,
                "soft_end_conference_on_exit": True,
                "start_conference_on_create": False,
                "start_conference_on_enter": True,
                "supervisor_role": "whisper",
                "whisper_call_control_ids": [
                    "v2:Sg1xxxQ_U3ixxxyXT_VDNI3xxxazZdg6Vxxxs4-GNYxxxVaJPOhFMRQ",
                    "v2:qqpb0mmvd-ovhhBr0BUQQn0fld5jIboaaX3-De0DkqXHzbf8d75xkw",
                ],
            },
            conversation_relay_config={
                "url": "wss://example.com/conversation-relay",
                "custom_parameters": {"customer_id": "bar"},
                "dtmf_detection": True,
                "events": ["speaker-events", "tokens-played"],
                "greeting": "Hi! Ask me anything!",
                "interruptible": "speech",
                "interruptible_greeting": "dtmf",
                "interruption_settings": {
                    "enable": True,
                    "interruptible": "speech",
                    "interruptible_greeting": "speech",
                    "welcome_greeting_interruptible": "speech",
                },
                "language": "en-US",
                "languages": [
                    {
                        "language": "en-US",
                        "speech_model": "nova-3",
                        "transcription_engine": "Deepgram",
                        "transcription_engine_config": {
                            "eager_eot_threshold": 0.5,
                            "eot_threshold": 0.5,
                            "interim_results": True,
                        },
                        "transcription_provider": "Deepgram",
                        "tts_provider": "telnyx",
                        "voice": "Telnyx.Ultra.alloy",
                        "voice_settings": {
                            "type": "elevenlabs",
                            "api_key_ref": "my_elevenlabs_api_key",
                            "background_audio": {
                                "type": "predefined_media",
                                "value": "office",
                                "volume": 0.5,
                            },
                        },
                    }
                ],
                "provider": "elevenlabs",
                "structured_provider": {
                    "voice_id": "bar",
                    "model_id": "bar",
                },
                "transcription_engine": "Google",
                "transcription_engine_config": {
                    "eager_eot_threshold": 0.5,
                    "eot_threshold": 0.5,
                    "interim_results": True,
                },
                "tts_provider": "telnyx",
                "voice": "Telnyx.KokoroTTS.af",
                "voice_settings": {
                    "type": "elevenlabs",
                    "api_key_ref": "my_elevenlabs_api_key",
                    "background_audio": {
                        "type": "predefined_media",
                        "value": "office",
                        "volume": 0.5,
                    },
                },
            },
            custom_headers=[
                {
                    "name": "head_1",
                    "value": "val_1",
                },
                {
                    "name": "head_2",
                    "value": "val_2",
                },
            ],
            deepfake_detection={
                "enabled": True,
                "rtp_timeout": 30,
                "timeout": 15,
            },
            dialogflow_config={
                "analyze_sentiment": False,
                "partial_automated_agent_reply": False,
            },
            diversion="+18005550101",
            enable_dialogflow=False,
            enable_reconnect=True,
            from_display_name="Company Name",
            link_to="ilditnZK_eVysupV21KzmzN_sM29ygfauQojpm4BgFtfX5hXAcjotg==",
            media_encryption="SRTP",
            media_name="my_media_uploaded_to_media_storage_api",
            park_after_unbridge="self",
            preferred_codecs="G722,PCMU,PCMA,G729,OPUS,VP8,H264",
            prevent_double_bridge=True,
            privacy="id",
            record="record-from-answer",
            record_channels="single",
            record_custom_file_name="my_recording_file_name",
            record_format="wav",
            record_max_length=1000,
            record_redaction=["pci", "pii"],
            record_timeout_secs=100,
            record_track="outbound",
            record_trim="trim-silence",
            retry_on_timeout=True,
            route_to_mobile=True,
            send_digits_on_answer="wwww200",
            send_silence_when_idle=True,
            sip_auth_password="password",
            sip_auth_username="username",
            sip_headers=[
                {
                    "name": "User-to-User",
                    "value": "12345",
                }
            ],
            sip_region="Canada",
            sip_transport_protocol="TLS",
            sound_modifications={
                "octaves": 0.1,
                "pitch": 0.8,
                "semitone": -2,
                "track": "both",
            },
            stream_auth_token="your-auth-token",
            stream_bidirectional_codec="G722",
            stream_bidirectional_mode="rtp",
            stream_bidirectional_sampling_rate=16000,
            stream_bidirectional_target_legs="both",
            stream_codec="PCMA",
            stream_establish_before_call_originate=True,
            stream_track="both_tracks",
            stream_url="wss://www.example.com/websocket",
            supervise_call_control_id="v3:MdI91X4lWFEs7IgbBEOT9M4AigoY08M0WWZFISt1Yw2axZ_IiE4pqg",
            supervisor_role="barge",
            time_limit_secs=60,
            timeout_secs=60,
            transcription=True,
            transcription_config={
                "client_state": "aGF2ZSBhIG5pY2UgZGF5ID1d",
                "command_id": "891510ac-f3e4-11e8-af5b-de00688a4901",
                "transcription_engine": "Google",
                "transcription_engine_config": {
                    "enable_speaker_diarization": True,
                    "hints": ["string"],
                    "interim_results": True,
                    "language": "en",
                    "max_speaker_count": 4,
                    "min_speaker_count": 4,
                    "model": "latest_long",
                    "profanity_filter": True,
                    "speech_context": [
                        {
                            "boost": 1,
                            "phrases": ["string"],
                        }
                    ],
                    "transcription_engine": "Google",
                    "use_enhanced": True,
                },
                "transcription_tracks": "both",
            },
            webhook_retries_policies={"call.hangup": {"retries_ms": [1000, 2000, 5000]}},
            webhook_url="https://www.example.com/server-b/",
            webhook_url_method="POST",
            webhook_urls={
                "call.hangup": ["https://www.example.com/webhooks/hangup"],
                "call.bridge": ["https://www.example.com/webhooks/bridge"],
            },
            webhook_urls_method="POST",
        )
        assert_matches_type(CallDialResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_dial(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.with_raw_response.dial(
            connection_id="7267xxxxxxxxxxxxxx",
            from_="+18005550101",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallDialResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_dial(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.with_streaming_response.dial(
            connection_id="7267xxxxxxxxxxxxxx",
            from_="+18005550101",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallDialResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_status(self, async_client: AsyncTelnyx) -> None:
        call = await async_client.calls.retrieve_status(
            "call_control_id",
        )
        assert_matches_type(CallRetrieveStatusResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_status(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.with_raw_response.retrieve_status(
            "call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        call = await response.parse()
        assert_matches_type(CallRetrieveStatusResponse, call, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_status(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.with_streaming_response.retrieve_status(
            "call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            call = await response.parse()
            assert_matches_type(CallRetrieveStatusResponse, call, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_status(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.with_raw_response.retrieve_status(
                "",
            )
