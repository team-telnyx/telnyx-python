# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["SttIntegrationCreateParams"]


class SttIntegrationCreateParams(TypedDict, total=False):
    models: Required[Iterable["CommunitySttEngineModelParam"]]
    """The models your engine offers, each with the languages it supports.

    A caller selects one by sending its `name` as `model` next to the engine's name;
    your engine receives it as the `model` connect parameter. At least one, up to
    20; each `name` is 1-32 characters: lowercase letters, digits, hyphens,
    underscores and dots, starting with a letter or digit. A model's
    `supported_languages` is its own list: a model that lists none accepts any
    language. Models and their languages are reviewed with the engine: changing them
    requires re-approval. Sending `models` replaces the whole list.
    """

    name: Required[str]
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

    websocket_url: Required[str]
    """The engine's WebSocket endpoint.

    Must be a `wss://` URL with a host on the public internet: plaintext `ws://`,
    private, loopback, link-local, shared (carrier-grade NAT), benchmarking,
    documentation, multicast and reserved addresses, numeric spellings of an address
    other than the plain dotted form, and internal hostnames (single-label names and
    names ending in `.local`, `.internal`, `.consul`, `.svc` or `.telnyx.io`, for
    example) are rejected. Do not embed credentials in the URL: a query parameter
    whose name looks like a credential (it contains `token`, `key`, `secret`,
    `password`, `pwd`, `auth`, `credential` or `bearer`) is rejected, and callers
    send their own key.
    """

    connect_timeout_ms: int
    """How long a caller waits for your engine's WebSocket handshake before giving up."""

    contact_email: str
    """
    Not shown on `GET /stt_integrations/discoverable`; visible only on your own
    engine record.
    """

    data_retention_policy_url: str

    default_model: Optional[str]
    """The model used when a call names none.

    Must be the `name` of one of `models`. Required when the engine has more than
    one model; with a single model it is that model and may be omitted.
    """

    documentation_url: str
    """
    An `https://` page where callers learn how to get a key for your engine and how
    to use it, with a host and no credentials in it, at most 2048 characters. Shown
    in `GET /stt_integrations/discoverable`.
    """

    fallback_engine: str
    """
    Stored for your own reference only — not currently read by any caller, so
    setting it has no effect on call behavior yet.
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


from .community_stt_engine_visibility import CommunitySttEngineVisibility
from .community_stt_engine_model_param import CommunitySttEngineModelParam
