# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Iterable, Optional
from typing_extensions import TypedDict

from ..._types import SequenceNotStr

__all__ = ["AssistantUpdateParams"]


class AssistantUpdateParams(TypedDict, total=False):
    a2a_agents: Iterable["AssistantA2AAgentParam"]
    """A2A agents this assistant can delegate to.

    Tools are not stored here: at the start of every conversation each agent's card
    is fetched and one tool is derived per skill the card advertises, named
    `a2a_<name>_<skill_id>`. The following limits are not enforced when the
    assistant is saved, and anything past them is dropped when the conversation
    starts: 64 agents per assistant, 64 skills per card, 128 derived tools per
    assistant, and a 6 second budget for all card fetches combined. An agent whose
    card cannot be fetched costs the assistant that capability for the conversation;
    it does not fail the call. Omit this field to leave the assistant's agents
    unchanged; send an empty array to remove them all.
    """

    avatar_settings: Optional["AvatarSettingsRequestParam"]
    """Configuration for the Telnyx open-source avatar provider.

    Use a stock avatar or an organization-owned custom avatar returned by the
    Avatars API. Discover the available stock catalog with GET /v2/ai/avatars and
    filter[avatar_type]=stock; follow meta.total_pages to load every page. Set
    exactly one non-null background selector: `background_id` for a preset, or
    `background_color` for a solid color. Omit the unused selector or set it to
    null. Both set, neither set, or an invalid color returns HTTP 400. Saved
    configurations return only the selected background field. The selected
    background is composited behind the avatar across the full video frame before
    video encoding; it applies when a new avatar session starts. Updating the saved
    configuration does not change an active session.
    """

    conversation_flow: "ConversationFlowReqParam"
    """Conversation flow as supplied by API clients (create / update).

    A directed graph of `FlowNodeReq` connected by `FlowEdge`s. Validation enforces
    unique node/edge IDs, that `start_node_id` references a real node, and that
    every edge's endpoints reference real nodes.
    """

    delegation_settings: "DelegationSettingsParam"
    """
    Splits the conversation between a frontend model that talks to the caller and a
    backend model that does the work. On the GPT-Live route the frontend model
    cannot call tools at all — when it needs something done it raises a delegation
    and waits. On the chat completion route the frontend keeps a single `delegate`
    tool that returns immediately, so the conversation carries on while the backend
    works. Either way the backend's answer is spoken as commentary or kept as silent
    context, depending on `speak_results`.
    """

    description: str

    dynamic_variables: Dict[str, object]
    """Map of dynamic variables and their default values"""

    dynamic_variables_webhook_timeout_ms: int
    """Timeout in milliseconds for the dynamic variables webhook.

    Must be between 1 and 10000 ms. If the webhook does not respond within this
    timeout, the call proceeds with default values. See the
    [dynamic variables guide](https://developers.telnyx.com/docs/inference/ai-assistants/dynamic-variables).
    """

    dynamic_variables_webhook_url: str
    """
    If `dynamic_variables_webhook_url` is set, Telnyx sends a POST request to this
    URL at the start of the conversation to resolve dynamic variables. **Gotcha:**
    the webhook response must wrap variables under a top-level `dynamic_variables`
    object, e.g. `{"dynamic_variables": {"customer_name": "Jane"}}`. Returning a
    flat object will be ignored and variables will fall back to their defaults. See
    the
    [dynamic variables guide](https://developers.telnyx.com/docs/inference/ai-assistants/dynamic-variables)
    for the full request/response format and timeout behavior.
    """

    enabled_features: List["EnabledFeatures"]

    external_llm: "ExternalLlmReqParam"

    fallback_config: "FallbackConfigReqParam"

    greeting: str
    """Text that the assistant will use to start the conversation.

    This may be templated with
    [dynamic variables](https://developers.telnyx.com/docs/inference/ai-assistants/dynamic-variables).
    Use an empty string to have the assistant wait for the user to speak first. Use
    the special value `<assistant-speaks-first-with-model-generated-message>` to
    have the assistant generate the greeting based on the system instructions.
    """

    insight_settings: "InsightSettingsParam"

    instructions: str
    """System instructions for the assistant.

    These may be templated with
    [dynamic variables](https://developers.telnyx.com/docs/inference/ai-assistants/dynamic-variables)
    """

    integrations: Iterable["AssistantIntegrationParam"]
    """Connected integrations attached to the assistant.

    The catalog of available integrations is at `/ai/integrations`; the user's
    connected integrations are at `/ai/integrations/connections`. Each item
    references a catalog integration by `integration_id`.
    """

    interruption_settings: "InferenceEmbeddingInterruptionSettingsParam"
    """
    Settings for interruptions and how the assistant decides the user has finished
    speaking. These timings are most relevant when using non turn-taking
    transcription models. For turn-taking models like `deepgram/flux`, end-of-turn
    behavior is controlled by the transcription end-of-turn settings under
    `transcription.settings` (`eot_threshold`, `eot_timeout_ms`,
    `eager_eot_threshold`).
    """

    llm_api_key_ref: str
    """
    This is only needed when using third-party inference providers selected by
    `model`. The `identifier` for an integration secret
    [/v2/integration_secrets](https://developers.telnyx.com/api-reference/integration-secrets/create-a-secret)
    that refers to your LLM provider's API key. For bring-your-own endpoint
    authentication, use `external_llm.llm_api_key_ref` instead. Warning: Free plans
    are unlikely to work with this integration.
    """

    mcp_servers: Iterable["AssistantMcpServerParam"]
    """MCP servers attached to the assistant.

    Create MCP servers with `/ai/mcp_servers`, then reference them by `id` here.
    """

    messaging_settings: "MessagingSettingsParam"

    model: str
    """ID of the model to use when `external_llm` is not set.

    You can use the
    [Get models API](https://developers.telnyx.com/api-reference/openai-chat/get-available-models-openai-compatible)
    to see available models. If `external_llm` is provided, the assistant uses
    `external_llm` instead of this field. If neither `model` nor `external_llm` is
    provided, Telnyx applies the default model.
    """

    name: str

    observability_settings: "ObservabilityReqParam"

    post_conversation_settings: "PostConversationSettingsReqParam"
    """Configuration for post-conversation processing.

    When enabled, the assistant receives one additional LLM turn after the
    conversation ends, allowing it to execute final tool calls such as sending a
    summary or updating a record via webhook or function tools. Integration and MCP
    server tools are not available post-conversation; call-control tools (e.g.
    hangup, transfer) are also unavailable.
    """

    privacy_settings: "PrivacySettingsParam"

    promote_to_main: bool
    """Indicates whether the assistant should be promoted to the main version.

    Defaults to true.
    """

    tags: SequenceNotStr[str]
    """Tags associated with the assistant.

    Tags can also be managed with the assistant tag endpoints.
    """

    telephony_settings: "TelephonySettingsParam"

    tool_ids: SequenceNotStr[str]
    """IDs of shared tools to attach to the assistant.

    New integrations should prefer `tool_ids` over inline `tools`. On update, a sent
    `tool_ids` array fully replaces the assistant's attached shared tools; omit the
    field to leave them unchanged. Single-instance tool types are counted across
    inline `tools` and `tool_ids` combined, so attaching a shared tool of such a
    type when an instance already exists returns HTTP 400 with error code 10015.
    """

    tools: Iterable["AssistantToolParam"]
    """Deprecated for new integrations.

    Inline tool definitions available to the assistant. Prefer `tool_ids` to attach
    shared tools created with the AI Tools endpoints. On update, a sent `tools`
    array fully replaces the assistant's inline tools; omit the field to leave the
    inline tools unchanged. Each tool type except `function`, `webhook`, and
    `client_side_tool` allows at most one instance per assistant, counted across
    inline `tools` and shared `tool_ids` combined — sending a duplicate of such a
    type returns HTTP 400 with error code 10015. Responses merge shared tools into
    `tools` with `shared: true`; when updating, omit those tools from the `tools`
    array and manage them through `tool_ids` instead.
    """

    transcription: "TranscriptionSettingsParam"

    version_name: str
    """Human-readable name for the assistant version."""

    voice_settings: "InferenceEmbeddingVoiceSettingsParam"

    websocket_settings: "WebsocketSettingsParam"
    """
    Streams conversation and telephony events to a WebSocket server you host, and
    accepts messages injected back into the conversation. Telnyx opens the
    connection as a client, once per conversation. Delivery is best effort
    throughout: while the connection is down events are dropped rather than queued,
    and no socket failure is ever allowed to affect the call.
    """

    widget_settings: "WidgetSettingsParam"
    """Configuration settings for the assistant's web widget."""


from .enabled_features import EnabledFeatures
from .assistant_tool_param import AssistantToolParam
from .widget_settings_param import WidgetSettingsParam
from .external_llm_req_param import ExternalLlmReqParam
from .insight_settings_param import InsightSettingsParam
from .privacy_settings_param import PrivacySettingsParam
from .observability_req_param import ObservabilityReqParam
from .messaging_settings_param import MessagingSettingsParam
from .telephony_settings_param import TelephonySettingsParam
from .websocket_settings_param import WebsocketSettingsParam
from .delegation_settings_param import DelegationSettingsParam
from .fallback_config_req_param import FallbackConfigReqParam
from .assistant_a2_a_agent_param import AssistantA2AAgentParam
from .assistant_mcp_server_param import AssistantMcpServerParam
from .assistant_integration_param import AssistantIntegrationParam
from .conversation_flow_req_param import ConversationFlowReqParam
from .transcription_settings_param import TranscriptionSettingsParam
from .avatar_settings_request_param import AvatarSettingsRequestParam
from .post_conversation_settings_req_param import PostConversationSettingsReqParam
from .inference_embedding_voice_settings_param import InferenceEmbeddingVoiceSettingsParam
from .inference_embedding_interruption_settings_param import InferenceEmbeddingInterruptionSettingsParam
