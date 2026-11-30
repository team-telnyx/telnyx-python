# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .community_stt_engine_model import CommunitySttEngineModel
from .community_stt_engine_status import CommunitySttEngineStatus
from .community_stt_engine_list_meta import CommunitySttEngineListMeta
from .community_stt_engine_visibility import CommunitySttEngineVisibility

__all__ = ["SttIntegrationRetrieveDiscoverableResponse", "Data"]


class Data(BaseModel):
    """
    A redacted projection of a community STT engine, safe to show across organizations — excludes owner identifiers, `contact_email`, and review-workflow fields.
    """

    id: str

    default_model: str
    """The model used when a call names none: the `name` of one of `models`.

    Always present; with a single model, it is that model.
    """

    models: List[CommunitySttEngineModel]
    """The models your engine offers, each with the languages it supports.

    A caller selects one by sending its `name` as `model` next to the engine's name;
    your engine receives it as the `model` connect parameter. At least one, up to
    20; each `name` is 1-32 characters: lowercase letters, digits, hyphens,
    underscores and dots, starting with a letter or digit. A model's
    `supported_languages` is its own list: a model that lists none accepts any
    language. Models and their languages are reviewed with the engine: changing them
    requires re-approval. Sending `models` replaces the whole list.
    """

    name: str
    """The engine's unique name.

    Send it as the engine (for example the start of `model` on an assistant).
    """

    status: CommunitySttEngineStatus
    """
    Whether the engine can serve traffic right now — independent of `visibility` and
    `review_status`. `draft`: not yet approved (new and awaiting its first review,
    rejected and awaiting a fix, or approved earlier and awaiting re-review after a
    review-sensitive change). `active`: serving traffic. `disabled`: owner-paused,
    reversible via `enable`. `suspended`: Telnyx-paused (an SLA or abuse action) —
    the owner cannot clear this by calling `enable`; Telnyx can reinstate it.
    """

    visibility: CommunitySttEngineVisibility
    """
    `private`: listed only for the owning organization, and usable only by it while
    `status` is `draft` or `active`. `public`: once `status` is `active`, listed for
    every organization via `GET /stt_integrations/discoverable` and usable by any
    organization, by the engine's `name`. A public engine that is not `active`
    (`draft`, `disabled` or `suspended`) is not usable by other organizations.
    """

    websocket_url: str

    connect_timeout_ms: Optional[int] = None

    created_at: Optional[datetime] = None

    data_retention_policy_url: Optional[str] = None

    documentation_url: Optional[str] = None
    """Where to learn how to get a key for this engine and how to use it."""

    supported_encodings: Optional[List[str]] = None

    supported_sample_rates: Optional[List[int]] = None


class SttIntegrationRetrieveDiscoverableResponse(BaseModel):
    data: List[Data]

    meta: CommunitySttEngineListMeta
