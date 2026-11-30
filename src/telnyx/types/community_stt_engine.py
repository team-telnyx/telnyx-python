# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .community_stt_engine_model import CommunitySttEngineModel
from .community_stt_engine_status import CommunitySttEngineStatus
from .community_stt_engine_visibility import CommunitySttEngineVisibility

__all__ = ["CommunitySttEngine"]


class CommunitySttEngine(BaseModel):
    """The full record of a community STT engine you own.

    Select it by the engine's `name` (not its `id`), with your own key for it (`api_key_ref`): on an assistant, `model` is the name, or `<name>/<model>` for one of its `models`; on Call Control, WebSocket streaming and TeXML, the name goes in the engine field and the model in a separate field.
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

    organization_id: str

    status: CommunitySttEngineStatus
    """
    Whether the engine can serve traffic right now — independent of `visibility` and
    `review_status`. `draft`: not yet approved (new and awaiting its first review,
    rejected and awaiting a fix, or approved earlier and awaiting re-review after a
    review-sensitive change). `active`: serving traffic. `disabled`: owner-paused,
    reversible via `enable`. `suspended`: Telnyx-paused (an SLA or abuse action) —
    the owner cannot clear this by calling `enable`; Telnyx can reinstate it.
    """

    user_id: str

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

    contact_email: Optional[str] = None

    created_at: Optional[datetime] = None

    data_retention_policy_url: Optional[str] = None

    documentation_url: Optional[str] = None
    """
    An `https://` page where callers learn how to get a key for your engine and how
    to use it.
    """

    fallback_engine: Optional[str] = None

    review_notes: Optional[str] = None
    """An admin's note, set only alongside a `rejected` review decision."""

    review_status: Optional[Literal["pending", "approved", "rejected"]] = None
    """`pending`: submitted, awaiting an admin decision.

    `approved`: currently approved for its last-submitted configuration. `rejected`:
    the last submission was declined; see `review_notes`. `null`: never submitted,
    or a since-approved engine had a review-sensitive field change and needs
    re-approval.
    """

    reviewed_at: Optional[datetime] = None

    supported_encodings: Optional[List[str]] = None

    supported_sample_rates: Optional[List[int]] = None

    updated_at: Optional[datetime] = None
