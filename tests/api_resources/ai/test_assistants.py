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
    AssistantChatResponse,
    AssistantDeleteResponse,
    AssistantSendSMSResponse,
    AssistantWhatsappResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAssistants:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.create(
            instructions="instructions",
            name="name",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.create(
            instructions="instructions",
            name="name",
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
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.create(
            instructions="instructions",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.create(
            instructions="instructions",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.retrieve(
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.retrieve(
            assistant_id="assistant_id",
            call_control_id="call_control_id",
            fetch_dynamic_variables_from_webhook=True,
            from_="from",
            to="to",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.retrieve(
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.retrieve(
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.with_raw_response.retrieve(
                assistant_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.update(
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.update(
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
            promote_to_main=True,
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
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.update(
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.update(
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.with_raw_response.update(
                assistant_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.list()
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(AssistantsList, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.delete(
            assistant_id="assistant_id",
        )
        assert_matches_type(AssistantDeleteResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.delete(
            assistant_id="assistant_id",
            hard_delete=True,
        )
        assert_matches_type(AssistantDeleteResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.delete(
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(AssistantDeleteResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.delete(
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(AssistantDeleteResponse, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.with_raw_response.delete(
                assistant_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_chat(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.chat(
            assistant_id="assistant_id",
            content="Tell me a joke about cats",
            conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
        )
        assert_matches_type(AssistantChatResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_chat_with_all_params(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.chat(
            assistant_id="assistant_id",
            content="Tell me a joke about cats",
            conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
            name="Charlie",
            stream=True,
        )
        assert_matches_type(AssistantChatResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_chat(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.chat(
            assistant_id="assistant_id",
            content="Tell me a joke about cats",
            conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(AssistantChatResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_chat(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.chat(
            assistant_id="assistant_id",
            content="Tell me a joke about cats",
            conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(AssistantChatResponse, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_chat(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.with_raw_response.chat(
                assistant_id="",
                content="Tell me a joke about cats",
                conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_clone(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.clone(
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_clone_with_all_params(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.clone(
            assistant_id="assistant_id",
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_clone(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.clone(
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_clone(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.clone(
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_clone(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.with_raw_response.clone(
                assistant_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_texml(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.get_texml(
            "assistant_id",
        )
        assert_matches_type(str, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_texml(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.get_texml(
            "assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(str, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_texml(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.get_texml(
            "assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(str, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get_texml(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.with_raw_response.get_texml(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_imports(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.imports(
            api_key_ref="string",
            provider="elevenlabs",
        )
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_imports_with_all_params(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.imports(
            api_key_ref="string",
            provider="elevenlabs",
            import_ids=["string"],
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_imports(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.imports(
            api_key_ref="string",
            provider="elevenlabs",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_imports(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.imports(
            api_key_ref="string",
            provider="elevenlabs",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(AssistantsList, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_restore(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.restore(
            "assistant_id",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_restore(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.restore(
            "assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_restore(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.restore(
            "assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_restore(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.with_raw_response.restore(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_send_sms(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.send_sms(
            assistant_id="assistant_id",
            from_="From",
            to="To",
        )
        assert_matches_type(AssistantSendSMSResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_send_sms_with_all_params(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.send_sms(
            assistant_id="assistant_id",
            from_="From",
            to="To",
            conversation_metadata={"foo": "string"},
            should_create_conversation=False,
            text="Text",
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(AssistantSendSMSResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_send_sms(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.send_sms(
            assistant_id="assistant_id",
            from_="From",
            to="To",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(AssistantSendSMSResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_send_sms(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.send_sms(
            assistant_id="assistant_id",
            from_="From",
            to="To",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(AssistantSendSMSResponse, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_send_sms(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.with_raw_response.send_sms(
                assistant_id="",
                from_="From",
                to="To",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_whatsapp(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.whatsapp(
            assistant_id="assistant_id",
            content="Send the login verification code 482913 to the customer.",
            from_="+13125550001",
            to="+13125550002",
        )
        assert_matches_type(AssistantWhatsappResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_whatsapp_with_all_params(self, client: Telnyx) -> None:
        assistant = client.ai.assistants.whatsapp(
            assistant_id="assistant_id",
            content="Send the login verification code 482913 to the customer.",
            from_="+13125550001",
            to="+13125550002",
            conversation_metadata={"order_id": "A1"},
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(AssistantWhatsappResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_whatsapp(self, client: Telnyx) -> None:
        response = client.ai.assistants.with_raw_response.whatsapp(
            assistant_id="assistant_id",
            content="Send the login verification code 482913 to the customer.",
            from_="+13125550001",
            to="+13125550002",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = response.parse()
        assert_matches_type(AssistantWhatsappResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_whatsapp(self, client: Telnyx) -> None:
        with client.ai.assistants.with_streaming_response.whatsapp(
            assistant_id="assistant_id",
            content="Send the login verification code 482913 to the customer.",
            from_="+13125550001",
            to="+13125550002",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = response.parse()
            assert_matches_type(AssistantWhatsappResponse, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_whatsapp(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            client.ai.assistants.with_raw_response.whatsapp(
                assistant_id="",
                content="Send the login verification code 482913 to the customer.",
                from_="+13125550001",
                to="+13125550002",
            )


class TestAsyncAssistants:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.create(
            instructions="instructions",
            name="name",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.create(
            instructions="instructions",
            name="name",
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
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.create(
            instructions="instructions",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.create(
            instructions="instructions",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.retrieve(
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.retrieve(
            assistant_id="assistant_id",
            call_control_id="call_control_id",
            fetch_dynamic_variables_from_webhook=True,
            from_="from",
            to="to",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.retrieve(
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.retrieve(
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.with_raw_response.retrieve(
                assistant_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.update(
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.update(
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
            promote_to_main=True,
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
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.update(
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.update(
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.with_raw_response.update(
                assistant_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.list()
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(AssistantsList, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.delete(
            assistant_id="assistant_id",
        )
        assert_matches_type(AssistantDeleteResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.delete(
            assistant_id="assistant_id",
            hard_delete=True,
        )
        assert_matches_type(AssistantDeleteResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.delete(
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(AssistantDeleteResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.delete(
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(AssistantDeleteResponse, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.with_raw_response.delete(
                assistant_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_chat(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.chat(
            assistant_id="assistant_id",
            content="Tell me a joke about cats",
            conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
        )
        assert_matches_type(AssistantChatResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_chat_with_all_params(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.chat(
            assistant_id="assistant_id",
            content="Tell me a joke about cats",
            conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
            name="Charlie",
            stream=True,
        )
        assert_matches_type(AssistantChatResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_chat(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.chat(
            assistant_id="assistant_id",
            content="Tell me a joke about cats",
            conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(AssistantChatResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_chat(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.chat(
            assistant_id="assistant_id",
            content="Tell me a joke about cats",
            conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(AssistantChatResponse, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_chat(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.with_raw_response.chat(
                assistant_id="",
                content="Tell me a joke about cats",
                conversation_id="42b20469-1215-4a9a-8964-c36f66b406f4",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_clone(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.clone(
            assistant_id="assistant_id",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_clone_with_all_params(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.clone(
            assistant_id="assistant_id",
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_clone(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.clone(
            assistant_id="assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_clone(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.clone(
            assistant_id="assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_clone(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.with_raw_response.clone(
                assistant_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_texml(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.get_texml(
            "assistant_id",
        )
        assert_matches_type(str, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_texml(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.get_texml(
            "assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(str, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_texml(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.get_texml(
            "assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(str, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get_texml(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.with_raw_response.get_texml(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_imports(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.imports(
            api_key_ref="string",
            provider="elevenlabs",
        )
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_imports_with_all_params(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.imports(
            api_key_ref="string",
            provider="elevenlabs",
            import_ids=["string"],
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_imports(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.imports(
            api_key_ref="string",
            provider="elevenlabs",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(AssistantsList, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_imports(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.imports(
            api_key_ref="string",
            provider="elevenlabs",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(AssistantsList, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_restore(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.restore(
            "assistant_id",
        )
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_restore(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.restore(
            "assistant_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(InferenceEmbedding, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_restore(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.restore(
            "assistant_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(InferenceEmbedding, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_restore(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.with_raw_response.restore(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_send_sms(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.send_sms(
            assistant_id="assistant_id",
            from_="From",
            to="To",
        )
        assert_matches_type(AssistantSendSMSResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_send_sms_with_all_params(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.send_sms(
            assistant_id="assistant_id",
            from_="From",
            to="To",
            conversation_metadata={"foo": "string"},
            should_create_conversation=False,
            text="Text",
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(AssistantSendSMSResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_send_sms(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.send_sms(
            assistant_id="assistant_id",
            from_="From",
            to="To",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(AssistantSendSMSResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_send_sms(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.send_sms(
            assistant_id="assistant_id",
            from_="From",
            to="To",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(AssistantSendSMSResponse, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_send_sms(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.with_raw_response.send_sms(
                assistant_id="",
                from_="From",
                to="To",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_whatsapp(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.whatsapp(
            assistant_id="assistant_id",
            content="Send the login verification code 482913 to the customer.",
            from_="+13125550001",
            to="+13125550002",
        )
        assert_matches_type(AssistantWhatsappResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_whatsapp_with_all_params(self, async_client: AsyncTelnyx) -> None:
        assistant = await async_client.ai.assistants.whatsapp(
            assistant_id="assistant_id",
            content="Send the login verification code 482913 to the customer.",
            from_="+13125550001",
            to="+13125550002",
            conversation_metadata={"order_id": "A1"},
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(AssistantWhatsappResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_whatsapp(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.assistants.with_raw_response.whatsapp(
            assistant_id="assistant_id",
            content="Send the login verification code 482913 to the customer.",
            from_="+13125550001",
            to="+13125550002",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        assistant = await response.parse()
        assert_matches_type(AssistantWhatsappResponse, assistant, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_whatsapp(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.assistants.with_streaming_response.whatsapp(
            assistant_id="assistant_id",
            content="Send the login verification code 482913 to the customer.",
            from_="+13125550001",
            to="+13125550002",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            assistant = await response.parse()
            assert_matches_type(AssistantWhatsappResponse, assistant, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_whatsapp(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `assistant_id` but received ''"):
            await async_client.ai.assistants.with_raw_response.whatsapp(
                assistant_id="",
                content="Send the login verification code 482913 to the customer.",
                from_="+13125550001",
                to="+13125550002",
            )
