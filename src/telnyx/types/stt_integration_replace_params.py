# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable, Optional
from typing_extensions import Literal, TypedDict

__all__ = ["SttIntegrationReplaceParams"]


class SttIntegrationReplaceParams(TypedDict, total=False):
    connect_timeout_ms: int

    contact_email: Optional[str]
    """Send `null` to clear it; omit the field to leave it unchanged."""

    data_retention_policy_url: Optional[str]
    """Send `null` to clear it; omit the field to leave it unchanged."""

    default_model: str
    """The model used when a call names none.

    Must be the `name` of one of `models`. Required when the engine has more than
    one model; with a single model it is that model and may be omitted.
    """

    documentation_url: Optional[str]
    """
    An `https://` page where callers learn how to get a key for your engine and how
    to use it, with a host and no credentials in it, at most 2048 characters. Send
    `null` to clear it; omit the field to leave it unchanged.
    """

    fallback_engine: Optional[str]
    """Send `null` to clear it; omit the field to leave it unchanged."""

    models: Iterable["CommunitySttEngineModelParam"]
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
    """
    The engine's unique name, and how you select it: send it as the engine (the
    start of `model` on an assistant, `<name>` or `<name>/<model>`;
    `transcription_engine` on Call Control and WebSocket streaming;
    `transcriptionEngine` in TeXML) together with your own key (`api_key_ref`). 1-64
    characters: lowercase letters, digits, hyphens and underscores, starting with a
    letter or digit. Vendor names (`deepgram`, `azure`, `telnyx`, `google`, `xai`,
    `assemblyai`, `speechmatics`, `soniox`, `parakeet`, `nvidia`, `omi-health`,
    `humain`, `reson8`, `cohere`, `fish`, `fishaudio`, `fish-audio`, `openai`,
    `distil-whisper`, and the spellings `omi_health`, `distil_whisper`,
    `fish_audio`, `deepgram-flux` and `deepgram_flux`), Deepgram's models written
    without the vendor (`flux`, `flux-multi`, `nova-2`, `nova-3` and
    `nova-3-medical`), the legacy engine codes `a` and `b`, and `custom` are
    reserved. Unique across all Telnyx accounts and cannot be changed after
    creation.
    """

    supported_encodings: List[Literal["linear16", "linear32", "mulaw", "alaw", "opus", "amr_nb", "speex"]]
    """
    Audio formats your engine accepts: any of `linear16`, `linear32`, `mulaw`,
    `alaw`, `opus`, `amr_nb` and `speex`. It must include `linear32`, the format
    calls and AI Assistants send. Declaring none (or an empty list) means your
    engine receives `linear16`, `linear32`, `mulaw` or `alaw`; to receive `opus`,
    `amr_nb` or `speex`, list them.
    """

    supported_sample_rates: Iterable[int]
    """Audio sample rates (Hz) your engine accepts, from 1 to 48000.

    It must include `16000`, the rate calls and AI Assistants send. Declaring none
    (or an empty list) means your engine receives 8000 or 16000 Hz audio; to receive
    any other rate, list it.
    """

    visibility: "CommunitySttEngineVisibility"
    """
    `private`: listed only for the owning organization, and usable only by it while
    `status` is `draft` or `active`. `public`: once `status` is `active`, listed for
    every organization via `GET /stt_integrations/discoverable` and usable by any
    organization, by the engine's `name`. A public engine that is not `active`
    (`draft`, `disabled` or `suspended`) is not usable by other organizations.
    """

    websocket_url: str
    """
    Must be a `wss://` URL with a host on the public internet; the same rules as
    when registering.
    """


from .community_stt_engine_visibility import CommunitySttEngineVisibility
from .community_stt_engine_model_param import CommunitySttEngineModelParam
