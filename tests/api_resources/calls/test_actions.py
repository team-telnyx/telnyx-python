# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types.calls import (
    ActionPayResponse,
    ActionReferResponse,
    ActionSpeakResponse,
    ActionAnswerResponse,
    ActionBridgeResponse,
    ActionGatherResponse,
    ActionHangupResponse,
    ActionRejectResponse,
    ActionEnqueueResponse,
    ActionSendDtmfResponse,
    ActionTransferResponse,
    ActionLeaveQueueResponse,
    ActionStopGatherResponse,
    ActionStopSiprecResponse,
    ActionSendSipInfoResponse,
    ActionStartSiprecResponse,
    ActionStopForkingResponse,
    ActionStartForkingResponse,
    ActionStopPlaybackResponse,
    ActionGatherUsingAIResponse,
    ActionStartPlaybackResponse,
    ActionStopRecordingResponse,
    ActionStopStreamingResponse,
    ActionPauseRecordingResponse,
    ActionStartRecordingResponse,
    ActionStartStreamingResponse,
    ActionJoinAIAssistantResponse,
    ActionResumeRecordingResponse,
    ActionStopAIAssistantResponse,
    ActionGatherUsingAudioResponse,
    ActionGatherUsingSpeakResponse,
    ActionStartAIAssistantResponse,
    ActionStopTranscriptionResponse,
    ActionUpdateClientStateResponse,
    ActionStartTranscriptionResponse,
    ActionStopNoiseSuppressionResponse,
    ActionSwitchSupervisorRoleResponse,
    ActionStartNoiseSuppressionResponse,
    ActionStopConversationRelayResponse,
    ActionAddAIAssistantMessagesResponse,
    ActionStartConversationRelayResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestActions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_add_ai_assistant_messages(self, client: Telnyx) -> None:
        action = client.calls.actions.add_ai_assistant_messages(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionAddAIAssistantMessagesResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_add_ai_assistant_messages_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.add_ai_assistant_messages(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            messages=[
                {
                    "content": "Get the user's favorite color",
                    "role": "system",
                    "metadata": {"foo": "bar"},
                }
            ],
            trigger_response=False,
        )
        assert_matches_type(ActionAddAIAssistantMessagesResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_add_ai_assistant_messages(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.add_ai_assistant_messages(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionAddAIAssistantMessagesResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_add_ai_assistant_messages(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.add_ai_assistant_messages(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionAddAIAssistantMessagesResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_add_ai_assistant_messages(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.add_ai_assistant_messages(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_answer(self, client: Telnyx) -> None:
        action = client.calls.actions.answer(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionAnswerResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_answer_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.answer(
            call_control_id="call_control_id",
            assistant={
                "id": "asst_123",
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
            billing_group_id="f5586561-8ff0-4291-a0ac-84fe544797bd",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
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
            enable_reconnect=True,
            preferred_codecs="G722,PCMU,PCMA,G729,OPUS,VP8,H264",
            record="record-from-answer",
            record_channels="single",
            record_custom_file_name="my_recording_file_name",
            record_format="wav",
            record_max_length=1000,
            record_redaction=["pci", "pii"],
            record_timeout_secs=100,
            record_track="outbound",
            record_trim="trim-silence",
            send_silence_when_idle=True,
            sip_headers=[
                {
                    "name": "User-to-User",
                    "value": "value",
                }
            ],
            sound_modifications={
                "octaves": 0.1,
                "pitch": 0.8,
                "semitone": -2,
                "track": "both",
            },
            stream_bidirectional_codec="G722",
            stream_bidirectional_mode="rtp",
            stream_bidirectional_target_legs="both",
            stream_codec="PCMA",
            stream_track="both_tracks",
            stream_url="wss://www.example.com/websocket",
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
        assert_matches_type(ActionAnswerResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_answer(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.answer(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionAnswerResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_answer(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.answer(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionAnswerResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_answer(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.answer(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_bridge(self, client: Telnyx) -> None:
        action = client.calls.actions.bridge(
            call_control_id_to_bridge="call_control_id",
        )
        assert_matches_type(ActionBridgeResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_bridge_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.bridge(
            call_control_id_to_bridge="call_control_id",
            call_control_id_to_bridge_with="v3:MdI91X4lWFEs7IgbBEOT9M4AigoY08M0WWZFISt1Yw2axZ_IiE4pqg",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            hold_after_unbridge=True,
            mute_dtmf="opposite",
            park_after_unbridge="self",
            play_ringtone=True,
            prevent_double_bridge=True,
            queue="support",
            record="record-from-answer",
            record_channels="single",
            record_custom_file_name="my_recording_file_name",
            record_format="wav",
            record_max_length=1000,
            record_redaction=["pci", "pii"],
            record_timeout_secs=100,
            record_track="outbound",
            record_trim="trim-silence",
            ringtone="pl",
            video_room_context="Alice",
            video_room_id="0ccc7b54-4df3-4bca-a65a-3da1ecc777f0",
        )
        assert_matches_type(ActionBridgeResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_bridge(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.bridge(
            call_control_id_to_bridge="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionBridgeResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_bridge(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.bridge(
            call_control_id_to_bridge="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionBridgeResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_bridge(self, client: Telnyx) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `call_control_id_to_bridge` but received ''"
        ):
            client.calls.actions.with_raw_response.bridge(
                call_control_id_to_bridge="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_enqueue(self, client: Telnyx) -> None:
        action = client.calls.actions.enqueue(
            call_control_id="call_control_id",
            queue_name="support",
        )
        assert_matches_type(ActionEnqueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_enqueue_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.enqueue(
            call_control_id="call_control_id",
            queue_name="support",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            keep_after_hangup=True,
            max_size=20,
            max_wait_time_secs=600,
        )
        assert_matches_type(ActionEnqueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_enqueue(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.enqueue(
            call_control_id="call_control_id",
            queue_name="support",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionEnqueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_enqueue(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.enqueue(
            call_control_id="call_control_id",
            queue_name="support",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionEnqueueResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_enqueue(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.enqueue(
                call_control_id="",
                queue_name="support",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_gather(self, client: Telnyx) -> None:
        action = client.calls.actions.gather(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_gather_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.gather(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            gather_id="my_gather_id",
            initial_timeout_millis=10000,
            inter_digit_timeout_millis=10000,
            maximum_digits=10,
            minimum_digits=1,
            terminating_digit="#",
            timeout_millis=60000,
            valid_digits="123",
        )
        assert_matches_type(ActionGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_gather(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.gather(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_gather(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.gather(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionGatherResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_gather(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.gather(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_gather_using_ai(self, client: Telnyx) -> None:
        action = client.calls.actions.gather_using_ai(
            call_control_id="call_control_id",
            parameters={
                "properties": "bar",
                "required": "bar",
                "type": "bar",
            },
        )
        assert_matches_type(ActionGatherUsingAIResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_gather_using_ai_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.gather_using_ai(
            call_control_id="call_control_id",
            parameters={
                "properties": "bar",
                "required": "bar",
                "type": "bar",
            },
            assistant={
                "instructions": "You are a friendly voice assistant.",
                "model": "Qwen/Qwen3-235B-A22B",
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
            },
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            gather_ended_speech="Thank you for providing the information.",
            greeting="Hello, can you tell me your age and where you live?",
            interruption_settings={"enable": True},
            language="en",
            message_history=[
                {
                    "content": "Hello, what's your name?",
                    "role": "assistant",
                },
                {
                    "content": "Hello, I'm John.",
                    "role": "user",
                },
            ],
            pronunciation_dict_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            send_message_history_updates=True,
            send_partial_results=True,
            timeout_millis=10000,
            transcription={
                "api_key_ref": "api_key_ref",
                "language": "language",
                "model": "distil-whisper/distil-large-v2",
            },
            user_response_timeout_ms=5000,
            voice="Telnyx.KokoroTTS.af",
            voice_settings={
                "type": "elevenlabs",
                "api_key_ref": "my_elevenlabs_api_key",
            },
        )
        assert_matches_type(ActionGatherUsingAIResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_gather_using_ai(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.gather_using_ai(
            call_control_id="call_control_id",
            parameters={
                "properties": "bar",
                "required": "bar",
                "type": "bar",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionGatherUsingAIResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_gather_using_ai(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.gather_using_ai(
            call_control_id="call_control_id",
            parameters={
                "properties": "bar",
                "required": "bar",
                "type": "bar",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionGatherUsingAIResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_gather_using_ai(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.gather_using_ai(
                call_control_id="",
                parameters={
                    "properties": "bar",
                    "required": "bar",
                    "type": "bar",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_gather_using_audio(self, client: Telnyx) -> None:
        action = client.calls.actions.gather_using_audio(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionGatherUsingAudioResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_gather_using_audio_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.gather_using_audio(
            call_control_id="call_control_id",
            audio_url="http://example.com/message.wav",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            inter_digit_timeout_millis=10000,
            invalid_audio_url="http://example.com/message.wav",
            invalid_media_name="my_media_uploaded_to_media_storage_api",
            maximum_digits=10,
            maximum_tries=3,
            media_name="my_media_uploaded_to_media_storage_api",
            minimum_digits=1,
            terminating_digit="#",
            timeout_millis=10000,
            valid_digits="123",
        )
        assert_matches_type(ActionGatherUsingAudioResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_gather_using_audio(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.gather_using_audio(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionGatherUsingAudioResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_gather_using_audio(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.gather_using_audio(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionGatherUsingAudioResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_gather_using_audio(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.gather_using_audio(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_gather_using_speak(self, client: Telnyx) -> None:
        action = client.calls.actions.gather_using_speak(
            call_control_id="call_control_id",
            payload="say this on call",
            voice="male",
        )
        assert_matches_type(ActionGatherUsingSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_gather_using_speak_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.gather_using_speak(
            call_control_id="call_control_id",
            payload="say this on call",
            voice="male",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            inter_digit_timeout_millis=10000,
            invalid_payload="say this on call",
            language="arb",
            maximum_digits=10,
            maximum_tries=3,
            minimum_digits=1,
            payload_type="text",
            service_level="premium",
            terminating_digit="#",
            timeout_millis=60000,
            valid_digits="123",
            voice_settings={
                "type": "elevenlabs",
                "api_key_ref": "my_elevenlabs_api_key",
            },
        )
        assert_matches_type(ActionGatherUsingSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_gather_using_speak(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.gather_using_speak(
            call_control_id="call_control_id",
            payload="say this on call",
            voice="male",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionGatherUsingSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_gather_using_speak(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.gather_using_speak(
            call_control_id="call_control_id",
            payload="say this on call",
            voice="male",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionGatherUsingSpeakResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_gather_using_speak(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.gather_using_speak(
                call_control_id="",
                payload="say this on call",
                voice="male",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_hangup(self, client: Telnyx) -> None:
        action = client.calls.actions.hangup(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionHangupResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_hangup_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.hangup(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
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
            reason="Call completed elsewhere",
        )
        assert_matches_type(ActionHangupResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_hangup(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.hangup(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionHangupResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_hangup(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.hangup(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionHangupResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_hangup(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.hangup(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_join_ai_assistant(self, client: Telnyx) -> None:
        action = client.calls.actions.join_ai_assistant(
            call_control_id="call_control_id",
            conversation_id="v3:abc123",
            participant={
                "id": "v3:abc123def456",
                "role": "user",
            },
        )
        assert_matches_type(ActionJoinAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_join_ai_assistant_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.join_ai_assistant(
            call_control_id="call_control_id",
            conversation_id="v3:abc123",
            participant={
                "id": "v3:abc123def456",
                "role": "user",
                "name": "John Doe",
                "on_hangup": "continue_conversation",
            },
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionJoinAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_join_ai_assistant(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.join_ai_assistant(
            call_control_id="call_control_id",
            conversation_id="v3:abc123",
            participant={
                "id": "v3:abc123def456",
                "role": "user",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionJoinAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_join_ai_assistant(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.join_ai_assistant(
            call_control_id="call_control_id",
            conversation_id="v3:abc123",
            participant={
                "id": "v3:abc123def456",
                "role": "user",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionJoinAIAssistantResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_join_ai_assistant(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.join_ai_assistant(
                call_control_id="",
                conversation_id="v3:abc123",
                participant={
                    "id": "v3:abc123def456",
                    "role": "user",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_leave_queue(self, client: Telnyx) -> None:
        action = client.calls.actions.leave_queue(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionLeaveQueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_leave_queue_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.leave_queue(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionLeaveQueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_leave_queue(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.leave_queue(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionLeaveQueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_leave_queue(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.leave_queue(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionLeaveQueueResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_leave_queue(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.leave_queue(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_pause_recording(self, client: Telnyx) -> None:
        action = client.calls.actions.pause_recording(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionPauseRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_pause_recording_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.pause_recording(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            recording_id="6e00ab49-9487-4364-8ad6-23965965afb2",
        )
        assert_matches_type(ActionPauseRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_pause_recording(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.pause_recording(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionPauseRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_pause_recording(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.pause_recording(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionPauseRecordingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_pause_recording(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.pause_recording(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_pay(self, client: Telnyx) -> None:
        action = client.calls.actions.pay(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionPayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_pay_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.pay(
            call_control_id="call_control_id",
            amount=10.5,
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            connector_name="Default",
            currency="USD",
            description="Order 12345",
            inter_digit_timeout_millis=5000,
            language="en-US",
            max_attempts=3,
            metadata={"order_id": "bar"},
            min_postal_code_length=5,
            parameters={"customer_id": "bar"},
            payment_method="credit-card",
            payment_token="tok_abc123",
            postal_code=False,
            prompts={
                "bank_account_number": "x",
                "bank_routing_number": "x",
                "expiration_date": "x",
                "payment_card_number": [
                    {
                        "text": "Please enter your card number.",
                        "attempt": "2 3",
                        "card_type": "amex",
                        "error_type": "invalid-card-number",
                    },
                    {
                        "text": "That card number was not accepted. Please try again.",
                        "attempt": "2 3",
                        "card_type": "amex",
                        "error_type": "invalid-card-number",
                    },
                ],
                "postal_code": "x",
                "security_code": "x",
            },
            service_level="service_level",
            timeout_millis=5000,
            transaction_type="charge",
            valid_card_types=["visa", "mastercard"],
            voice="female",
            voice_settings={"api_key_ref": "my_elevenlabs_api_key"},
        )
        assert_matches_type(ActionPayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_pay(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.pay(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionPayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_pay(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.pay(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionPayResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_pay(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.pay(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_refer(self, client: Telnyx) -> None:
        action = client.calls.actions.refer(
            call_control_id="call_control_id",
            sip_address="sip:username@sip.non-telnyx-address.com",
        )
        assert_matches_type(ActionReferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_refer_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.refer(
            call_control_id="call_control_id",
            sip_address="sip:username@sip.non-telnyx-address.com",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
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
            sip_auth_password="sip_auth_password",
            sip_auth_username="sip_auth_username",
            sip_headers=[
                {
                    "name": "User-to-User",
                    "value": "value",
                }
            ],
        )
        assert_matches_type(ActionReferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_refer(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.refer(
            call_control_id="call_control_id",
            sip_address="sip:username@sip.non-telnyx-address.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionReferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_refer(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.refer(
            call_control_id="call_control_id",
            sip_address="sip:username@sip.non-telnyx-address.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionReferResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_refer(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.refer(
                call_control_id="",
                sip_address="sip:username@sip.non-telnyx-address.com",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_reject(self, client: Telnyx) -> None:
        action = client.calls.actions.reject(
            call_control_id="call_control_id",
            cause="USER_BUSY",
        )
        assert_matches_type(ActionRejectResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_reject_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.reject(
            call_control_id="call_control_id",
            cause="USER_BUSY",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionRejectResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_reject(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.reject(
            call_control_id="call_control_id",
            cause="USER_BUSY",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionRejectResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_reject(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.reject(
            call_control_id="call_control_id",
            cause="USER_BUSY",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionRejectResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_reject(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.reject(
                call_control_id="",
                cause="USER_BUSY",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_resume_recording(self, client: Telnyx) -> None:
        action = client.calls.actions.resume_recording(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionResumeRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_resume_recording_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.resume_recording(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            recording_id="6e00ab49-9487-4364-8ad6-23965965afb2",
        )
        assert_matches_type(ActionResumeRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_resume_recording(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.resume_recording(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionResumeRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_resume_recording(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.resume_recording(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionResumeRecordingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_resume_recording(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.resume_recording(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_send_dtmf(self, client: Telnyx) -> None:
        action = client.calls.actions.send_dtmf(
            call_control_id="call_control_id",
            digits="1www2WABCDw9",
        )
        assert_matches_type(ActionSendDtmfResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_send_dtmf_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.send_dtmf(
            call_control_id="call_control_id",
            digits="1www2WABCDw9",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            duration_millis=500,
        )
        assert_matches_type(ActionSendDtmfResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_send_dtmf(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.send_dtmf(
            call_control_id="call_control_id",
            digits="1www2WABCDw9",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionSendDtmfResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_send_dtmf(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.send_dtmf(
            call_control_id="call_control_id",
            digits="1www2WABCDw9",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionSendDtmfResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_send_dtmf(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.send_dtmf(
                call_control_id="",
                digits="1www2WABCDw9",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_send_sip_info(self, client: Telnyx) -> None:
        action = client.calls.actions.send_sip_info(
            call_control_id="call_control_id",
            body='{"key": "value", "numValue": 100}',
            content_type="application/json",
        )
        assert_matches_type(ActionSendSipInfoResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_send_sip_info_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.send_sip_info(
            call_control_id="call_control_id",
            body='{"key": "value", "numValue": 100}',
            content_type="application/json",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionSendSipInfoResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_send_sip_info(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.send_sip_info(
            call_control_id="call_control_id",
            body='{"key": "value", "numValue": 100}',
            content_type="application/json",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionSendSipInfoResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_send_sip_info(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.send_sip_info(
            call_control_id="call_control_id",
            body='{"key": "value", "numValue": 100}',
            content_type="application/json",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionSendSipInfoResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_send_sip_info(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.send_sip_info(
                call_control_id="",
                body='{"key": "value", "numValue": 100}',
                content_type="application/json",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_speak(self, client: Telnyx) -> None:
        action = client.calls.actions.speak(
            call_control_id="call_control_id",
            payload="Say this on the call",
            voice="female",
        )
        assert_matches_type(ActionSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_speak_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.speak(
            call_control_id="call_control_id",
            payload="Say this on the call",
            voice="female",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            language="arb",
            loop="string",
            payload_type="text",
            service_level="basic",
            stop="current",
            target_legs="both",
            voice_settings={
                "type": "elevenlabs",
                "api_key_ref": "my_elevenlabs_api_key",
            },
        )
        assert_matches_type(ActionSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_speak(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.speak(
            call_control_id="call_control_id",
            payload="Say this on the call",
            voice="female",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_speak(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.speak(
            call_control_id="call_control_id",
            payload="Say this on the call",
            voice="female",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionSpeakResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_speak(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.speak(
                call_control_id="",
                payload="Say this on the call",
                voice="female",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_ai_assistant(self, client: Telnyx) -> None:
        action = client.calls.actions.start_ai_assistant(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_ai_assistant_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.start_ai_assistant(
            call_control_id="call_control_id",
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
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            greeting="Hello, can you tell me your age and where you live?",
            interruption_settings={"enable": True},
            message_history=[
                {
                    "content": "Hello, I would like some help.",
                    "role": "user",
                    "metadata": {"foo": "bar"},
                }
            ],
            participants=[
                {
                    "id": "v3:abc123def456",
                    "role": "user",
                    "name": "John Doe",
                    "on_hangup": "continue_conversation",
                }
            ],
            send_message_history_updates=True,
            transcription={
                "api_key_ref": "api_key_ref",
                "language": "language",
                "model": "distil-whisper/distil-large-v2",
            },
        )
        assert_matches_type(ActionStartAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_start_ai_assistant(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.start_ai_assistant(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStartAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_start_ai_assistant(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.start_ai_assistant(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStartAIAssistantResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_start_ai_assistant(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.start_ai_assistant(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_conversation_relay(self, client: Telnyx) -> None:
        action = client.calls.actions.start_conversation_relay(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_conversation_relay_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.start_conversation_relay(
            call_control_id="call_control_id",
            assistant={
                "dynamic_variables": {
                    "customer_id": "12345",
                    "tier": "premium",
                }
            },
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            conversation_relay_dtmf_detection=True,
            conversation_relay_settings={
                "url": "wss://example.com/conversation-relay",
                "dtmf_detection": True,
                "events": ["speaker-events", "tokens-played"],
                "interruptible": "speech",
                "interruptible_greeting": "dtmf",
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
                    }
                ],
            },
            conversation_relay_url="wss://example.com/conversation-relay",
            custom_parameters={"customer_id": "bar"},
            dtmf_detection=True,
            events=["speaker-events", "tokens-played"],
            greeting="Hi! Ask me anything!",
            interruptible="speech",
            interruptible_greeting="dtmf",
            interruption_settings={
                "enable": True,
                "interruptible": "speech",
                "interruptible_greeting": "speech",
                "welcome_greeting_interruptible": "speech",
            },
            language="en-US",
            languages=[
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
                }
            ],
            provider="elevenlabs",
            structured_provider={
                "voice_id": "bar",
                "model_id": "bar",
            },
            transcription={"foo": "bar"},
            transcription_engine="Google",
            transcription_engine_config={
                "eager_eot_threshold": 0.5,
                "eot_threshold": 0.5,
                "interim_results": True,
            },
            tts_provider="telnyx",
            url="wss://example.com/conversation-relay",
            voice="Telnyx.KokoroTTS.af",
            voice_settings={
                "type": "elevenlabs",
                "api_key_ref": "my_elevenlabs_api_key",
                "background_audio": {
                    "type": "predefined_media",
                    "value": "office",
                    "volume": 0.5,
                },
            },
        )
        assert_matches_type(ActionStartConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_start_conversation_relay(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.start_conversation_relay(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStartConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_start_conversation_relay(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.start_conversation_relay(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStartConversationRelayResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_start_conversation_relay(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.start_conversation_relay(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_forking(self, client: Telnyx) -> None:
        action = client.calls.actions.start_forking(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_forking_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.start_forking(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            rx="udp:192.0.2.1:9000",
            stream_type="decrypted",
            tx="udp:192.0.2.1:9001",
        )
        assert_matches_type(ActionStartForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_start_forking(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.start_forking(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStartForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_start_forking(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.start_forking(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStartForkingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_start_forking(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.start_forking(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_noise_suppression(self, client: Telnyx) -> None:
        action = client.calls.actions.start_noise_suppression(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_noise_suppression_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.start_noise_suppression(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            direction="both",
            noise_suppression_engine="DeepFilterNet",
            noise_suppression_engine_config={
                "attenuation_limit": 100,
                "enhancement_level": 0.5,
                "family": "sparrow",
                "mode": "standard",
                "model": "krisp-viva-tel-v2.kef",
                "size": "l",
                "suppression_level": 50,
                "voice_gain": 1,
            },
        )
        assert_matches_type(ActionStartNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_start_noise_suppression(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.start_noise_suppression(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStartNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_start_noise_suppression(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.start_noise_suppression(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStartNoiseSuppressionResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_start_noise_suppression(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.start_noise_suppression(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_playback(self, client: Telnyx) -> None:
        action = client.calls.actions.start_playback(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_playback_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.start_playback(
            call_control_id="call_control_id",
            audio_type="wav",
            audio_url="http://www.example.com/sounds/greeting.wav",
            cache_audio=True,
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            loop="infinity",
            media_name="my_media_uploaded_to_media_storage_api",
            overlay=True,
            playback_content="SUQzAwAAAAADf1...",
            stop="current",
            target_legs="self",
        )
        assert_matches_type(ActionStartPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_start_playback(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.start_playback(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStartPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_start_playback(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.start_playback(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStartPlaybackResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_start_playback(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.start_playback(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_recording(self, client: Telnyx) -> None:
        action = client.calls.actions.start_recording(
            call_control_id="call_control_id",
            channels="single",
            format="wav",
        )
        assert_matches_type(ActionStartRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_recording_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.start_recording(
            call_control_id="call_control_id",
            channels="single",
            format="wav",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            custom_file_name="my_recording_file_name",
            max_length=0,
            play_beep=True,
            recording_track="outbound",
            redaction=["pci", "pii"],
            timeout_secs=0,
            transcription=True,
            transcription_engine="B",
            transcription_language="en-US",
            transcription_max_speaker_count=4,
            transcription_min_speaker_count=4,
            transcription_profanity_filter=True,
            transcription_speaker_diarization=True,
            trim="trim-silence",
        )
        assert_matches_type(ActionStartRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_start_recording(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.start_recording(
            call_control_id="call_control_id",
            channels="single",
            format="wav",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStartRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_start_recording(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.start_recording(
            call_control_id="call_control_id",
            channels="single",
            format="wav",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStartRecordingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_start_recording(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.start_recording(
                call_control_id="",
                channels="single",
                format="wav",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_siprec(self, client: Telnyx) -> None:
        action = client.calls.actions.start_siprec(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_siprec_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.start_siprec(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            connector_name="my-siprec-connector",
            include_metadata_custom_headers=True,
            secure=True,
            session_timeout_secs=900,
            sip_transport="tcp",
            siprec_track="both_tracks",
        )
        assert_matches_type(ActionStartSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_start_siprec(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.start_siprec(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStartSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_start_siprec(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.start_siprec(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStartSiprecResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_start_siprec(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.start_siprec(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_streaming(self, client: Telnyx) -> None:
        action = client.calls.actions.start_streaming(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_streaming_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.start_streaming(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            custom_parameters=[
                {
                    "name": "param1",
                    "value": "value1",
                },
                {
                    "name": "param2",
                    "value": "value2",
                },
            ],
            dialogflow_config={
                "analyze_sentiment": False,
                "partial_automated_agent_reply": False,
            },
            enable_dialogflow=False,
            enable_reconnect=True,
            stream_auth_token="your-auth-token",
            stream_bidirectional_codec="G722",
            stream_bidirectional_mode="rtp",
            stream_bidirectional_sampling_rate=16000,
            stream_bidirectional_target_legs="both",
            stream_codec="PCMA",
            stream_track="both_tracks",
            stream_url="wss://www.example.com/websocket",
        )
        assert_matches_type(ActionStartStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_start_streaming(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.start_streaming(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStartStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_start_streaming(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.start_streaming(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStartStreamingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_start_streaming(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.start_streaming(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_transcription(self, client: Telnyx) -> None:
        action = client.calls.actions.start_transcription(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_start_transcription_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.start_transcription(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            transcription_engine="Google",
            transcription_engine_config={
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
            transcription_tracks="both",
        )
        assert_matches_type(ActionStartTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_start_transcription(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.start_transcription(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStartTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_start_transcription(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.start_transcription(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStartTranscriptionResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_start_transcription(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.start_transcription(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_ai_assistant(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_ai_assistant(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_ai_assistant_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_ai_assistant(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_ai_assistant(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_ai_assistant(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_ai_assistant(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_ai_assistant(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopAIAssistantResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_ai_assistant(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_ai_assistant(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_conversation_relay(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_conversation_relay(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_conversation_relay_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_conversation_relay(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_conversation_relay(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_conversation_relay(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_conversation_relay(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_conversation_relay(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopConversationRelayResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_conversation_relay(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_conversation_relay(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_forking(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_forking(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_forking_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_forking(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            stream_type="decrypted",
        )
        assert_matches_type(ActionStopForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_forking(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_forking(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_forking(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_forking(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopForkingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_forking(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_forking(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_gather(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_gather(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_gather_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_gather(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_gather(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_gather(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_gather(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_gather(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopGatherResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_gather(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_gather(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_noise_suppression(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_noise_suppression(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_noise_suppression_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_noise_suppression(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_noise_suppression(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_noise_suppression(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_noise_suppression(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_noise_suppression(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopNoiseSuppressionResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_noise_suppression(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_noise_suppression(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_playback(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_playback(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_playback_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_playback(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            overlay=False,
            stop="all",
        )
        assert_matches_type(ActionStopPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_playback(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_playback(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_playback(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_playback(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopPlaybackResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_playback(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_playback(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_recording(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_recording(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_recording_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_recording(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            recording_id="6e00ab49-9487-4364-8ad6-23965965afb2",
        )
        assert_matches_type(ActionStopRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_recording(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_recording(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_recording(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_recording(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopRecordingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_recording(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_recording(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_siprec(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_siprec(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_siprec_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_siprec(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_siprec(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_siprec(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_siprec(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_siprec(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopSiprecResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_siprec(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_siprec(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_streaming(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_streaming(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_streaming_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_streaming(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            stream_id="1edb94f9-7ef0-4150-b502-e0ebadfd9491",
        )
        assert_matches_type(ActionStopStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_streaming(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_streaming(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_streaming(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_streaming(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopStreamingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_streaming(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_streaming(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_transcription(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_transcription(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_stop_transcription_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.stop_transcription(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_stop_transcription(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.stop_transcription(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionStopTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_stop_transcription(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.stop_transcription(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionStopTranscriptionResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_stop_transcription(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.stop_transcription(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_switch_supervisor_role(self, client: Telnyx) -> None:
        action = client.calls.actions.switch_supervisor_role(
            call_control_id="call_control_id",
            role="barge",
        )
        assert_matches_type(ActionSwitchSupervisorRoleResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_switch_supervisor_role(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.switch_supervisor_role(
            call_control_id="call_control_id",
            role="barge",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionSwitchSupervisorRoleResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_switch_supervisor_role(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.switch_supervisor_role(
            call_control_id="call_control_id",
            role="barge",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionSwitchSupervisorRoleResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_switch_supervisor_role(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.switch_supervisor_role(
                call_control_id="",
                role="barge",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_transfer(self, client: Telnyx) -> None:
        action = client.calls.actions.transfer(
            call_control_id="call_control_id",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        )
        assert_matches_type(ActionTransferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_transfer_with_all_params(self, client: Telnyx) -> None:
        action = client.calls.actions.transfer(
            call_control_id="call_control_id",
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
            audio_url="http://www.example.com/sounds/greeting.wav",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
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
            diversion="+18005550101",
            early_media=True,
            from_="+18005550101",
            from_display_name="Company Name",
            media_encryption="SRTP",
            media_name="my_media_uploaded_to_media_storage_api",
            mute_dtmf="opposite",
            park_after_unbridge="self",
            preferred_codecs="G722,PCMU,PCMA,G729,OPUS,VP8,H264",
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
            send_digits_on_answer="wwww200",
            sip_auth_password="password",
            sip_auth_username="username",
            sip_headers=[
                {
                    "name": "User-to-User",
                    "value": "value",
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
            target_leg_client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            time_limit_secs=60,
            timeout_secs=60,
            webhook_retries_policies={"call.answered": {"retries_ms": [1000, 2000, 5000]}},
            webhook_url="https://www.example.com/server-b/",
            webhook_url_method="POST",
            webhook_urls={
                "call.answered": ["https://www.example.com/webhooks/answered"],
                "call.hangup": ["https://www.example.com/webhooks/hangup"],
            },
            webhook_urls_method="POST",
        )
        assert_matches_type(ActionTransferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_transfer(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.transfer(
            call_control_id="call_control_id",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionTransferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_transfer(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.transfer(
            call_control_id="call_control_id",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionTransferResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_transfer(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.transfer(
                call_control_id="",
                to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_client_state(self, client: Telnyx) -> None:
        action = client.calls.actions.update_client_state(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
        )
        assert_matches_type(ActionUpdateClientStateResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update_client_state(self, client: Telnyx) -> None:
        response = client.calls.actions.with_raw_response.update_client_state(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(ActionUpdateClientStateResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update_client_state(self, client: Telnyx) -> None:
        with client.calls.actions.with_streaming_response.update_client_state(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(ActionUpdateClientStateResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update_client_state(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            client.calls.actions.with_raw_response.update_client_state(
                call_control_id="",
                client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            )


class TestAsyncActions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_add_ai_assistant_messages(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.add_ai_assistant_messages(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionAddAIAssistantMessagesResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_add_ai_assistant_messages_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.add_ai_assistant_messages(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            messages=[
                {
                    "content": "Get the user's favorite color",
                    "role": "system",
                    "metadata": {"foo": "bar"},
                }
            ],
            trigger_response=False,
        )
        assert_matches_type(ActionAddAIAssistantMessagesResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_add_ai_assistant_messages(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.add_ai_assistant_messages(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionAddAIAssistantMessagesResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_add_ai_assistant_messages(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.add_ai_assistant_messages(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionAddAIAssistantMessagesResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_add_ai_assistant_messages(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.add_ai_assistant_messages(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_answer(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.answer(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionAnswerResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_answer_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.answer(
            call_control_id="call_control_id",
            assistant={
                "id": "asst_123",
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
            billing_group_id="f5586561-8ff0-4291-a0ac-84fe544797bd",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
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
            enable_reconnect=True,
            preferred_codecs="G722,PCMU,PCMA,G729,OPUS,VP8,H264",
            record="record-from-answer",
            record_channels="single",
            record_custom_file_name="my_recording_file_name",
            record_format="wav",
            record_max_length=1000,
            record_redaction=["pci", "pii"],
            record_timeout_secs=100,
            record_track="outbound",
            record_trim="trim-silence",
            send_silence_when_idle=True,
            sip_headers=[
                {
                    "name": "User-to-User",
                    "value": "value",
                }
            ],
            sound_modifications={
                "octaves": 0.1,
                "pitch": 0.8,
                "semitone": -2,
                "track": "both",
            },
            stream_bidirectional_codec="G722",
            stream_bidirectional_mode="rtp",
            stream_bidirectional_target_legs="both",
            stream_codec="PCMA",
            stream_track="both_tracks",
            stream_url="wss://www.example.com/websocket",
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
        assert_matches_type(ActionAnswerResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_answer(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.answer(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionAnswerResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_answer(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.answer(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionAnswerResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_answer(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.answer(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_bridge(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.bridge(
            call_control_id_to_bridge="call_control_id",
        )
        assert_matches_type(ActionBridgeResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_bridge_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.bridge(
            call_control_id_to_bridge="call_control_id",
            call_control_id_to_bridge_with="v3:MdI91X4lWFEs7IgbBEOT9M4AigoY08M0WWZFISt1Yw2axZ_IiE4pqg",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            hold_after_unbridge=True,
            mute_dtmf="opposite",
            park_after_unbridge="self",
            play_ringtone=True,
            prevent_double_bridge=True,
            queue="support",
            record="record-from-answer",
            record_channels="single",
            record_custom_file_name="my_recording_file_name",
            record_format="wav",
            record_max_length=1000,
            record_redaction=["pci", "pii"],
            record_timeout_secs=100,
            record_track="outbound",
            record_trim="trim-silence",
            ringtone="pl",
            video_room_context="Alice",
            video_room_id="0ccc7b54-4df3-4bca-a65a-3da1ecc777f0",
        )
        assert_matches_type(ActionBridgeResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_bridge(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.bridge(
            call_control_id_to_bridge="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionBridgeResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_bridge(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.bridge(
            call_control_id_to_bridge="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionBridgeResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_bridge(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(
            ValueError, match=r"Expected a non-empty value for `call_control_id_to_bridge` but received ''"
        ):
            await async_client.calls.actions.with_raw_response.bridge(
                call_control_id_to_bridge="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_enqueue(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.enqueue(
            call_control_id="call_control_id",
            queue_name="support",
        )
        assert_matches_type(ActionEnqueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_enqueue_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.enqueue(
            call_control_id="call_control_id",
            queue_name="support",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            keep_after_hangup=True,
            max_size=20,
            max_wait_time_secs=600,
        )
        assert_matches_type(ActionEnqueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_enqueue(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.enqueue(
            call_control_id="call_control_id",
            queue_name="support",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionEnqueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_enqueue(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.enqueue(
            call_control_id="call_control_id",
            queue_name="support",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionEnqueueResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_enqueue(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.enqueue(
                call_control_id="",
                queue_name="support",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_gather(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.gather(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_gather_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.gather(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            gather_id="my_gather_id",
            initial_timeout_millis=10000,
            inter_digit_timeout_millis=10000,
            maximum_digits=10,
            minimum_digits=1,
            terminating_digit="#",
            timeout_millis=60000,
            valid_digits="123",
        )
        assert_matches_type(ActionGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_gather(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.gather(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_gather(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.gather(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionGatherResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_gather(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.gather(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_gather_using_ai(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.gather_using_ai(
            call_control_id="call_control_id",
            parameters={
                "properties": "bar",
                "required": "bar",
                "type": "bar",
            },
        )
        assert_matches_type(ActionGatherUsingAIResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_gather_using_ai_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.gather_using_ai(
            call_control_id="call_control_id",
            parameters={
                "properties": "bar",
                "required": "bar",
                "type": "bar",
            },
            assistant={
                "instructions": "You are a friendly voice assistant.",
                "model": "Qwen/Qwen3-235B-A22B",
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
            },
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            gather_ended_speech="Thank you for providing the information.",
            greeting="Hello, can you tell me your age and where you live?",
            interruption_settings={"enable": True},
            language="en",
            message_history=[
                {
                    "content": "Hello, what's your name?",
                    "role": "assistant",
                },
                {
                    "content": "Hello, I'm John.",
                    "role": "user",
                },
            ],
            pronunciation_dict_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            send_message_history_updates=True,
            send_partial_results=True,
            timeout_millis=10000,
            transcription={
                "api_key_ref": "api_key_ref",
                "language": "language",
                "model": "distil-whisper/distil-large-v2",
            },
            user_response_timeout_ms=5000,
            voice="Telnyx.KokoroTTS.af",
            voice_settings={
                "type": "elevenlabs",
                "api_key_ref": "my_elevenlabs_api_key",
            },
        )
        assert_matches_type(ActionGatherUsingAIResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_gather_using_ai(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.gather_using_ai(
            call_control_id="call_control_id",
            parameters={
                "properties": "bar",
                "required": "bar",
                "type": "bar",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionGatherUsingAIResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_gather_using_ai(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.gather_using_ai(
            call_control_id="call_control_id",
            parameters={
                "properties": "bar",
                "required": "bar",
                "type": "bar",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionGatherUsingAIResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_gather_using_ai(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.gather_using_ai(
                call_control_id="",
                parameters={
                    "properties": "bar",
                    "required": "bar",
                    "type": "bar",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_gather_using_audio(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.gather_using_audio(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionGatherUsingAudioResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_gather_using_audio_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.gather_using_audio(
            call_control_id="call_control_id",
            audio_url="http://example.com/message.wav",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            inter_digit_timeout_millis=10000,
            invalid_audio_url="http://example.com/message.wav",
            invalid_media_name="my_media_uploaded_to_media_storage_api",
            maximum_digits=10,
            maximum_tries=3,
            media_name="my_media_uploaded_to_media_storage_api",
            minimum_digits=1,
            terminating_digit="#",
            timeout_millis=10000,
            valid_digits="123",
        )
        assert_matches_type(ActionGatherUsingAudioResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_gather_using_audio(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.gather_using_audio(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionGatherUsingAudioResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_gather_using_audio(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.gather_using_audio(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionGatherUsingAudioResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_gather_using_audio(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.gather_using_audio(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_gather_using_speak(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.gather_using_speak(
            call_control_id="call_control_id",
            payload="say this on call",
            voice="male",
        )
        assert_matches_type(ActionGatherUsingSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_gather_using_speak_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.gather_using_speak(
            call_control_id="call_control_id",
            payload="say this on call",
            voice="male",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            inter_digit_timeout_millis=10000,
            invalid_payload="say this on call",
            language="arb",
            maximum_digits=10,
            maximum_tries=3,
            minimum_digits=1,
            payload_type="text",
            service_level="premium",
            terminating_digit="#",
            timeout_millis=60000,
            valid_digits="123",
            voice_settings={
                "type": "elevenlabs",
                "api_key_ref": "my_elevenlabs_api_key",
            },
        )
        assert_matches_type(ActionGatherUsingSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_gather_using_speak(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.gather_using_speak(
            call_control_id="call_control_id",
            payload="say this on call",
            voice="male",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionGatherUsingSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_gather_using_speak(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.gather_using_speak(
            call_control_id="call_control_id",
            payload="say this on call",
            voice="male",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionGatherUsingSpeakResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_gather_using_speak(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.gather_using_speak(
                call_control_id="",
                payload="say this on call",
                voice="male",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_hangup(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.hangup(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionHangupResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_hangup_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.hangup(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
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
            reason="Call completed elsewhere",
        )
        assert_matches_type(ActionHangupResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_hangup(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.hangup(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionHangupResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_hangup(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.hangup(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionHangupResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_hangup(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.hangup(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_join_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.join_ai_assistant(
            call_control_id="call_control_id",
            conversation_id="v3:abc123",
            participant={
                "id": "v3:abc123def456",
                "role": "user",
            },
        )
        assert_matches_type(ActionJoinAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_join_ai_assistant_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.join_ai_assistant(
            call_control_id="call_control_id",
            conversation_id="v3:abc123",
            participant={
                "id": "v3:abc123def456",
                "role": "user",
                "name": "John Doe",
                "on_hangup": "continue_conversation",
            },
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionJoinAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_join_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.join_ai_assistant(
            call_control_id="call_control_id",
            conversation_id="v3:abc123",
            participant={
                "id": "v3:abc123def456",
                "role": "user",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionJoinAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_join_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.join_ai_assistant(
            call_control_id="call_control_id",
            conversation_id="v3:abc123",
            participant={
                "id": "v3:abc123def456",
                "role": "user",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionJoinAIAssistantResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_join_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.join_ai_assistant(
                call_control_id="",
                conversation_id="v3:abc123",
                participant={
                    "id": "v3:abc123def456",
                    "role": "user",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_leave_queue(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.leave_queue(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionLeaveQueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_leave_queue_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.leave_queue(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionLeaveQueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_leave_queue(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.leave_queue(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionLeaveQueueResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_leave_queue(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.leave_queue(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionLeaveQueueResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_leave_queue(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.leave_queue(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_pause_recording(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.pause_recording(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionPauseRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_pause_recording_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.pause_recording(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            recording_id="6e00ab49-9487-4364-8ad6-23965965afb2",
        )
        assert_matches_type(ActionPauseRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_pause_recording(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.pause_recording(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionPauseRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_pause_recording(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.pause_recording(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionPauseRecordingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_pause_recording(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.pause_recording(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_pay(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.pay(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionPayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_pay_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.pay(
            call_control_id="call_control_id",
            amount=10.5,
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            connector_name="Default",
            currency="USD",
            description="Order 12345",
            inter_digit_timeout_millis=5000,
            language="en-US",
            max_attempts=3,
            metadata={"order_id": "bar"},
            min_postal_code_length=5,
            parameters={"customer_id": "bar"},
            payment_method="credit-card",
            payment_token="tok_abc123",
            postal_code=False,
            prompts={
                "bank_account_number": "x",
                "bank_routing_number": "x",
                "expiration_date": "x",
                "payment_card_number": [
                    {
                        "text": "Please enter your card number.",
                        "attempt": "2 3",
                        "card_type": "amex",
                        "error_type": "invalid-card-number",
                    },
                    {
                        "text": "That card number was not accepted. Please try again.",
                        "attempt": "2 3",
                        "card_type": "amex",
                        "error_type": "invalid-card-number",
                    },
                ],
                "postal_code": "x",
                "security_code": "x",
            },
            service_level="service_level",
            timeout_millis=5000,
            transaction_type="charge",
            valid_card_types=["visa", "mastercard"],
            voice="female",
            voice_settings={"api_key_ref": "my_elevenlabs_api_key"},
        )
        assert_matches_type(ActionPayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_pay(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.pay(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionPayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_pay(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.pay(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionPayResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_pay(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.pay(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_refer(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.refer(
            call_control_id="call_control_id",
            sip_address="sip:username@sip.non-telnyx-address.com",
        )
        assert_matches_type(ActionReferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_refer_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.refer(
            call_control_id="call_control_id",
            sip_address="sip:username@sip.non-telnyx-address.com",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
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
            sip_auth_password="sip_auth_password",
            sip_auth_username="sip_auth_username",
            sip_headers=[
                {
                    "name": "User-to-User",
                    "value": "value",
                }
            ],
        )
        assert_matches_type(ActionReferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_refer(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.refer(
            call_control_id="call_control_id",
            sip_address="sip:username@sip.non-telnyx-address.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionReferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_refer(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.refer(
            call_control_id="call_control_id",
            sip_address="sip:username@sip.non-telnyx-address.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionReferResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_refer(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.refer(
                call_control_id="",
                sip_address="sip:username@sip.non-telnyx-address.com",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_reject(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.reject(
            call_control_id="call_control_id",
            cause="USER_BUSY",
        )
        assert_matches_type(ActionRejectResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_reject_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.reject(
            call_control_id="call_control_id",
            cause="USER_BUSY",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionRejectResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_reject(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.reject(
            call_control_id="call_control_id",
            cause="USER_BUSY",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionRejectResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_reject(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.reject(
            call_control_id="call_control_id",
            cause="USER_BUSY",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionRejectResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_reject(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.reject(
                call_control_id="",
                cause="USER_BUSY",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_resume_recording(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.resume_recording(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionResumeRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_resume_recording_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.resume_recording(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            recording_id="6e00ab49-9487-4364-8ad6-23965965afb2",
        )
        assert_matches_type(ActionResumeRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_resume_recording(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.resume_recording(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionResumeRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_resume_recording(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.resume_recording(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionResumeRecordingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_resume_recording(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.resume_recording(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_send_dtmf(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.send_dtmf(
            call_control_id="call_control_id",
            digits="1www2WABCDw9",
        )
        assert_matches_type(ActionSendDtmfResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_send_dtmf_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.send_dtmf(
            call_control_id="call_control_id",
            digits="1www2WABCDw9",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            duration_millis=500,
        )
        assert_matches_type(ActionSendDtmfResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_send_dtmf(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.send_dtmf(
            call_control_id="call_control_id",
            digits="1www2WABCDw9",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionSendDtmfResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_send_dtmf(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.send_dtmf(
            call_control_id="call_control_id",
            digits="1www2WABCDw9",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionSendDtmfResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_send_dtmf(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.send_dtmf(
                call_control_id="",
                digits="1www2WABCDw9",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_send_sip_info(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.send_sip_info(
            call_control_id="call_control_id",
            body='{"key": "value", "numValue": 100}',
            content_type="application/json",
        )
        assert_matches_type(ActionSendSipInfoResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_send_sip_info_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.send_sip_info(
            call_control_id="call_control_id",
            body='{"key": "value", "numValue": 100}',
            content_type="application/json",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionSendSipInfoResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_send_sip_info(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.send_sip_info(
            call_control_id="call_control_id",
            body='{"key": "value", "numValue": 100}',
            content_type="application/json",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionSendSipInfoResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_send_sip_info(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.send_sip_info(
            call_control_id="call_control_id",
            body='{"key": "value", "numValue": 100}',
            content_type="application/json",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionSendSipInfoResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_send_sip_info(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.send_sip_info(
                call_control_id="",
                body='{"key": "value", "numValue": 100}',
                content_type="application/json",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_speak(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.speak(
            call_control_id="call_control_id",
            payload="Say this on the call",
            voice="female",
        )
        assert_matches_type(ActionSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_speak_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.speak(
            call_control_id="call_control_id",
            payload="Say this on the call",
            voice="female",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            language="arb",
            loop="string",
            payload_type="text",
            service_level="basic",
            stop="current",
            target_legs="both",
            voice_settings={
                "type": "elevenlabs",
                "api_key_ref": "my_elevenlabs_api_key",
            },
        )
        assert_matches_type(ActionSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_speak(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.speak(
            call_control_id="call_control_id",
            payload="Say this on the call",
            voice="female",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionSpeakResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_speak(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.speak(
            call_control_id="call_control_id",
            payload="Say this on the call",
            voice="female",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionSpeakResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_speak(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.speak(
                call_control_id="",
                payload="Say this on the call",
                voice="female",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_ai_assistant(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_ai_assistant_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_ai_assistant(
            call_control_id="call_control_id",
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
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            greeting="Hello, can you tell me your age and where you live?",
            interruption_settings={"enable": True},
            message_history=[
                {
                    "content": "Hello, I would like some help.",
                    "role": "user",
                    "metadata": {"foo": "bar"},
                }
            ],
            participants=[
                {
                    "id": "v3:abc123def456",
                    "role": "user",
                    "name": "John Doe",
                    "on_hangup": "continue_conversation",
                }
            ],
            send_message_history_updates=True,
            transcription={
                "api_key_ref": "api_key_ref",
                "language": "language",
                "model": "distil-whisper/distil-large-v2",
            },
        )
        assert_matches_type(ActionStartAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_start_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.start_ai_assistant(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStartAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_start_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.start_ai_assistant(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStartAIAssistantResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_start_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.start_ai_assistant(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_conversation_relay(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_conversation_relay(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_conversation_relay_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_conversation_relay(
            call_control_id="call_control_id",
            assistant={
                "dynamic_variables": {
                    "customer_id": "12345",
                    "tier": "premium",
                }
            },
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            conversation_relay_dtmf_detection=True,
            conversation_relay_settings={
                "url": "wss://example.com/conversation-relay",
                "dtmf_detection": True,
                "events": ["speaker-events", "tokens-played"],
                "interruptible": "speech",
                "interruptible_greeting": "dtmf",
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
                    }
                ],
            },
            conversation_relay_url="wss://example.com/conversation-relay",
            custom_parameters={"customer_id": "bar"},
            dtmf_detection=True,
            events=["speaker-events", "tokens-played"],
            greeting="Hi! Ask me anything!",
            interruptible="speech",
            interruptible_greeting="dtmf",
            interruption_settings={
                "enable": True,
                "interruptible": "speech",
                "interruptible_greeting": "speech",
                "welcome_greeting_interruptible": "speech",
            },
            language="en-US",
            languages=[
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
                }
            ],
            provider="elevenlabs",
            structured_provider={
                "voice_id": "bar",
                "model_id": "bar",
            },
            transcription={"foo": "bar"},
            transcription_engine="Google",
            transcription_engine_config={
                "eager_eot_threshold": 0.5,
                "eot_threshold": 0.5,
                "interim_results": True,
            },
            tts_provider="telnyx",
            url="wss://example.com/conversation-relay",
            voice="Telnyx.KokoroTTS.af",
            voice_settings={
                "type": "elevenlabs",
                "api_key_ref": "my_elevenlabs_api_key",
                "background_audio": {
                    "type": "predefined_media",
                    "value": "office",
                    "volume": 0.5,
                },
            },
        )
        assert_matches_type(ActionStartConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_start_conversation_relay(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.start_conversation_relay(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStartConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_start_conversation_relay(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.start_conversation_relay(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStartConversationRelayResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_start_conversation_relay(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.start_conversation_relay(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_forking(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_forking(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_forking_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_forking(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            rx="udp:192.0.2.1:9000",
            stream_type="decrypted",
            tx="udp:192.0.2.1:9001",
        )
        assert_matches_type(ActionStartForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_start_forking(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.start_forking(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStartForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_start_forking(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.start_forking(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStartForkingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_start_forking(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.start_forking(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_noise_suppression(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_noise_suppression(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_noise_suppression_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_noise_suppression(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            direction="both",
            noise_suppression_engine="DeepFilterNet",
            noise_suppression_engine_config={
                "attenuation_limit": 100,
                "enhancement_level": 0.5,
                "family": "sparrow",
                "mode": "standard",
                "model": "krisp-viva-tel-v2.kef",
                "size": "l",
                "suppression_level": 50,
                "voice_gain": 1,
            },
        )
        assert_matches_type(ActionStartNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_start_noise_suppression(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.start_noise_suppression(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStartNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_start_noise_suppression(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.start_noise_suppression(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStartNoiseSuppressionResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_start_noise_suppression(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.start_noise_suppression(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_playback(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_playback(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_playback_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_playback(
            call_control_id="call_control_id",
            audio_type="wav",
            audio_url="http://www.example.com/sounds/greeting.wav",
            cache_audio=True,
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            loop="infinity",
            media_name="my_media_uploaded_to_media_storage_api",
            overlay=True,
            playback_content="SUQzAwAAAAADf1...",
            stop="current",
            target_legs="self",
        )
        assert_matches_type(ActionStartPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_start_playback(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.start_playback(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStartPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_start_playback(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.start_playback(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStartPlaybackResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_start_playback(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.start_playback(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_recording(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_recording(
            call_control_id="call_control_id",
            channels="single",
            format="wav",
        )
        assert_matches_type(ActionStartRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_recording_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_recording(
            call_control_id="call_control_id",
            channels="single",
            format="wav",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            custom_file_name="my_recording_file_name",
            max_length=0,
            play_beep=True,
            recording_track="outbound",
            redaction=["pci", "pii"],
            timeout_secs=0,
            transcription=True,
            transcription_engine="B",
            transcription_language="en-US",
            transcription_max_speaker_count=4,
            transcription_min_speaker_count=4,
            transcription_profanity_filter=True,
            transcription_speaker_diarization=True,
            trim="trim-silence",
        )
        assert_matches_type(ActionStartRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_start_recording(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.start_recording(
            call_control_id="call_control_id",
            channels="single",
            format="wav",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStartRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_start_recording(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.start_recording(
            call_control_id="call_control_id",
            channels="single",
            format="wav",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStartRecordingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_start_recording(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.start_recording(
                call_control_id="",
                channels="single",
                format="wav",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_siprec(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_siprec(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_siprec_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_siprec(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            connector_name="my-siprec-connector",
            include_metadata_custom_headers=True,
            secure=True,
            session_timeout_secs=900,
            sip_transport="tcp",
            siprec_track="both_tracks",
        )
        assert_matches_type(ActionStartSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_start_siprec(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.start_siprec(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStartSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_start_siprec(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.start_siprec(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStartSiprecResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_start_siprec(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.start_siprec(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_streaming(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_streaming(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_streaming_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_streaming(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            custom_parameters=[
                {
                    "name": "param1",
                    "value": "value1",
                },
                {
                    "name": "param2",
                    "value": "value2",
                },
            ],
            dialogflow_config={
                "analyze_sentiment": False,
                "partial_automated_agent_reply": False,
            },
            enable_dialogflow=False,
            enable_reconnect=True,
            stream_auth_token="your-auth-token",
            stream_bidirectional_codec="G722",
            stream_bidirectional_mode="rtp",
            stream_bidirectional_sampling_rate=16000,
            stream_bidirectional_target_legs="both",
            stream_codec="PCMA",
            stream_track="both_tracks",
            stream_url="wss://www.example.com/websocket",
        )
        assert_matches_type(ActionStartStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_start_streaming(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.start_streaming(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStartStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_start_streaming(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.start_streaming(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStartStreamingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_start_streaming(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.start_streaming(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_transcription(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_transcription(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStartTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_start_transcription_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.start_transcription(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            transcription_engine="Google",
            transcription_engine_config={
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
            transcription_tracks="both",
        )
        assert_matches_type(ActionStartTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_start_transcription(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.start_transcription(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStartTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_start_transcription(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.start_transcription(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStartTranscriptionResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_start_transcription(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.start_transcription(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_ai_assistant(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_ai_assistant_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_ai_assistant(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_ai_assistant(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopAIAssistantResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_ai_assistant(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopAIAssistantResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_ai_assistant(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_ai_assistant(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_conversation_relay(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_conversation_relay(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_conversation_relay_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_conversation_relay(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_conversation_relay(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_conversation_relay(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopConversationRelayResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_conversation_relay(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_conversation_relay(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopConversationRelayResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_conversation_relay(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_conversation_relay(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_forking(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_forking(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_forking_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_forking(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            stream_type="decrypted",
        )
        assert_matches_type(ActionStopForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_forking(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_forking(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopForkingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_forking(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_forking(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopForkingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_forking(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_forking(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_gather(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_gather(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_gather_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_gather(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_gather(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_gather(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopGatherResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_gather(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_gather(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopGatherResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_gather(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_gather(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_noise_suppression(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_noise_suppression(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_noise_suppression_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_noise_suppression(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_noise_suppression(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_noise_suppression(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopNoiseSuppressionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_noise_suppression(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_noise_suppression(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopNoiseSuppressionResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_noise_suppression(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_noise_suppression(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_playback(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_playback(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_playback_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_playback(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            overlay=False,
            stop="all",
        )
        assert_matches_type(ActionStopPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_playback(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_playback(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopPlaybackResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_playback(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_playback(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopPlaybackResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_playback(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_playback(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_recording(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_recording(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_recording_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_recording(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            recording_id="6e00ab49-9487-4364-8ad6-23965965afb2",
        )
        assert_matches_type(ActionStopRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_recording(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_recording(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopRecordingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_recording(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_recording(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopRecordingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_recording(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_recording(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_siprec(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_siprec(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_siprec_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_siprec(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_siprec(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_siprec(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopSiprecResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_siprec(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_siprec(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopSiprecResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_siprec(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_siprec(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_streaming(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_streaming(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_streaming_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_streaming(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
            stream_id="1edb94f9-7ef0-4150-b502-e0ebadfd9491",
        )
        assert_matches_type(ActionStopStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_streaming(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_streaming(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopStreamingResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_streaming(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_streaming(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopStreamingResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_streaming(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_streaming(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_transcription(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_transcription(
            call_control_id="call_control_id",
        )
        assert_matches_type(ActionStopTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_stop_transcription_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.stop_transcription(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
        )
        assert_matches_type(ActionStopTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_stop_transcription(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.stop_transcription(
            call_control_id="call_control_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionStopTranscriptionResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_stop_transcription(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.stop_transcription(
            call_control_id="call_control_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionStopTranscriptionResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_stop_transcription(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.stop_transcription(
                call_control_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_switch_supervisor_role(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.switch_supervisor_role(
            call_control_id="call_control_id",
            role="barge",
        )
        assert_matches_type(ActionSwitchSupervisorRoleResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_switch_supervisor_role(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.switch_supervisor_role(
            call_control_id="call_control_id",
            role="barge",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionSwitchSupervisorRoleResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_switch_supervisor_role(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.switch_supervisor_role(
            call_control_id="call_control_id",
            role="barge",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionSwitchSupervisorRoleResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_switch_supervisor_role(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.switch_supervisor_role(
                call_control_id="",
                role="barge",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_transfer(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.transfer(
            call_control_id="call_control_id",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        )
        assert_matches_type(ActionTransferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_transfer_with_all_params(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.transfer(
            call_control_id="call_control_id",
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
            audio_url="http://www.example.com/sounds/greeting.wav",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            command_id="891510ac-f3e4-11e8-af5b-de00688a4901",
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
            diversion="+18005550101",
            early_media=True,
            from_="+18005550101",
            from_display_name="Company Name",
            media_encryption="SRTP",
            media_name="my_media_uploaded_to_media_storage_api",
            mute_dtmf="opposite",
            park_after_unbridge="self",
            preferred_codecs="G722,PCMU,PCMA,G729,OPUS,VP8,H264",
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
            send_digits_on_answer="wwww200",
            sip_auth_password="password",
            sip_auth_username="username",
            sip_headers=[
                {
                    "name": "User-to-User",
                    "value": "value",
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
            target_leg_client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            time_limit_secs=60,
            timeout_secs=60,
            webhook_retries_policies={"call.answered": {"retries_ms": [1000, 2000, 5000]}},
            webhook_url="https://www.example.com/server-b/",
            webhook_url_method="POST",
            webhook_urls={
                "call.answered": ["https://www.example.com/webhooks/answered"],
                "call.hangup": ["https://www.example.com/webhooks/hangup"],
            },
            webhook_urls_method="POST",
        )
        assert_matches_type(ActionTransferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_transfer(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.transfer(
            call_control_id="call_control_id",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionTransferResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_transfer(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.transfer(
            call_control_id="call_control_id",
            to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionTransferResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_transfer(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.transfer(
                call_control_id="",
                to="+18005550100 or sip:username@sip.telnyx.com;secure=srtp",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_client_state(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.calls.actions.update_client_state(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
        )
        assert_matches_type(ActionUpdateClientStateResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update_client_state(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.calls.actions.with_raw_response.update_client_state(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(ActionUpdateClientStateResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update_client_state(self, async_client: AsyncTelnyx) -> None:
        async with async_client.calls.actions.with_streaming_response.update_client_state(
            call_control_id="call_control_id",
            client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(ActionUpdateClientStateResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update_client_state(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `call_control_id` but received ''"):
            await async_client.calls.actions.with_raw_response.update_client_state(
                call_control_id="",
                client_state="aGF2ZSBhIG5pY2UgZGF5ID1d",
            )
