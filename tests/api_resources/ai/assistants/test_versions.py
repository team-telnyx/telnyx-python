# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types.ai import (
    AssistantsList,
    InferenceEmbedding,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestVersions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Telnyx) -> None:
        version = client.ai.assistants.versions.retrieve(
            version_id="version_id",
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Telnyx) -> None:
        version = client.ai.assistants.versions.retrieve(
            version_id="version_id",
            assistant_id="assistant_id",
            include_mcp_servers=True,
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Telnyx) -> None:
        response = client.ai.assistants.versions.with_raw_response.retrieve(
            version_id="version_id",
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = response.parse()
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Telnyx) -> None:
        with client.ai.assistants.versions.with_streaming_response.retrieve(
            version_id="version_id",
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = response.parse()
            assert_matches_type(InferenceEmbedding, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.versions.with_raw_response.retrieve(
                version_id="version_id",
                assistant_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            client.ai.assistants.versions.with_raw_response.retrieve(
                version_id="",
                assistant_id="assistant_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Telnyx) -> None:
        version = client.ai.assistants.versions.update(
            version_id="version_id",
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Telnyx) -> None:
        version = client.ai.assistants.versions.update(
            version_id="version_id",
            assistant_id="assistant_id",
            a2a_agents=[
                {
                    "name": "billing_agent",
                    "url": "https://agents.example.com",
                    "async": True,
                    "headers": [
                        {
                            "name": "X-Api-Key",
                            "value": "{{#integration_secret}}my_agent_api_key{{/integration_secret}}",
                        }
                    ],
                    "messages": [
                        {
                            "content": "x",
                            "type": "request_start",
                            "timing_ms": 100,
                        }
                    ],
                    "poll_interval_ms": 500,
                    "timeout_ms": 30000,
                }
            ],
            avatar_settings={
                "avatar_id": "elena",
                "model": "foxtrot-1",
                "provider": "telnyx",
                "background_color": "#1F1F1F",
                "background_id": "office",
            },
            conversation_flow={
                "nodes": [
                    {
                        "id": "n_intake",
                        "instructions": "Greet the caller and ask what they're calling about.",
                        "external_llm": {
                            "base_url": "base_url",
                            "model": "model",
                            "authentication_method": "token",
                            "certificate_ref": "certificate_ref",
                            "extra_headers": {"foo": ">Q0]"},
                            "forward_metadata": True,
                            "llm_api_key_ref": "llm_api_key_ref",
                            "token_retrieval_url": "token_retrieval_url",
                        },
                        "instructions_mode": "replace",
                        "llm_api_key_ref": "my-key-ref",
                        "model": "moonshotai/Kimi-K2.6",
                        "name": "Intake",
                        "position": {
                            "x": 120,
                            "y": 80,
                        },
                        "shared_tool_ids": ["tool-faq-kb"],
                        "tools_mode": "replace",
                        "transcription": {
                            "api_key_ref": "api_key_ref",
                            "challenger": {
                                "model": "deepgram/nova-3",
                                "language": "en",
                                "rule": "best_turn",
                                "settings": {
                                    "context": "context",
                                    "eager_eot_threshold": 0.3,
                                    "enable_endpoint_detection": True,
                                    "end_of_turn_confidence_threshold": 0,
                                    "eot_threshold": 0.5,
                                    "eot_timeout_ms": 500,
                                    "interim_results": True,
                                    "keyterm": "keyterm",
                                    "language_hints": ["string"],
                                    "max_endpoint_delay_ms": 500,
                                    "max_turn_silence": 100,
                                    "min_turn_silence": 100,
                                    "numerals": True,
                                    "prompt": "prompt",
                                    "remove_disfluencies": True,
                                    "smart_format": True,
                                },
                            },
                            "fallback_models": [
                                {
                                    "model": "deepgram/nova-3",
                                    "language": "en",
                                    "settings": {
                                        "context": "context",
                                        "eager_eot_threshold": 0.3,
                                        "enable_endpoint_detection": True,
                                        "end_of_turn_confidence_threshold": 0,
                                        "eot_threshold": 0.5,
                                        "eot_timeout_ms": 500,
                                        "interim_results": True,
                                        "keyterm": "Telnyx,VoIP,SIP",
                                        "language_hints": ["string"],
                                        "max_endpoint_delay_ms": 500,
                                        "max_turn_silence": 100,
                                        "min_turn_silence": 100,
                                        "numerals": True,
                                        "prompt": "prompt",
                                        "remove_disfluencies": True,
                                        "smart_format": True,
                                    },
                                },
                                {
                                    "model": "soniox/stt-rt-v5",
                                    "language": "en",
                                    "settings": {
                                        "context": "Telnyx,VoIP,SIP",
                                        "eager_eot_threshold": 0.3,
                                        "enable_endpoint_detection": True,
                                        "end_of_turn_confidence_threshold": 0,
                                        "eot_threshold": 0.5,
                                        "eot_timeout_ms": 500,
                                        "interim_results": True,
                                        "keyterm": "keyterm",
                                        "language_hints": ["string"],
                                        "max_endpoint_delay_ms": 500,
                                        "max_turn_silence": 100,
                                        "min_turn_silence": 100,
                                        "numerals": True,
                                        "prompt": "prompt",
                                        "remove_disfluencies": True,
                                        "smart_format": True,
                                    },
                                },
                            ],
                            "language": "language",
                            "model": "my-whisper-engine/large-v3",
                            "region": "region",
                            "settings": {
                                "context": "context",
                                "eager_eot_threshold": 0.3,
                                "enable_endpoint_detection": True,
                                "end_of_turn_confidence_threshold": 0,
                                "eot_threshold": 0.5,
                                "eot_timeout_ms": 500,
                                "interim_results": True,
                                "keyterm": "keyterm",
                                "language_hints": ["string"],
                                "max_endpoint_delay_ms": 500,
                                "max_turn_silence": 100,
                                "min_turn_silence": 100,
                                "numerals": True,
                                "prompt": "prompt",
                                "remove_disfluencies": True,
                                "smart_format": True,
                            },
                        },
                        "type": "prompt",
                        "voice_settings": {
                            "voice": "voice",
                            "api_key_ref": "api_key_ref",
                            "background_audio": {
                                "type": "predefined_media",
                                "value": "silence",
                                "volume": 0.1,
                            },
                            "expressive_mode": True,
                            "language": "language",
                            "language_boost": "auto",
                            "language_voices": [
                                {
                                    "language": "se",
                                    "voice": "voice",
                                    "api_key_ref": "api_key_ref",
                                    "expressive_mode": True,
                                    "language_boost": "auto",
                                    "region": "global",
                                    "repetition_penalty": 1,
                                    "similarity_boost": 0,
                                    "style": 0,
                                    "temperature": 0,
                                    "top_p": 1,
                                    "use_speaker_boost": True,
                                    "voice_speed": 1,
                                }
                            ],
                            "similarity_boost": 0,
                            "style": 0,
                            "temperature": 0,
                            "tool_call_audio": {
                                "type": "predefined_media",
                                "value": "typing",
                                "volume": 0.5,
                            },
                            "use_speaker_boost": True,
                            "voice_speed": 0,
                        },
                    },
                    {
                        "id": "n_billing",
                        "instructions": "Focus on billing questions. Look up the caller's latest invoice with the billing tool before answering.",
                        "external_llm": {
                            "base_url": "base_url",
                            "model": "model",
                            "authentication_method": "token",
                            "certificate_ref": "certificate_ref",
                            "extra_headers": {"foo": ">Q0]"},
                            "forward_metadata": True,
                            "llm_api_key_ref": "llm_api_key_ref",
                            "token_retrieval_url": "token_retrieval_url",
                        },
                        "instructions_mode": "append",
                        "llm_api_key_ref": "my-key-ref",
                        "model": "moonshotai/Kimi-K2.6",
                        "name": "Billing",
                        "position": {
                            "x": 420,
                            "y": 80,
                        },
                        "shared_tool_ids": ["tool-billing-lookup"],
                        "tools_mode": "append",
                        "transcription": {
                            "api_key_ref": "api_key_ref",
                            "challenger": {
                                "model": "deepgram/nova-3",
                                "language": "en",
                                "rule": "best_turn",
                                "settings": {
                                    "context": "context",
                                    "eager_eot_threshold": 0.3,
                                    "enable_endpoint_detection": True,
                                    "end_of_turn_confidence_threshold": 0,
                                    "eot_threshold": 0.5,
                                    "eot_timeout_ms": 500,
                                    "interim_results": True,
                                    "keyterm": "keyterm",
                                    "language_hints": ["string"],
                                    "max_endpoint_delay_ms": 500,
                                    "max_turn_silence": 100,
                                    "min_turn_silence": 100,
                                    "numerals": True,
                                    "prompt": "prompt",
                                    "remove_disfluencies": True,
                                    "smart_format": True,
                                },
                            },
                            "fallback_models": [
                                {
                                    "model": "deepgram/nova-3",
                                    "language": "en",
                                    "settings": {
                                        "context": "context",
                                        "eager_eot_threshold": 0.3,
                                        "enable_endpoint_detection": True,
                                        "end_of_turn_confidence_threshold": 0,
                                        "eot_threshold": 0.5,
                                        "eot_timeout_ms": 500,
                                        "interim_results": True,
                                        "keyterm": "Telnyx,VoIP,SIP",
                                        "language_hints": ["string"],
                                        "max_endpoint_delay_ms": 500,
                                        "max_turn_silence": 100,
                                        "min_turn_silence": 100,
                                        "numerals": True,
                                        "prompt": "prompt",
                                        "remove_disfluencies": True,
                                        "smart_format": True,
                                    },
                                },
                                {
                                    "model": "soniox/stt-rt-v5",
                                    "language": "en",
                                    "settings": {
                                        "context": "Telnyx,VoIP,SIP",
                                        "eager_eot_threshold": 0.3,
                                        "enable_endpoint_detection": True,
                                        "end_of_turn_confidence_threshold": 0,
                                        "eot_threshold": 0.5,
                                        "eot_timeout_ms": 500,
                                        "interim_results": True,
                                        "keyterm": "keyterm",
                                        "language_hints": ["string"],
                                        "max_endpoint_delay_ms": 500,
                                        "max_turn_silence": 100,
                                        "min_turn_silence": 100,
                                        "numerals": True,
                                        "prompt": "prompt",
                                        "remove_disfluencies": True,
                                        "smart_format": True,
                                    },
                                },
                            ],
                            "language": "language",
                            "model": "my-whisper-engine/large-v3",
                            "region": "region",
                            "settings": {
                                "context": "context",
                                "eager_eot_threshold": 0.3,
                                "enable_endpoint_detection": True,
                                "end_of_turn_confidence_threshold": 0,
                                "eot_threshold": 0.5,
                                "eot_timeout_ms": 500,
                                "interim_results": True,
                                "keyterm": "keyterm",
                                "language_hints": ["string"],
                                "max_endpoint_delay_ms": 500,
                                "max_turn_silence": 100,
                                "min_turn_silence": 100,
                                "numerals": True,
                                "prompt": "prompt",
                                "remove_disfluencies": True,
                                "smart_format": True,
                            },
                        },
                        "type": "prompt",
                        "voice_settings": {
                            "voice": "voice",
                            "api_key_ref": "api_key_ref",
                            "background_audio": {
                                "type": "predefined_media",
                                "value": "silence",
                                "volume": 0.1,
                            },
                            "expressive_mode": True,
                            "language": "language",
                            "language_boost": "auto",
                            "language_voices": [
                                {
                                    "language": "se",
                                    "voice": "voice",
                                    "api_key_ref": "api_key_ref",
                                    "expressive_mode": True,
                                    "language_boost": "auto",
                                    "region": "global",
                                    "repetition_penalty": 1,
                                    "similarity_boost": 0,
                                    "style": 0,
                                    "temperature": 0,
                                    "top_p": 1,
                                    "use_speaker_boost": True,
                                    "voice_speed": 1,
                                }
                            ],
                            "similarity_boost": 0,
                            "style": 0,
                            "temperature": 0,
                            "tool_call_audio": {
                                "type": "predefined_media",
                                "value": "typing",
                                "volume": 0.5,
                            },
                            "use_speaker_boost": True,
                            "voice_speed": 0,
                        },
                    },
                ],
                "start_node_id": "n_intake",
                "edges": [
                    {
                        "id": "e_intake_to_billing",
                        "condition": {
                            "prompt": "The caller is asking about a bill or charge.",
                            "type": "llm",
                        },
                        "start_node_id": "n_intake",
                        "target": {
                            "node_id": "n_billing",
                            "type": "node",
                        },
                    },
                    {
                        "id": "e_intake_to_escalation_assistant",
                        "condition": {
                            "prompt": "The caller has explicitly asked for a human.",
                            "type": "llm",
                        },
                        "start_node_id": "n_intake",
                        "target": {
                            "assistant_id": "assistant-human-handoff",
                            "type": "assistant",
                            "position": {
                                "x": 600,
                                "y": 80,
                            },
                            "voice_mode": "distinct",
                        },
                    },
                ],
            },
            delegation_settings={
                "enabled": True,
                "external_llm": {
                    "base_url": "base_url",
                    "model": "model",
                    "authentication_method": "token",
                    "certificate_ref": "certificate_ref",
                    "extra_headers": {"foo": ">Q0]"},
                    "forward_metadata": True,
                    "llm_api_key_ref": "llm_api_key_ref",
                    "token_retrieval_url": "token_retrieval_url",
                },
                "instructions": "instructions",
                "llm_api_key_ref": "llm_api_key_ref",
                "mode": "telnyx",
                "model": "model",
                "speak_results": True,
            },
            description="description",
            dynamic_variables={"foo": "bar"},
            dynamic_variables_webhook_timeout_ms=1,
            dynamic_variables_webhook_url="dynamic_variables_webhook_url",
            enabled_features=["telephony"],
            external_llm={
                "base_url": "base_url",
                "model": "model",
                "authentication_method": "token",
                "certificate_ref": "certificate_ref",
                "extra_headers": {"foo": ">Q0]"},
                "forward_metadata": True,
                "llm_api_key_ref": "llm_api_key_ref",
                "token_retrieval_url": "token_retrieval_url",
            },
            fallback_config={
                "external_llm": {
                    "base_url": "base_url",
                    "model": "model",
                    "authentication_method": "token",
                    "certificate_ref": "certificate_ref",
                    "extra_headers": {"foo": ">Q0]"},
                    "forward_metadata": True,
                    "llm_api_key_ref": "llm_api_key_ref",
                    "token_retrieval_url": "token_retrieval_url",
                },
                "llm_api_key_ref": "llm_api_key_ref",
                "model": "model",
            },
            greeting="greeting",
            insight_settings={
                "insight_group_id": "insight_group_id",
                "model": "zai-org/GLM-5.3-Flash",
            },
            instructions="instructions",
            integrations=[
                {
                    "integration_id": "integration_id",
                    "allowed_list": ["string"],
                }
            ],
            interruption_settings={
                "disable_greeting_interruption": True,
                "enable": True,
                "interrupt_prediction_threshold": 0,
                "start_speaking_plan": {
                    "transcription_endpointing_plan": {
                        "on_no_punctuation_seconds": 0,
                        "on_number_seconds": 0,
                        "on_punctuation_seconds": 0,
                    },
                    "wait_seconds": 0,
                },
            },
            llm_api_key_ref="llm_api_key_ref",
            mcp_servers=[
                {
                    "id": "id",
                    "allowed_tools": ["string"],
                }
            ],
            messaging_settings={
                "conversation_inactivity_minutes": 1,
                "default_messaging_profile_id": "default_messaging_profile_id",
                "delivery_status_webhook_url": "delivery_status_webhook_url",
            },
            model="model",
            name="name",
            observability_settings={
                "host": "host",
                "prompt_label": "prompt_label",
                "prompt_name": "prompt_name",
                "prompt_sync": "enabled",
                "prompt_version": 1,
                "public_key_ref": "public_key_ref",
                "secret_key_ref": "secret_key_ref",
                "status": "enabled",
            },
            post_conversation_settings={"enabled": True},
            privacy_settings={
                "data_retention": True,
                "in_transit_data_locality": True,
                "pii_redaction": "disabled",
            },
            tags=["string"],
            telephony_settings={
                "conversation_ended_full_history": True,
                "default_texml_app_id": "default_texml_app_id",
                "disable_dtmf": True,
                "fallback_destination": "fallback_destination",
                "greeting_delay_ms": 0,
                "noise_suppression": "aicoustics",
                "noise_suppression_config": {
                    "attenuation_limit": 0,
                    "enhancement_level": 0,
                    "family": "quail",
                    "mode": "advanced",
                    "size": "vf",
                },
                "recording_settings": {
                    "channels": "single",
                    "enabled": True,
                    "format": "wav",
                    "redaction": ["pci", "pii"],
                    "stop_on_conversation_end": True,
                },
                "send_conversation_message_events": True,
                "send_message_history_updates": True,
                "supports_unauthenticated_web_calls": True,
                "time_limit_secs": 30,
                "user_idle_reply_secs": 0,
                "user_idle_timeout_secs": 10,
                "voicemail_detection": {
                    "on_voicemail_detected": {
                        "action": "stop_assistant",
                        "voicemail_message": {
                            "message": "message",
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                    }
                },
            },
            tool_ids=["string"],
            tools=[
                {
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                    },
                    "type": "function",
                }
            ],
            transcription={
                "api_key_ref": "api_key_ref",
                "challenger": {
                    "model": "deepgram/nova-3",
                    "language": "en",
                    "rule": "best_turn",
                    "settings": {
                        "context": "context",
                        "eager_eot_threshold": 0.3,
                        "enable_endpoint_detection": True,
                        "end_of_turn_confidence_threshold": 0,
                        "eot_threshold": 0.5,
                        "eot_timeout_ms": 500,
                        "interim_results": True,
                        "keyterm": "keyterm",
                        "language_hints": ["string"],
                        "max_endpoint_delay_ms": 500,
                        "max_turn_silence": 100,
                        "min_turn_silence": 100,
                        "numerals": True,
                        "prompt": "prompt",
                        "remove_disfluencies": True,
                        "smart_format": True,
                    },
                },
                "fallback_models": [
                    {
                        "model": "deepgram/nova-3",
                        "language": "en",
                        "settings": {
                            "context": "context",
                            "eager_eot_threshold": 0.3,
                            "enable_endpoint_detection": True,
                            "end_of_turn_confidence_threshold": 0,
                            "eot_threshold": 0.5,
                            "eot_timeout_ms": 500,
                            "interim_results": True,
                            "keyterm": "Telnyx,VoIP,SIP",
                            "language_hints": ["string"],
                            "max_endpoint_delay_ms": 500,
                            "max_turn_silence": 100,
                            "min_turn_silence": 100,
                            "numerals": True,
                            "prompt": "prompt",
                            "remove_disfluencies": True,
                            "smart_format": True,
                        },
                    },
                    {
                        "model": "soniox/stt-rt-v5",
                        "language": "en",
                        "settings": {
                            "context": "Telnyx,VoIP,SIP",
                            "eager_eot_threshold": 0.3,
                            "enable_endpoint_detection": True,
                            "end_of_turn_confidence_threshold": 0,
                            "eot_threshold": 0.5,
                            "eot_timeout_ms": 500,
                            "interim_results": True,
                            "keyterm": "keyterm",
                            "language_hints": ["string"],
                            "max_endpoint_delay_ms": 500,
                            "max_turn_silence": 100,
                            "min_turn_silence": 100,
                            "numerals": True,
                            "prompt": "prompt",
                            "remove_disfluencies": True,
                            "smart_format": True,
                        },
                    },
                ],
                "language": "language",
                "model": "my-whisper-engine/large-v3",
                "region": "region",
                "settings": {
                    "context": "context",
                    "eager_eot_threshold": 0.3,
                    "enable_endpoint_detection": True,
                    "end_of_turn_confidence_threshold": 0,
                    "eot_threshold": 0.5,
                    "eot_timeout_ms": 500,
                    "interim_results": True,
                    "keyterm": "keyterm",
                    "language_hints": ["string"],
                    "max_endpoint_delay_ms": 500,
                    "max_turn_silence": 100,
                    "min_turn_silence": 100,
                    "numerals": True,
                    "prompt": "prompt",
                    "remove_disfluencies": True,
                    "smart_format": True,
                },
            },
            version_name="version_name",
            voice_settings={
                "voice": "voice",
                "api_key_ref": "api_key_ref",
                "background_audio": {
                    "type": "predefined_media",
                    "value": "silence",
                    "volume": 0.1,
                },
                "expressive_mode": True,
                "language": "language",
                "language_boost": "auto",
                "language_voices": [
                    {
                        "language": "se",
                        "voice": "voice",
                        "api_key_ref": "api_key_ref",
                        "expressive_mode": True,
                        "language_boost": "auto",
                        "region": "global",
                        "repetition_penalty": 1,
                        "similarity_boost": 0,
                        "style": 0,
                        "temperature": 0,
                        "top_p": 1,
                        "use_speaker_boost": True,
                        "voice_speed": 1,
                    }
                ],
                "similarity_boost": 0,
                "style": 0,
                "temperature": 0,
                "tool_call_audio": {
                    "type": "predefined_media",
                    "value": "typing",
                    "volume": 0.5,
                },
                "use_speaker_boost": True,
                "voice_speed": 0,
            },
            websocket_settings={
                "auth_ref": "auth_ref",
                "enabled": True,
                "url": "url",
            },
            widget_settings={
                "agent_thinking_text": "agent_thinking_text",
                "audio_visualizer_config": {
                    "color": "verdant",
                    "preset": "preset",
                },
                "default_state": "expanded",
                "give_feedback_url": "give_feedback_url",
                "logo_icon_url": "logo_icon_url",
                "position": "fixed",
                "report_issue_url": "report_issue_url",
                "speak_to_interrupt_text": "speak_to_interrupt_text",
                "start_call_text": "start_call_text",
                "theme": "light",
                "view_history_url": "view_history_url",
            },
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Telnyx) -> None:
        response = client.ai.assistants.versions.with_raw_response.update(
            version_id="version_id",
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = response.parse()
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Telnyx) -> None:
        with client.ai.assistants.versions.with_streaming_response.update(
            version_id="version_id",
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = response.parse()
            assert_matches_type(InferenceEmbedding, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.versions.with_raw_response.update(
                version_id="version_id",
                assistant_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            client.ai.assistants.versions.with_raw_response.update(
                version_id="",
                assistant_id="assistant_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        version = client.ai.assistants.versions.list(
            "assistant_id",
        )
        assert_matches_type(AssistantsList, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.ai.assistants.versions.with_raw_response.list(
            "assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = response.parse()
        assert_matches_type(AssistantsList, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.ai.assistants.versions.with_streaming_response.list(
            "assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = response.parse()
            assert_matches_type(AssistantsList, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.versions.with_raw_response.list(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        version = client.ai.assistants.versions.delete(
            version_id="version_id",
            assistant_id="assistant_id",
        )
        assert version is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.ai.assistants.versions.with_raw_response.delete(
            version_id="version_id",
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = response.parse()
        assert version is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.ai.assistants.versions.with_streaming_response.delete(
            version_id="version_id",
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = response.parse()
            assert version is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.versions.with_raw_response.delete(
                version_id="version_id",
                assistant_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            client.ai.assistants.versions.with_raw_response.delete(
                version_id="",
                assistant_id="assistant_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_promote(self, client: Telnyx) -> None:
        version = client.ai.assistants.versions.promote(
            version_id="version_id",
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_promote(self, client: Telnyx) -> None:
        response = client.ai.assistants.versions.with_raw_response.promote(
            version_id="version_id",
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = response.parse()
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_promote(self, client: Telnyx) -> None:
        with client.ai.assistants.versions.with_streaming_response.promote(
            version_id="version_id",
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = response.parse()
            assert_matches_type(InferenceEmbedding, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_promote(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.versions.with_raw_response.promote(
                version_id="version_id",
                assistant_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            client.ai.assistants.versions.with_raw_response.promote(
                version_id="",
                assistant_id="assistant_id",
            )


class TestAsyncVersions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncTelnyx) -> None:
        version = await async_client.ai.assistants.versions.retrieve(
            version_id="version_id",
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncTelnyx) -> None:
        version = await async_client.ai.assistants.versions.retrieve(
            version_id="version_id",
            assistant_id="assistant_id",
            include_mcp_servers=True,
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.versions.with_raw_response.retrieve(
            version_id="version_id",
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = await response.parse()
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.versions.with_streaming_response.retrieve(
            version_id="version_id",
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = await response.parse()
            assert_matches_type(InferenceEmbedding, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.versions.with_raw_response.retrieve(
                version_id="version_id",
                assistant_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            await async_client.ai.assistants.versions.with_raw_response.retrieve(
                version_id="",
                assistant_id="assistant_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncTelnyx) -> None:
        version = await async_client.ai.assistants.versions.update(
            version_id="version_id",
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncTelnyx) -> None:
        version = await async_client.ai.assistants.versions.update(
            version_id="version_id",
            assistant_id="assistant_id",
            a2a_agents=[
                {
                    "name": "billing_agent",
                    "url": "https://agents.example.com",
                    "async": True,
                    "headers": [
                        {
                            "name": "X-Api-Key",
                            "value": "{{#integration_secret}}my_agent_api_key{{/integration_secret}}",
                        }
                    ],
                    "messages": [
                        {
                            "content": "x",
                            "type": "request_start",
                            "timing_ms": 100,
                        }
                    ],
                    "poll_interval_ms": 500,
                    "timeout_ms": 30000,
                }
            ],
            avatar_settings={
                "avatar_id": "elena",
                "model": "foxtrot-1",
                "provider": "telnyx",
                "background_color": "#1F1F1F",
                "background_id": "office",
            },
            conversation_flow={
                "nodes": [
                    {
                        "id": "n_intake",
                        "instructions": "Greet the caller and ask what they're calling about.",
                        "external_llm": {
                            "base_url": "base_url",
                            "model": "model",
                            "authentication_method": "token",
                            "certificate_ref": "certificate_ref",
                            "extra_headers": {"foo": ">Q0]"},
                            "forward_metadata": True,
                            "llm_api_key_ref": "llm_api_key_ref",
                            "token_retrieval_url": "token_retrieval_url",
                        },
                        "instructions_mode": "replace",
                        "llm_api_key_ref": "my-key-ref",
                        "model": "moonshotai/Kimi-K2.6",
                        "name": "Intake",
                        "position": {
                            "x": 120,
                            "y": 80,
                        },
                        "shared_tool_ids": ["tool-faq-kb"],
                        "tools_mode": "replace",
                        "transcription": {
                            "api_key_ref": "api_key_ref",
                            "challenger": {
                                "model": "deepgram/nova-3",
                                "language": "en",
                                "rule": "best_turn",
                                "settings": {
                                    "context": "context",
                                    "eager_eot_threshold": 0.3,
                                    "enable_endpoint_detection": True,
                                    "end_of_turn_confidence_threshold": 0,
                                    "eot_threshold": 0.5,
                                    "eot_timeout_ms": 500,
                                    "interim_results": True,
                                    "keyterm": "keyterm",
                                    "language_hints": ["string"],
                                    "max_endpoint_delay_ms": 500,
                                    "max_turn_silence": 100,
                                    "min_turn_silence": 100,
                                    "numerals": True,
                                    "prompt": "prompt",
                                    "remove_disfluencies": True,
                                    "smart_format": True,
                                },
                            },
                            "fallback_models": [
                                {
                                    "model": "deepgram/nova-3",
                                    "language": "en",
                                    "settings": {
                                        "context": "context",
                                        "eager_eot_threshold": 0.3,
                                        "enable_endpoint_detection": True,
                                        "end_of_turn_confidence_threshold": 0,
                                        "eot_threshold": 0.5,
                                        "eot_timeout_ms": 500,
                                        "interim_results": True,
                                        "keyterm": "Telnyx,VoIP,SIP",
                                        "language_hints": ["string"],
                                        "max_endpoint_delay_ms": 500,
                                        "max_turn_silence": 100,
                                        "min_turn_silence": 100,
                                        "numerals": True,
                                        "prompt": "prompt",
                                        "remove_disfluencies": True,
                                        "smart_format": True,
                                    },
                                },
                                {
                                    "model": "soniox/stt-rt-v5",
                                    "language": "en",
                                    "settings": {
                                        "context": "Telnyx,VoIP,SIP",
                                        "eager_eot_threshold": 0.3,
                                        "enable_endpoint_detection": True,
                                        "end_of_turn_confidence_threshold": 0,
                                        "eot_threshold": 0.5,
                                        "eot_timeout_ms": 500,
                                        "interim_results": True,
                                        "keyterm": "keyterm",
                                        "language_hints": ["string"],
                                        "max_endpoint_delay_ms": 500,
                                        "max_turn_silence": 100,
                                        "min_turn_silence": 100,
                                        "numerals": True,
                                        "prompt": "prompt",
                                        "remove_disfluencies": True,
                                        "smart_format": True,
                                    },
                                },
                            ],
                            "language": "language",
                            "model": "my-whisper-engine/large-v3",
                            "region": "region",
                            "settings": {
                                "context": "context",
                                "eager_eot_threshold": 0.3,
                                "enable_endpoint_detection": True,
                                "end_of_turn_confidence_threshold": 0,
                                "eot_threshold": 0.5,
                                "eot_timeout_ms": 500,
                                "interim_results": True,
                                "keyterm": "keyterm",
                                "language_hints": ["string"],
                                "max_endpoint_delay_ms": 500,
                                "max_turn_silence": 100,
                                "min_turn_silence": 100,
                                "numerals": True,
                                "prompt": "prompt",
                                "remove_disfluencies": True,
                                "smart_format": True,
                            },
                        },
                        "type": "prompt",
                        "voice_settings": {
                            "voice": "voice",
                            "api_key_ref": "api_key_ref",
                            "background_audio": {
                                "type": "predefined_media",
                                "value": "silence",
                                "volume": 0.1,
                            },
                            "expressive_mode": True,
                            "language": "language",
                            "language_boost": "auto",
                            "language_voices": [
                                {
                                    "language": "se",
                                    "voice": "voice",
                                    "api_key_ref": "api_key_ref",
                                    "expressive_mode": True,
                                    "language_boost": "auto",
                                    "region": "global",
                                    "repetition_penalty": 1,
                                    "similarity_boost": 0,
                                    "style": 0,
                                    "temperature": 0,
                                    "top_p": 1,
                                    "use_speaker_boost": True,
                                    "voice_speed": 1,
                                }
                            ],
                            "similarity_boost": 0,
                            "style": 0,
                            "temperature": 0,
                            "tool_call_audio": {
                                "type": "predefined_media",
                                "value": "typing",
                                "volume": 0.5,
                            },
                            "use_speaker_boost": True,
                            "voice_speed": 0,
                        },
                    },
                    {
                        "id": "n_billing",
                        "instructions": "Focus on billing questions. Look up the caller's latest invoice with the billing tool before answering.",
                        "external_llm": {
                            "base_url": "base_url",
                            "model": "model",
                            "authentication_method": "token",
                            "certificate_ref": "certificate_ref",
                            "extra_headers": {"foo": ">Q0]"},
                            "forward_metadata": True,
                            "llm_api_key_ref": "llm_api_key_ref",
                            "token_retrieval_url": "token_retrieval_url",
                        },
                        "instructions_mode": "append",
                        "llm_api_key_ref": "my-key-ref",
                        "model": "moonshotai/Kimi-K2.6",
                        "name": "Billing",
                        "position": {
                            "x": 420,
                            "y": 80,
                        },
                        "shared_tool_ids": ["tool-billing-lookup"],
                        "tools_mode": "append",
                        "transcription": {
                            "api_key_ref": "api_key_ref",
                            "challenger": {
                                "model": "deepgram/nova-3",
                                "language": "en",
                                "rule": "best_turn",
                                "settings": {
                                    "context": "context",
                                    "eager_eot_threshold": 0.3,
                                    "enable_endpoint_detection": True,
                                    "end_of_turn_confidence_threshold": 0,
                                    "eot_threshold": 0.5,
                                    "eot_timeout_ms": 500,
                                    "interim_results": True,
                                    "keyterm": "keyterm",
                                    "language_hints": ["string"],
                                    "max_endpoint_delay_ms": 500,
                                    "max_turn_silence": 100,
                                    "min_turn_silence": 100,
                                    "numerals": True,
                                    "prompt": "prompt",
                                    "remove_disfluencies": True,
                                    "smart_format": True,
                                },
                            },
                            "fallback_models": [
                                {
                                    "model": "deepgram/nova-3",
                                    "language": "en",
                                    "settings": {
                                        "context": "context",
                                        "eager_eot_threshold": 0.3,
                                        "enable_endpoint_detection": True,
                                        "end_of_turn_confidence_threshold": 0,
                                        "eot_threshold": 0.5,
                                        "eot_timeout_ms": 500,
                                        "interim_results": True,
                                        "keyterm": "Telnyx,VoIP,SIP",
                                        "language_hints": ["string"],
                                        "max_endpoint_delay_ms": 500,
                                        "max_turn_silence": 100,
                                        "min_turn_silence": 100,
                                        "numerals": True,
                                        "prompt": "prompt",
                                        "remove_disfluencies": True,
                                        "smart_format": True,
                                    },
                                },
                                {
                                    "model": "soniox/stt-rt-v5",
                                    "language": "en",
                                    "settings": {
                                        "context": "Telnyx,VoIP,SIP",
                                        "eager_eot_threshold": 0.3,
                                        "enable_endpoint_detection": True,
                                        "end_of_turn_confidence_threshold": 0,
                                        "eot_threshold": 0.5,
                                        "eot_timeout_ms": 500,
                                        "interim_results": True,
                                        "keyterm": "keyterm",
                                        "language_hints": ["string"],
                                        "max_endpoint_delay_ms": 500,
                                        "max_turn_silence": 100,
                                        "min_turn_silence": 100,
                                        "numerals": True,
                                        "prompt": "prompt",
                                        "remove_disfluencies": True,
                                        "smart_format": True,
                                    },
                                },
                            ],
                            "language": "language",
                            "model": "my-whisper-engine/large-v3",
                            "region": "region",
                            "settings": {
                                "context": "context",
                                "eager_eot_threshold": 0.3,
                                "enable_endpoint_detection": True,
                                "end_of_turn_confidence_threshold": 0,
                                "eot_threshold": 0.5,
                                "eot_timeout_ms": 500,
                                "interim_results": True,
                                "keyterm": "keyterm",
                                "language_hints": ["string"],
                                "max_endpoint_delay_ms": 500,
                                "max_turn_silence": 100,
                                "min_turn_silence": 100,
                                "numerals": True,
                                "prompt": "prompt",
                                "remove_disfluencies": True,
                                "smart_format": True,
                            },
                        },
                        "type": "prompt",
                        "voice_settings": {
                            "voice": "voice",
                            "api_key_ref": "api_key_ref",
                            "background_audio": {
                                "type": "predefined_media",
                                "value": "silence",
                                "volume": 0.1,
                            },
                            "expressive_mode": True,
                            "language": "language",
                            "language_boost": "auto",
                            "language_voices": [
                                {
                                    "language": "se",
                                    "voice": "voice",
                                    "api_key_ref": "api_key_ref",
                                    "expressive_mode": True,
                                    "language_boost": "auto",
                                    "region": "global",
                                    "repetition_penalty": 1,
                                    "similarity_boost": 0,
                                    "style": 0,
                                    "temperature": 0,
                                    "top_p": 1,
                                    "use_speaker_boost": True,
                                    "voice_speed": 1,
                                }
                            ],
                            "similarity_boost": 0,
                            "style": 0,
                            "temperature": 0,
                            "tool_call_audio": {
                                "type": "predefined_media",
                                "value": "typing",
                                "volume": 0.5,
                            },
                            "use_speaker_boost": True,
                            "voice_speed": 0,
                        },
                    },
                ],
                "start_node_id": "n_intake",
                "edges": [
                    {
                        "id": "e_intake_to_billing",
                        "condition": {
                            "prompt": "The caller is asking about a bill or charge.",
                            "type": "llm",
                        },
                        "start_node_id": "n_intake",
                        "target": {
                            "node_id": "n_billing",
                            "type": "node",
                        },
                    },
                    {
                        "id": "e_intake_to_escalation_assistant",
                        "condition": {
                            "prompt": "The caller has explicitly asked for a human.",
                            "type": "llm",
                        },
                        "start_node_id": "n_intake",
                        "target": {
                            "assistant_id": "assistant-human-handoff",
                            "type": "assistant",
                            "position": {
                                "x": 600,
                                "y": 80,
                            },
                            "voice_mode": "distinct",
                        },
                    },
                ],
            },
            delegation_settings={
                "enabled": True,
                "external_llm": {
                    "base_url": "base_url",
                    "model": "model",
                    "authentication_method": "token",
                    "certificate_ref": "certificate_ref",
                    "extra_headers": {"foo": ">Q0]"},
                    "forward_metadata": True,
                    "llm_api_key_ref": "llm_api_key_ref",
                    "token_retrieval_url": "token_retrieval_url",
                },
                "instructions": "instructions",
                "llm_api_key_ref": "llm_api_key_ref",
                "mode": "telnyx",
                "model": "model",
                "speak_results": True,
            },
            description="description",
            dynamic_variables={"foo": "bar"},
            dynamic_variables_webhook_timeout_ms=1,
            dynamic_variables_webhook_url="dynamic_variables_webhook_url",
            enabled_features=["telephony"],
            external_llm={
                "base_url": "base_url",
                "model": "model",
                "authentication_method": "token",
                "certificate_ref": "certificate_ref",
                "extra_headers": {"foo": ">Q0]"},
                "forward_metadata": True,
                "llm_api_key_ref": "llm_api_key_ref",
                "token_retrieval_url": "token_retrieval_url",
            },
            fallback_config={
                "external_llm": {
                    "base_url": "base_url",
                    "model": "model",
                    "authentication_method": "token",
                    "certificate_ref": "certificate_ref",
                    "extra_headers": {"foo": ">Q0]"},
                    "forward_metadata": True,
                    "llm_api_key_ref": "llm_api_key_ref",
                    "token_retrieval_url": "token_retrieval_url",
                },
                "llm_api_key_ref": "llm_api_key_ref",
                "model": "model",
            },
            greeting="greeting",
            insight_settings={
                "insight_group_id": "insight_group_id",
                "model": "zai-org/GLM-5.3-Flash",
            },
            instructions="instructions",
            integrations=[
                {
                    "integration_id": "integration_id",
                    "allowed_list": ["string"],
                }
            ],
            interruption_settings={
                "disable_greeting_interruption": True,
                "enable": True,
                "interrupt_prediction_threshold": 0,
                "start_speaking_plan": {
                    "transcription_endpointing_plan": {
                        "on_no_punctuation_seconds": 0,
                        "on_number_seconds": 0,
                        "on_punctuation_seconds": 0,
                    },
                    "wait_seconds": 0,
                },
            },
            llm_api_key_ref="llm_api_key_ref",
            mcp_servers=[
                {
                    "id": "id",
                    "allowed_tools": ["string"],
                }
            ],
            messaging_settings={
                "conversation_inactivity_minutes": 1,
                "default_messaging_profile_id": "default_messaging_profile_id",
                "delivery_status_webhook_url": "delivery_status_webhook_url",
            },
            model="model",
            name="name",
            observability_settings={
                "host": "host",
                "prompt_label": "prompt_label",
                "prompt_name": "prompt_name",
                "prompt_sync": "enabled",
                "prompt_version": 1,
                "public_key_ref": "public_key_ref",
                "secret_key_ref": "secret_key_ref",
                "status": "enabled",
            },
            post_conversation_settings={"enabled": True},
            privacy_settings={
                "data_retention": True,
                "in_transit_data_locality": True,
                "pii_redaction": "disabled",
            },
            tags=["string"],
            telephony_settings={
                "conversation_ended_full_history": True,
                "default_texml_app_id": "default_texml_app_id",
                "disable_dtmf": True,
                "fallback_destination": "fallback_destination",
                "greeting_delay_ms": 0,
                "noise_suppression": "aicoustics",
                "noise_suppression_config": {
                    "attenuation_limit": 0,
                    "enhancement_level": 0,
                    "family": "quail",
                    "mode": "advanced",
                    "size": "vf",
                },
                "recording_settings": {
                    "channels": "single",
                    "enabled": True,
                    "format": "wav",
                    "redaction": ["pci", "pii"],
                    "stop_on_conversation_end": True,
                },
                "send_conversation_message_events": True,
                "send_message_history_updates": True,
                "supports_unauthenticated_web_calls": True,
                "time_limit_secs": 30,
                "user_idle_reply_secs": 0,
                "user_idle_timeout_secs": 10,
                "voicemail_detection": {
                    "on_voicemail_detected": {
                        "action": "stop_assistant",
                        "voicemail_message": {
                            "message": "message",
                            "prompt": "prompt",
                            "type": "prompt",
                        },
                    }
                },
            },
            tool_ids=["string"],
            tools=[
                {
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                    },
                    "type": "function",
                }
            ],
            transcription={
                "api_key_ref": "api_key_ref",
                "challenger": {
                    "model": "deepgram/nova-3",
                    "language": "en",
                    "rule": "best_turn",
                    "settings": {
                        "context": "context",
                        "eager_eot_threshold": 0.3,
                        "enable_endpoint_detection": True,
                        "end_of_turn_confidence_threshold": 0,
                        "eot_threshold": 0.5,
                        "eot_timeout_ms": 500,
                        "interim_results": True,
                        "keyterm": "keyterm",
                        "language_hints": ["string"],
                        "max_endpoint_delay_ms": 500,
                        "max_turn_silence": 100,
                        "min_turn_silence": 100,
                        "numerals": True,
                        "prompt": "prompt",
                        "remove_disfluencies": True,
                        "smart_format": True,
                    },
                },
                "fallback_models": [
                    {
                        "model": "deepgram/nova-3",
                        "language": "en",
                        "settings": {
                            "context": "context",
                            "eager_eot_threshold": 0.3,
                            "enable_endpoint_detection": True,
                            "end_of_turn_confidence_threshold": 0,
                            "eot_threshold": 0.5,
                            "eot_timeout_ms": 500,
                            "interim_results": True,
                            "keyterm": "Telnyx,VoIP,SIP",
                            "language_hints": ["string"],
                            "max_endpoint_delay_ms": 500,
                            "max_turn_silence": 100,
                            "min_turn_silence": 100,
                            "numerals": True,
                            "prompt": "prompt",
                            "remove_disfluencies": True,
                            "smart_format": True,
                        },
                    },
                    {
                        "model": "soniox/stt-rt-v5",
                        "language": "en",
                        "settings": {
                            "context": "Telnyx,VoIP,SIP",
                            "eager_eot_threshold": 0.3,
                            "enable_endpoint_detection": True,
                            "end_of_turn_confidence_threshold": 0,
                            "eot_threshold": 0.5,
                            "eot_timeout_ms": 500,
                            "interim_results": True,
                            "keyterm": "keyterm",
                            "language_hints": ["string"],
                            "max_endpoint_delay_ms": 500,
                            "max_turn_silence": 100,
                            "min_turn_silence": 100,
                            "numerals": True,
                            "prompt": "prompt",
                            "remove_disfluencies": True,
                            "smart_format": True,
                        },
                    },
                ],
                "language": "language",
                "model": "my-whisper-engine/large-v3",
                "region": "region",
                "settings": {
                    "context": "context",
                    "eager_eot_threshold": 0.3,
                    "enable_endpoint_detection": True,
                    "end_of_turn_confidence_threshold": 0,
                    "eot_threshold": 0.5,
                    "eot_timeout_ms": 500,
                    "interim_results": True,
                    "keyterm": "keyterm",
                    "language_hints": ["string"],
                    "max_endpoint_delay_ms": 500,
                    "max_turn_silence": 100,
                    "min_turn_silence": 100,
                    "numerals": True,
                    "prompt": "prompt",
                    "remove_disfluencies": True,
                    "smart_format": True,
                },
            },
            version_name="version_name",
            voice_settings={
                "voice": "voice",
                "api_key_ref": "api_key_ref",
                "background_audio": {
                    "type": "predefined_media",
                    "value": "silence",
                    "volume": 0.1,
                },
                "expressive_mode": True,
                "language": "language",
                "language_boost": "auto",
                "language_voices": [
                    {
                        "language": "se",
                        "voice": "voice",
                        "api_key_ref": "api_key_ref",
                        "expressive_mode": True,
                        "language_boost": "auto",
                        "region": "global",
                        "repetition_penalty": 1,
                        "similarity_boost": 0,
                        "style": 0,
                        "temperature": 0,
                        "top_p": 1,
                        "use_speaker_boost": True,
                        "voice_speed": 1,
                    }
                ],
                "similarity_boost": 0,
                "style": 0,
                "temperature": 0,
                "tool_call_audio": {
                    "type": "predefined_media",
                    "value": "typing",
                    "volume": 0.5,
                },
                "use_speaker_boost": True,
                "voice_speed": 0,
            },
            websocket_settings={
                "auth_ref": "auth_ref",
                "enabled": True,
                "url": "url",
            },
            widget_settings={
                "agent_thinking_text": "agent_thinking_text",
                "audio_visualizer_config": {
                    "color": "verdant",
                    "preset": "preset",
                },
                "default_state": "expanded",
                "give_feedback_url": "give_feedback_url",
                "logo_icon_url": "logo_icon_url",
                "position": "fixed",
                "report_issue_url": "report_issue_url",
                "speak_to_interrupt_text": "speak_to_interrupt_text",
                "start_call_text": "start_call_text",
                "theme": "light",
                "view_history_url": "view_history_url",
            },
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.versions.with_raw_response.update(
            version_id="version_id",
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = await response.parse()
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.versions.with_streaming_response.update(
            version_id="version_id",
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = await response.parse()
            assert_matches_type(InferenceEmbedding, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.versions.with_raw_response.update(
                version_id="version_id",
                assistant_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            await async_client.ai.assistants.versions.with_raw_response.update(
                version_id="",
                assistant_id="assistant_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        version = await async_client.ai.assistants.versions.list(
            "assistant_id",
        )
        assert_matches_type(AssistantsList, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.versions.with_raw_response.list(
            "assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = await response.parse()
        assert_matches_type(AssistantsList, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.versions.with_streaming_response.list(
            "assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = await response.parse()
            assert_matches_type(AssistantsList, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.versions.with_raw_response.list(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        version = await async_client.ai.assistants.versions.delete(
            version_id="version_id",
            assistant_id="assistant_id",
        )
        assert version is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.versions.with_raw_response.delete(
            version_id="version_id",
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = await response.parse()
        assert version is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.versions.with_streaming_response.delete(
            version_id="version_id",
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = await response.parse()
            assert version is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.versions.with_raw_response.delete(
                version_id="version_id",
                assistant_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            await async_client.ai.assistants.versions.with_raw_response.delete(
                version_id="",
                assistant_id="assistant_id",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_promote(self, async_client: AsyncTelnyx) -> None:
        version = await async_client.ai.assistants.versions.promote(
            version_id="version_id",
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_promote(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.versions.with_raw_response.promote(
            version_id="version_id",
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = await response.parse()
        assert_matches_type(InferenceEmbedding, version, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_promote(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.versions.with_streaming_response.promote(
            version_id="version_id",
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = await response.parse()
            assert_matches_type(InferenceEmbedding, version, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_promote(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.versions.with_raw_response.promote(
                version_id="version_id",
                assistant_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `version_id` but received ''"):
            await async_client.ai.assistants.versions.with_raw_response.promote(
                version_id="",
                assistant_id="assistant_id",
            )
