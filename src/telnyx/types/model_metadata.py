# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["ModelMetadata"]


class ModelMetadata(BaseModel):
    """Metadata for a model available on Telnyx Inference.

    Returned by `GET /v2/ai/openai/models` (and the deprecated `GET /v2/ai/models`). Open-source models live under their Hugging Face organization (e.g. `moonshotai/Kimi-K2.6`, `zai-org/GLM-5.1-FP8`, `MiniMaxAI/MiniMax-M2.7`); fine-tuned models are owned by the Telnyx organization that trained them.
    """

    id: str
    """Model identifier.

    For open-source models, follows the `{organization}/{model_name}` convention
    from Hugging Face (e.g. `moonshotai/Kimi-K2.6`).
    """

    context_length: int
    """
    Maximum total tokens (prompt + completion) supported by the model in a single
    request.
    """

    created: datetime
    """Timestamp at which the model was registered on Telnyx Inference (ISO 8601)."""

    languages: List[str]
    """ISO language codes the model supports (e.g. `en`, `es`)."""

    license: str
    """License the model is distributed under, e.g.

    `Apache 2.0`, `MIT`, `Llama 3 Community License`.
    """

    organization: str
    """
    Organization that originally published the model, matching the prefix of `id`
    for open-source models.
    """

    owned_by: str
    """Owner of the model.

    `Telnyx` for Telnyx-hosted open-source models, the upstream provider name for
    proxied models, or the Telnyx organization id for fine-tuned models.
    """

    parameters: int
    """Total parameter count of the model."""

    tier: Literal["small", "medium", "large", "unlisted"]
    """Billing tier the model belongs to.

    Used together with `pricing` to determine cost per 1M tokens.
    """

    base_model: Optional[str] = None
    """Base model the fine-tuned model was trained from.

    Only set for fine-tuned models.
    """

    beta: Optional[bool] = None
    """Whether the model is in preview.

    New Telnyx-hosted models launch in preview; the label is removed once the model
    is established.
    """

    description: Optional[str] = None
    """Short, human-readable summary of what the model is best suited for."""

    is_fine_tunable: Optional[bool] = None
    """Whether the model can be used as a base for fine-tuning.

    Fine-tuning jobs are no longer served by the Telnyx API.
    """

    is_vision_supported: Optional[bool] = None
    """
    Whether the model accepts image inputs in chat completions (multimodal vision
    support).
    """

    max_completion_tokens: Optional[int] = None
    """Model-specific completion-token ceiling.

    For Chat Completions, this value clamps explicit output limits and the 8192
    default when that default applies. Models excluded from the default leave an
    omitted or null output limit unset for the serving engine, even when this
    metadata declares a ceiling; see `ChatCompletionRequest.max_tokens` for the
    hosted default and exclusion lists. This field does not report the effective
    default. `null` means no separate completion ceiling is declared; input and
    output together must still fit `context_length`.
    """

    object: Optional[str] = None
    """Object type. Always `model`."""

    parameters_str: Optional[str] = None
    """Human-readable parameter count, e.g. `1.0T`, `753.9B`, `8B`."""

    pricing: Optional[Dict[str, str]] = None
    """Mapping of token kind to price, as strings to preserve precision.

    Typical keys are `prompt`, `cached_prompt`, and `completion`. When pricing is
    available the block also includes `currency` (ISO 4217 code matching the
    account's configured billing currency) and `unit` (the denomination the prices
    are quoted in, currently always `1M_tokens` for token-priced models).
    """

    recommended_for_assistants: Optional[bool] = None
    """
    Whether Telnyx currently recommends this model as the LLM powering a Telnyx AI
    Assistant.
    """

    regions: Optional[List[str]] = None
    """Public region names where the model is currently deployed (e.g.

    `us-central-1`, `eu-central-1`).
    """

    service_tiers: Optional[List[Literal["default", "priority", "flex"]]] = None
    """Service tiers supported by this Telnyx-hosted model.

    Use one of these values as `service_tier` in Chat Completions or Responses
    requests. This field is omitted for externally hosted models.
    """

    supported_reasoning_efforts: Optional[List[Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"]]] = (
        None
    )
    """
    Reasoning-effort values this reasoning model accepts on Chat Completions and
    Responses (`reasoning.effort`). Use one of these values as `reasoning_effort`;
    any other value is rejected with a `400` error naming the value and the
    supported set. This field is omitted for models that do not reason.
    """

    task: Optional[str] = None
    """Primary task the model is intended for, e.g.

    `text-generation`, `audio-text-to-text`, `feature-extraction` (embeddings).
    """
