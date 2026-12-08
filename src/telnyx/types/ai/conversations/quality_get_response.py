# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ...._models import BaseModel
from .conversation_quality import ConversationQuality

__all__ = ["QualityGetResponse"]


class QualityGetResponse(BaseModel):
    data: ConversationQuality
    """Per-call quality record of an AI Assistant voice call.

    See
    [Call quality signals](https://developers.telnyx.com/docs/inference/ai-insights/call-quality)
    for definitions.
    """
