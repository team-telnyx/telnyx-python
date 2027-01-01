# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .avatar_id import AvatarID as AvatarID
from .log_stream import LogStream as LogStream
from .avatar_type import AvatarType as AvatarType
from .sandbox_state import SandboxState as SandboxState
from .assistant_tool import AssistantTool as AssistantTool
from .execution_mode import ExecutionMode as ExecutionMode
from .gpu_spec_param import GPUSpecParam as GPUSpecParam
from .assistant_param import AssistantParam as AssistantParam
from .flow_edge_param import FlowEdgeParam as FlowEdgeParam
from .readiness_probe import ReadinessProbe as ReadinessProbe
from .bucket_ids_param import BucketIDsParam as BucketIDsParam
from .enabled_features import EnabledFeatures as EnabledFeatures
from .image_spec_param import ImageSpecParam as ImageSpecParam
from .tool_list_params import ToolListParams as ToolListParams
from .hangup_tool_param import HangupToolParam as HangupToolParam
from .avatar_list_params import AvatarListParams as AvatarListParams
from .external_llm_param import ExternalLlmParam as ExternalLlmParam
from .prompt_sync_status import PromptSyncStatus as PromptSyncStatus
from .tool_create_params import ToolCreateParams as ToolCreateParams
from .tool_update_params import ToolUpdateParams as ToolUpdateParams
from .webhook_tool_param import WebhookToolParam as WebhookToolParam
from .cluster_list_params import ClusterListParams as ClusterListParams
from .flow_node_req_param import FlowNodeReqParam as FlowNodeReqParam
from .mission_list_params import MissionListParams as MissionListParams
from .node_position_param import NodePositionParam as NodePositionParam
from .sandbox_list_params import SandboxListParams as SandboxListParams
from .tool_node_req_param import ToolNodeReqParam as ToolNodeReqParam
from .transfer_tool_param import TransferToolParam as TransferToolParam
from .assistant_tool_param import AssistantToolParam as AssistantToolParam
from .avatar_create_params import AvatarCreateParams as AvatarCreateParams
from .avatar_update_params import AvatarUpdateParams as AvatarUpdateParams
from .embedding_url_params import EmbeddingURLParams as EmbeddingURLParams
from .observability_status import ObservabilityStatus as ObservabilityStatus
from .retrieval_tool_param import RetrievalToolParam as RetrievalToolParam
from .speak_node_req_param import SpeakNodeReqParam as SpeakNodeReqParam
from .voice_settings_param import VoiceSettingsParam as VoiceSettingsParam
from .assistant_chat_params import AssistantChatParams as AssistantChatParams
from .authentication_method import AuthenticationMethod as AuthenticationMethod
from .embedding_list_params import EmbeddingListParams as EmbeddingListParams
from .mission_create_params import MissionCreateParams as MissionCreateParams
from .pay_tool_params_param import PayToolParamsParam as PayToolParamsParam
from .readiness_probe_param import ReadinessProbeParam as ReadinessProbeParam
from .sandbox_create_params import SandboxCreateParams as SandboxCreateParams
from .sandbox_update_params import SandboxUpdateParams as SandboxUpdateParams
from .widget_settings_param import WidgetSettingsParam as WidgetSettingsParam
from .background_task_status import BackgroundTaskStatus as BackgroundTaskStatus
from .cluster_compute_params import ClusterComputeParams as ClusterComputeParams
from .collection_list_params import CollectionListParams as CollectionListParams
from .external_llm_req_param import ExternalLlmReqParam as ExternalLlmReqParam
from .insight_settings_param import InsightSettingsParam as InsightSettingsParam
from .mcp_server_list_params import McpServerListParams as McpServerListParams
from .privacy_settings_param import PrivacySettingsParam as PrivacySettingsParam
from .assistant_create_params import AssistantCreateParams as AssistantCreateParams
from .assistant_delete_params import AssistantDeleteParams as AssistantDeleteParams
from .assistant_update_params import AssistantUpdateParams as AssistantUpdateParams
from .audio_transcribe_params import AudioTranscribeParams as AudioTranscribeParams
from .cluster_retrieve_params import ClusterRetrieveParams as ClusterRetrieveParams
from .embedding_create_params import EmbeddingCreateParams as EmbeddingCreateParams
from .observability_req_param import ObservabilityReqParam as ObservabilityReqParam
from .assistant_imports_params import AssistantImportsParams as AssistantImportsParams
from .collection_create_params import CollectionCreateParams as CollectionCreateParams
from .collection_update_params import CollectionUpdateParams as CollectionUpdateParams
from .conversation_list_params import ConversationListParams as ConversationListParams
from .hangup_tool_params_param import HangupToolParamsParam as HangupToolParamsParam
from .mcp_server_create_params import McpServerCreateParams as McpServerCreateParams
from .mcp_server_update_params import McpServerUpdateParams as McpServerUpdateParams
from .messaging_settings_param import MessagingSettingsParam as MessagingSettingsParam
from .telephony_settings_param import TelephonySettingsParam as TelephonySettingsParam
from .vision_tool_params_param import VisionToolParamsParam as VisionToolParamsParam
from .websocket_settings_param import WebsocketSettingsParam as WebsocketSettingsParam
from .assistant_retrieve_params import AssistantRetrieveParams as AssistantRetrieveParams
from .assistant_send_sms_params import AssistantSendSMSParams as AssistantSendSMSParams
from .assistant_whatsapp_params import AssistantWhatsappParams as AssistantWhatsappParams
from .delegation_settings_param import DelegationSettingsParam as DelegationSettingsParam
from .fallback_config_req_param import FallbackConfigReqParam as FallbackConfigReqParam
from .start_speaking_plan_param import StartSpeakingPlanParam as StartSpeakingPlanParam
from .assistant_a2_a_agent_param import AssistantA2AAgentParam as AssistantA2AAgentParam
from .assistant_mcp_server_param import AssistantMcpServerParam as AssistantMcpServerParam
from .cluster_fetch_graph_params import ClusterFetchGraphParams as ClusterFetchGraphParams
from .conversation_create_params import ConversationCreateParams as ConversationCreateParams
from .conversation_update_params import ConversationUpdateParams as ConversationUpdateParams
from .mission_list_events_params import MissionListEventsParams as MissionListEventsParams
from .assistant_integration_param import AssistantIntegrationParam as AssistantIntegrationParam
from .conversation_flow_req_param import ConversationFlowReqParam as ConversationFlowReqParam
from .assistant_get_texml_response import AssistantGetTexmlResponse as AssistantGetTexmlResponse
from .sandbox_retrieve_logs_params import SandboxRetrieveLogsParams as SandboxRetrieveLogsParams
from .sandbox_retrieve_wait_params import SandboxRetrieveWaitParams as SandboxRetrieveWaitParams
from .transcription_settings_param import TranscriptionSettingsParam as TranscriptionSettingsParam
from .audio_visualizer_config_param import AudioVisualizerConfigParam as AudioVisualizerConfigParam
from .avatar_settings_request_param import AvatarSettingsRequestParam as AvatarSettingsRequestParam
from .mcp_store_field_mapping_param import McpStoreFieldMappingParam as McpStoreFieldMappingParam
from .mission_update_mission_params import MissionUpdateMissionParams as MissionUpdateMissionParams
from .openai_create_response_params import OpenAICreateResponseParams as OpenAICreateResponseParams
from .transcription_challenger_param import TranscriptionChallengerParam as TranscriptionChallengerParam
from .conversation_add_message_params import ConversationAddMessageParams as ConversationAddMessageParams
from .openai_create_response_response import OpenAICreateResponseResponse as OpenAICreateResponseResponse
from .sandbox_retrieve_metrics_params import SandboxRetrieveMetricsParams as SandboxRetrieveMetricsParams
from .embedding_similarity_search_params import EmbeddingSimilaritySearchParams as EmbeddingSimilaritySearchParams
from .transcription_fallback_model_param import TranscriptionFallbackModelParam as TranscriptionFallbackModelParam
from .transcription_settings_config_param import TranscriptionSettingsConfigParam as TranscriptionSettingsConfigParam
from .post_conversation_settings_req_param import PostConversationSettingsReqParam as PostConversationSettingsReqParam
from .transcription_endpointing_plan_param import TranscriptionEndpointingPlanParam as TranscriptionEndpointingPlanParam
from .inference_embedding_voice_settings_param import (
    InferenceEmbeddingVoiceSettingsParam as InferenceEmbeddingVoiceSettingsParam,
)
from .update_dynamic_variables_tool_params_param import (
    UpdateDynamicVariablesToolParamsParam as UpdateDynamicVariablesToolParamsParam,
)
from .inference_embedding_webhook_tool_params_param import (
    InferenceEmbeddingWebhookToolParamsParam as InferenceEmbeddingWebhookToolParamsParam,
)
from .inference_embedding_interruption_settings_param import (
    InferenceEmbeddingInterruptionSettingsParam as InferenceEmbeddingInterruptionSettingsParam,
)

if TYPE_CHECKING:
    from .avatar import Avatar as Avatar
    from .sandbox import Sandbox as Sandbox
    from .gpu_spec import GPUSpec as GPUSpec
    from .flow_edge import FlowEdge as FlowEdge
    from .flow_node import FlowNode as FlowNode
    from .tool_node import ToolNode as ToolNode
    from .bucket_ids import BucketIDs as BucketIDs
    from .collection import Collection as Collection
    from .image_spec import ImageSpec as ImageSpec
    from .mcp_server import McpServer as McpServer
    from .speak_node import SpeakNode as SpeakNode
    from .integration import Integration as Integration
    from .conversation import Conversation as Conversation
    from .external_llm import ExternalLlm as ExternalLlm
    from .mission_data import MissionData as MissionData
    from .node_position import NodePosition as NodePosition
    from .observability import Observability as Observability
    from .retrieval_tool import RetrievalTool as RetrievalTool
    from .assistants_list import AssistantsList as AssistantsList
    from .avatar_response import AvatarResponse as AvatarResponse
    from .fallback_config import FallbackConfig as FallbackConfig
    from .import_metadata import ImportMetadata as ImportMetadata
    from .pay_tool_params import PayToolParams as PayToolParams
    from .widget_settings import WidgetSettings as WidgetSettings
    from .insight_settings import InsightSettings as InsightSettings
    from .mission_response import MissionResponse as MissionResponse
    from .privacy_settings import PrivacySettings as PrivacySettings
    from .conversation_flow import ConversationFlow as ConversationFlow
    from .recursive_cluster import RecursiveCluster as RecursiveCluster
    from .sandbox_resp_data import SandboxRespData as SandboxRespData
    from .embedding_response import EmbeddingResponse as EmbeddingResponse
    from .hangup_tool_params import HangupToolParams as HangupToolParams
    from .messaging_settings import MessagingSettings as MessagingSettings
    from .telephony_settings import TelephonySettings as TelephonySettings
    from .vision_tool_params import VisionToolParams as VisionToolParams
    from .websocket_settings import WebsocketSettings as WebsocketSettings
    from .collection_envelope import CollectionEnvelope as CollectionEnvelope
    from .delegation_settings import DelegationSettings as DelegationSettings
    from .inference_embedding import InferenceEmbedding as InferenceEmbedding
    from .start_speaking_plan import StartSpeakingPlan as StartSpeakingPlan
    from .assistant_a2_a_agent import AssistantA2AAgent as AssistantA2AAgent
    from .assistant_mcp_server import AssistantMcpServer as AssistantMcpServer
    from .events_list_response import EventsListResponse as EventsListResponse
    from .shared_tool_response import SharedToolResponse as SharedToolResponse
    from .assistant_integration import AssistantIntegration as AssistantIntegration
    from .cluster_list_response import ClusterListResponse as ClusterListResponse
    from .telnyx_avatar_settings import TelnyxAvatarSettings as TelnyxAvatarSettings
    from .transcription_settings import TranscriptionSettings as TranscriptionSettings
    from .assistant_chat_response import AssistantChatResponse as AssistantChatResponse
    from .audio_visualizer_config import AudioVisualizerConfig as AudioVisualizerConfig
    from .embedding_list_response import EmbeddingListResponse as EmbeddingListResponse
    from .inference_missions_meta import InferenceMissionsMeta as InferenceMissionsMeta
    from .mcp_store_field_mapping import McpStoreFieldMapping as McpStoreFieldMapping
    from .cluster_compute_response import ClusterComputeResponse as ClusterComputeResponse
    from .transcription_challenger import TranscriptionChallenger as TranscriptionChallenger
    from .assistant_delete_response import AssistantDeleteResponse as AssistantDeleteResponse
    from .audio_transcribe_response import AudioTranscribeResponse as AudioTranscribeResponse
    from .cluster_retrieve_response import ClusterRetrieveResponse as ClusterRetrieveResponse
    from .integration_list_response import IntegrationListResponse as IntegrationListResponse
    from .conversation_list_response import ConversationListResponse as ConversationListResponse
    from .post_conversation_settings import PostConversationSettings as PostConversationSettings
    from .assistant_send_sms_response import AssistantSendSMSResponse as AssistantSendSMSResponse
    from .assistant_whatsapp_response import AssistantWhatsappResponse as AssistantWhatsappResponse
    from .embedding_retrieve_response import EmbeddingRetrieveResponse as EmbeddingRetrieveResponse
    from .conversation_update_response import ConversationUpdateResponse as ConversationUpdateResponse
    from .transcription_fallback_model import TranscriptionFallbackModel as TranscriptionFallbackModel
    from .transcription_settings_config import TranscriptionSettingsConfig as TranscriptionSettingsConfig
    from .conversation_retrieve_response import ConversationRetrieveResponse as ConversationRetrieveResponse
    from .sandbox_retrieve_logs_response import SandboxRetrieveLogsResponse as SandboxRetrieveLogsResponse
    from .transcription_endpointing_plan import TranscriptionEndpointingPlan as TranscriptionEndpointingPlan
    from .audio_transcription_response_word import AudioTranscriptionResponseWord as AudioTranscriptionResponseWord
    from .sandbox_retrieve_metrics_response import SandboxRetrieveMetricsResponse as SandboxRetrieveMetricsResponse
    from .inference_embedding_voice_settings import InferenceEmbeddingVoiceSettings as InferenceEmbeddingVoiceSettings
    from .embedding_similarity_search_response import (
        EmbeddingSimilaritySearchResponse as EmbeddingSimilaritySearchResponse,
    )
    from .update_dynamic_variables_tool_params import (
        UpdateDynamicVariablesToolParams as UpdateDynamicVariablesToolParams,
    )
    from .inference_embedding_webhook_tool_params import (
        InferenceEmbeddingWebhookToolParams as InferenceEmbeddingWebhookToolParams,
    )
    from .inference_embedding_interruption_settings import (
        InferenceEmbeddingInterruptionSettings as InferenceEmbeddingInterruptionSettings,
    )
    from .conversation_retrieve_conversations_insights_response import (
        ConversationRetrieveConversationsInsightsResponse as ConversationRetrieveConversationsInsightsResponse,
    )


def __getattr__(name: str) -> Any:
    if name == "AssistantA2AAgent":
        from .assistant_a2_a_agent import AssistantA2AAgent

        return AssistantA2AAgent
    if name == "AssistantIntegration":
        from .assistant_integration import AssistantIntegration

        return AssistantIntegration
    if name == "AssistantMcpServer":
        from .assistant_mcp_server import AssistantMcpServer

        return AssistantMcpServer
    if name == "AssistantsList":
        from .assistants_list import AssistantsList

        return AssistantsList
    if name == "AudioVisualizerConfig":
        from .audio_visualizer_config import AudioVisualizerConfig

        return AudioVisualizerConfig
    if name == "ConversationFlow":
        from .conversation_flow import ConversationFlow

        return ConversationFlow
    if name == "DelegationSettings":
        from .delegation_settings import DelegationSettings

        return DelegationSettings
    if name == "ExternalLlm":
        from .external_llm import ExternalLlm

        return ExternalLlm
    if name == "FallbackConfig":
        from .fallback_config import FallbackConfig

        return FallbackConfig
    if name == "FlowEdge":
        from .flow_edge import FlowEdge

        return FlowEdge
    if name == "FlowNode":
        from .flow_node import FlowNode

        return FlowNode
    if name == "HangupToolParams":
        from .hangup_tool_params import HangupToolParams

        return HangupToolParams
    if name == "ImportMetadata":
        from .import_metadata import ImportMetadata

        return ImportMetadata
    if name == "InferenceEmbedding":
        from .inference_embedding import InferenceEmbedding

        return InferenceEmbedding
    if name == "InferenceEmbeddingInterruptionSettings":
        from .inference_embedding_interruption_settings import InferenceEmbeddingInterruptionSettings

        return InferenceEmbeddingInterruptionSettings
    if name == "InferenceEmbeddingVoiceSettings":
        from .inference_embedding_voice_settings import InferenceEmbeddingVoiceSettings

        return InferenceEmbeddingVoiceSettings
    if name == "InferenceEmbeddingWebhookToolParams":
        from .inference_embedding_webhook_tool_params import InferenceEmbeddingWebhookToolParams

        return InferenceEmbeddingWebhookToolParams
    if name == "InsightSettings":
        from .insight_settings import InsightSettings

        return InsightSettings
    if name == "MessagingSettings":
        from .messaging_settings import MessagingSettings

        return MessagingSettings
    if name == "NodePosition":
        from .node_position import NodePosition

        return NodePosition
    if name == "Observability":
        from .observability import Observability

        return Observability
    if name == "PostConversationSettings":
        from .post_conversation_settings import PostConversationSettings

        return PostConversationSettings
    if name == "PrivacySettings":
        from .privacy_settings import PrivacySettings

        return PrivacySettings
    if name == "RetrievalTool":
        from .retrieval_tool import RetrievalTool

        return RetrievalTool
    if name == "SpeakNode":
        from .speak_node import SpeakNode

        return SpeakNode
    if name == "StartSpeakingPlan":
        from .start_speaking_plan import StartSpeakingPlan

        return StartSpeakingPlan
    if name == "TelephonySettings":
        from .telephony_settings import TelephonySettings

        return TelephonySettings
    if name == "TelnyxAvatarSettings":
        from .telnyx_avatar_settings import TelnyxAvatarSettings

        return TelnyxAvatarSettings
    if name == "ToolNode":
        from .tool_node import ToolNode

        return ToolNode
    if name == "TranscriptionChallenger":
        from .transcription_challenger import TranscriptionChallenger

        return TranscriptionChallenger
    if name == "TranscriptionEndpointingPlan":
        from .transcription_endpointing_plan import TranscriptionEndpointingPlan

        return TranscriptionEndpointingPlan
    if name == "TranscriptionFallbackModel":
        from .transcription_fallback_model import TranscriptionFallbackModel

        return TranscriptionFallbackModel
    if name == "TranscriptionSettings":
        from .transcription_settings import TranscriptionSettings

        return TranscriptionSettings
    if name == "TranscriptionSettingsConfig":
        from .transcription_settings_config import TranscriptionSettingsConfig

        return TranscriptionSettingsConfig
    if name == "WebsocketSettings":
        from .websocket_settings import WebsocketSettings

        return WebsocketSettings
    if name == "WidgetSettings":
        from .widget_settings import WidgetSettings

        return WidgetSettings
    if name == "AssistantDeleteResponse":
        from .assistant_delete_response import AssistantDeleteResponse

        return AssistantDeleteResponse
    if name == "AssistantChatResponse":
        from .assistant_chat_response import AssistantChatResponse

        return AssistantChatResponse
    if name == "AssistantSendSMSResponse":
        from .assistant_send_sms_response import AssistantSendSMSResponse

        return AssistantSendSMSResponse
    if name == "AssistantWhatsappResponse":
        from .assistant_whatsapp_response import AssistantWhatsappResponse

        return AssistantWhatsappResponse
    if name == "AudioTranscriptionResponseWord":
        from .audio_transcription_response_word import AudioTranscriptionResponseWord

        return AudioTranscriptionResponseWord
    if name == "AudioTranscribeResponse":
        from .audio_transcribe_response import AudioTranscribeResponse

        return AudioTranscribeResponse
    if name == "BucketIDs":
        from .bucket_ids import BucketIDs

        return BucketIDs
    if name == "RecursiveCluster":
        from .recursive_cluster import RecursiveCluster

        return RecursiveCluster
    if name == "ClusterRetrieveResponse":
        from .cluster_retrieve_response import ClusterRetrieveResponse

        return ClusterRetrieveResponse
    if name == "ClusterListResponse":
        from .cluster_list_response import ClusterListResponse

        return ClusterListResponse
    if name == "ClusterComputeResponse":
        from .cluster_compute_response import ClusterComputeResponse

        return ClusterComputeResponse
    if name == "Collection":
        from .collection import Collection

        return Collection
    if name == "CollectionEnvelope":
        from .collection_envelope import CollectionEnvelope

        return CollectionEnvelope
    if name == "Conversation":
        from .conversation import Conversation

        return Conversation
    if name == "ConversationRetrieveResponse":
        from .conversation_retrieve_response import ConversationRetrieveResponse

        return ConversationRetrieveResponse
    if name == "ConversationUpdateResponse":
        from .conversation_update_response import ConversationUpdateResponse

        return ConversationUpdateResponse
    if name == "ConversationListResponse":
        from .conversation_list_response import ConversationListResponse

        return ConversationListResponse
    if name == "ConversationRetrieveConversationsInsightsResponse":
        from .conversation_retrieve_conversations_insights_response import (
            ConversationRetrieveConversationsInsightsResponse,
        )

        return ConversationRetrieveConversationsInsightsResponse
    if name == "EmbeddingResponse":
        from .embedding_response import EmbeddingResponse

        return EmbeddingResponse
    if name == "EmbeddingRetrieveResponse":
        from .embedding_retrieve_response import EmbeddingRetrieveResponse

        return EmbeddingRetrieveResponse
    if name == "EmbeddingListResponse":
        from .embedding_list_response import EmbeddingListResponse

        return EmbeddingListResponse
    if name == "EmbeddingSimilaritySearchResponse":
        from .embedding_similarity_search_response import EmbeddingSimilaritySearchResponse

        return EmbeddingSimilaritySearchResponse
    if name == "Integration":
        from .integration import Integration

        return Integration
    if name == "IntegrationListResponse":
        from .integration_list_response import IntegrationListResponse

        return IntegrationListResponse
    if name == "McpServer":
        from .mcp_server import McpServer

        return McpServer
    if name == "McpStoreFieldMapping":
        from .mcp_store_field_mapping import McpStoreFieldMapping

        return McpStoreFieldMapping
    if name == "EventsListResponse":
        from .events_list_response import EventsListResponse

        return EventsListResponse
    if name == "InferenceMissionsMeta":
        from .inference_missions_meta import InferenceMissionsMeta

        return InferenceMissionsMeta
    if name == "MissionData":
        from .mission_data import MissionData

        return MissionData
    if name == "MissionResponse":
        from .mission_response import MissionResponse

        return MissionResponse
    if name == "PayToolParams":
        from .pay_tool_params import PayToolParams

        return PayToolParams
    if name == "SharedToolResponse":
        from .shared_tool_response import SharedToolResponse

        return SharedToolResponse
    if name == "UpdateDynamicVariablesToolParams":
        from .update_dynamic_variables_tool_params import UpdateDynamicVariablesToolParams

        return UpdateDynamicVariablesToolParams
    if name == "VisionToolParams":
        from .vision_tool_params import VisionToolParams

        return VisionToolParams
    if name == "Avatar":
        from .avatar import Avatar

        return Avatar
    if name == "AvatarResponse":
        from .avatar_response import AvatarResponse

        return AvatarResponse
    if name == "GPUSpec":
        from .gpu_spec import GPUSpec

        return GPUSpec
    if name == "ImageSpec":
        from .image_spec import ImageSpec

        return ImageSpec
    if name == "Sandbox":
        from .sandbox import Sandbox

        return Sandbox
    if name == "SandboxRespData":
        from .sandbox_resp_data import SandboxRespData

        return SandboxRespData
    if name == "SandboxRetrieveLogsResponse":
        from .sandbox_retrieve_logs_response import SandboxRetrieveLogsResponse

        return SandboxRetrieveLogsResponse
    if name == "SandboxRetrieveMetricsResponse":
        from .sandbox_retrieve_metrics_response import SandboxRetrieveMetricsResponse

        return SandboxRetrieveMetricsResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
