# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Iterable, Optional
from typing_extensions import Literal

import httpx

from ..types import (
    CommunitySttEngineStatus,
    CommunitySttEngineVisibility,
    stt_integration_list_params,
    stt_integration_create_params,
    stt_integration_update_params,
    stt_integration_replace_params,
    stt_integration_retrieve_discoverable_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.community_stt_engine import CommunitySttEngine
from ..types.community_stt_engine_status import CommunitySttEngineStatus
from ..types.stt_integration_list_response import SttIntegrationListResponse
from ..types.community_stt_engine_visibility import CommunitySttEngineVisibility
from ..types.community_stt_engine_model_param import CommunitySttEngineModelParam
from ..types.stt_integration_retrieve_discoverable_response import SttIntegrationRetrieveDiscoverableResponse

__all__ = ["SttIntegrationsResource", "AsyncSttIntegrationsResource"]


class SttIntegrationsResource(SyncAPIResource):
    """
    Register and manage speech-to-text (STT) engines you publish, and find the public engines other organizations published, so an AI Assistant, TeXML, Call Control or a WebSocket session can transcribe with one, using your own key for it, instead of a Telnyx-integrated vendor.
    """

    @cached_property
    def with_raw_response(self) -> SttIntegrationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return SttIntegrationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SttIntegrationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return SttIntegrationsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        models: Iterable[CommunitySttEngineModelParam],
        name: str,
        websocket_url: str,
        connect_timeout_ms: int | Omit = omit,
        contact_email: str | Omit = omit,
        data_retention_policy_url: str | Omit = omit,
        default_model: Optional[str] | Omit = omit,
        documentation_url: str | Omit = omit,
        fallback_engine: str | Omit = omit,
        supported_encodings: List[Literal["linear16", "linear32", "mulaw", "alaw", "opus", "amr_nb", "speex"]]
        | Omit = omit,
        supported_sample_rates: Iterable[int] | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """Register a WebSocket speech-to-text engine.

        The engine starts at `status: draft`
        and cannot serve other organizations' traffic until an admin approves it (your
        own organization can try it with its own key meanwhile). It is
        `visibility: private` unless you set `public`: a private engine can be used only
        by your organization, a public one by any organization once it is `active`. See
        the [Community STT engines guide](/docs/voice/stt/community-engines) for the
        full review flow.

        `websocket_url` must be `wss://` with a real host; a plain `ws://` URL is
        rejected, and so is a credential embedded in it. Callers bring their own key for
        your engine: Telnyx stores none, so there is nothing to register here. The
        engine needs at least one `models` entry.

        Args:
          models: The models your engine offers, each with the languages it supports. A caller
              selects one by sending its `name` as `model` next to the engine's name; your
              engine receives it as the `model` connect parameter. At least one, up to 20;
              each `name` is 1-32 characters: lowercase letters, digits, hyphens, underscores
              and dots, starting with a letter or digit. A model's `supported_languages` is
              its own list: a model that lists none accepts any language. Models and their
              languages are reviewed with the engine: changing them requires re-approval.
              Sending `models` replaces the whole list.

          name: The engine's unique name, and how you select it: send it as the engine (the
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

          websocket_url: The engine's WebSocket endpoint. Must be a `wss://` URL with a host on the
              public internet: plaintext `ws://`, private, loopback, link-local, shared
              (carrier-grade NAT), benchmarking, documentation, multicast and reserved
              addresses, numeric spellings of an address other than the plain dotted form, and
              internal hostnames (single-label names and names ending in `.local`,
              `.internal`, `.consul`, `.svc` or `.telnyx.io`, for example) are rejected. Do
              not embed credentials in the URL: a query parameter whose name looks like a
              credential (it contains `token`, `key`, `secret`, `password`, `pwd`, `auth`,
              `credential` or `bearer`) is rejected, and callers send their own key.

          connect_timeout_ms: How long a caller waits for your engine's WebSocket handshake before giving up.

          contact_email: Not shown on `GET /stt_integrations/discoverable`; visible only on your own
              engine record.

          default_model: The model used when a call names none. Must be the `name` of one of `models`.
              Required when the engine has more than one model; with a single model it is that
              model and may be omitted.

          documentation_url: An `https://` page where callers learn how to get a key for your engine and how
              to use it, with a host and no credentials in it, at most 2048 characters. Shown
              in `GET /stt_integrations/discoverable`.

          fallback_engine: Stored for your own reference only — not currently read by any caller, so
              setting it has no effect on call behavior yet.

          supported_encodings: Audio formats your engine accepts: any of `linear16`, `linear32`, `mulaw`,
              `alaw`, `opus`, `amr_nb` and `speex`. It must include `linear32`, the format
              calls and AI Assistants send. Declaring none (or an empty list) means your
              engine receives `linear16`, `linear32`, `mulaw` or `alaw`; to receive `opus`,
              `amr_nb` or `speex`, list them.

          supported_sample_rates: Audio sample rates (Hz) your engine accepts, from 1 to 48000. It must include
              `16000`, the rate calls and AI Assistants send. Declaring none (or an empty
              list) means your engine receives 8000 or 16000 Hz audio; to receive any other
              rate, list it.

          visibility: `private`: listed only for the owning organization, and usable only by it while
              `status` is `draft` or `active`. `public`: once `status` is `active`, listed for
              every organization via `GET /stt_integrations/discoverable` and usable by any
              organization, by the engine's `name`. A public engine that is not `active`
              (`draft`, `disabled` or `suspended`) is not usable by other organizations.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/stt_integrations",
            body=maybe_transform(
                {
                    "models": models,
                    "name": name,
                    "websocket_url": websocket_url,
                    "connect_timeout_ms": connect_timeout_ms,
                    "contact_email": contact_email,
                    "data_retention_policy_url": data_retention_policy_url,
                    "default_model": default_model,
                    "documentation_url": documentation_url,
                    "fallback_engine": fallback_engine,
                    "supported_encodings": supported_encodings,
                    "supported_sample_rates": supported_sample_rates,
                    "visibility": visibility,
                },
                stt_integration_create_params.SttIntegrationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """
        Retrieve one of your own community STT engines by ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/stt_integrations/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    def update(
        self,
        id: str,
        *,
        connect_timeout_ms: int | Omit = omit,
        contact_email: Optional[str] | Omit = omit,
        data_retention_policy_url: Optional[str] | Omit = omit,
        default_model: str | Omit = omit,
        documentation_url: Optional[str] | Omit = omit,
        fallback_engine: Optional[str] | Omit = omit,
        models: Iterable[CommunitySttEngineModelParam] | Omit = omit,
        name: str | Omit = omit,
        supported_encodings: List[Literal["linear16", "linear32", "mulaw", "alaw", "opus", "amr_nb", "speex"]]
        | Omit = omit,
        supported_sample_rates: Iterable[int] | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        websocket_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """Update one of your own community STT engines.

        `PATCH` behaves the same as `PUT`:
        only the fields you send are changed. `name` cannot be changed after creation:
        it may be sent only if it equals the engine's current name, otherwise the
        request is rejected with a `422`. Changing `websocket_url`, any `supported_*`
        field, `models` (including any model's `supported_languages`), `default_model`,
        or narrowing-to-public `visibility` invalidates an existing approval — the
        engine returns to `review_status: null` and must be re-reviewed, since what was
        approved is no longer what's being served.

        Args:
          contact_email: Send `null` to clear it; omit the field to leave it unchanged.

          data_retention_policy_url: Send `null` to clear it; omit the field to leave it unchanged.

          default_model: The model used when a call names none. Must be the `name` of one of `models`.
              Required when the engine has more than one model; with a single model it is that
              model and may be omitted.

          documentation_url: An `https://` page where callers learn how to get a key for your engine and how
              to use it, with a host and no credentials in it, at most 2048 characters. Send
              `null` to clear it; omit the field to leave it unchanged.

          fallback_engine: Send `null` to clear it; omit the field to leave it unchanged.

          models: The models your engine offers, each with the languages it supports. A caller
              selects one by sending its `name` as `model` next to the engine's name; your
              engine receives it as the `model` connect parameter. At least one, up to 20;
              each `name` is 1-32 characters: lowercase letters, digits, hyphens, underscores
              and dots, starting with a letter or digit. A model's `supported_languages` is
              its own list: a model that lists none accepts any language. Models and their
              languages are reviewed with the engine: changing them requires re-approval.
              Sending `models` replaces the whole list.

          name: The engine's unique name, and how you select it: send it as the engine (the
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

          supported_encodings: Audio formats your engine accepts: any of `linear16`, `linear32`, `mulaw`,
              `alaw`, `opus`, `amr_nb` and `speex`. It must include `linear32`, the format
              calls and AI Assistants send. Declaring none (or an empty list) means your
              engine receives `linear16`, `linear32`, `mulaw` or `alaw`; to receive `opus`,
              `amr_nb` or `speex`, list them.

          supported_sample_rates: Audio sample rates (Hz) your engine accepts, from 1 to 48000. It must include
              `16000`, the rate calls and AI Assistants send. Declaring none (or an empty
              list) means your engine receives 8000 or 16000 Hz audio; to receive any other
              rate, list it.

          visibility: `private`: listed only for the owning organization, and usable only by it while
              `status` is `draft` or `active`. `public`: once `status` is `active`, listed for
              every organization via `GET /stt_integrations/discoverable` and usable by any
              organization, by the engine's `name`. A public engine that is not `active`
              (`draft`, `disabled` or `suspended`) is not usable by other organizations.

          websocket_url: Must be a `wss://` URL with a host on the public internet; the same rules as
              when registering.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/stt_integrations/{id}", id=id),
            body=maybe_transform(
                {
                    "connect_timeout_ms": connect_timeout_ms,
                    "contact_email": contact_email,
                    "data_retention_policy_url": data_retention_policy_url,
                    "default_model": default_model,
                    "documentation_url": documentation_url,
                    "fallback_engine": fallback_engine,
                    "models": models,
                    "name": name,
                    "supported_encodings": supported_encodings,
                    "supported_sample_rates": supported_sample_rates,
                    "visibility": visibility,
                    "websocket_url": websocket_url,
                },
                stt_integration_update_params.SttIntegrationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    def list(
        self,
        *,
        page: stt_integration_list_params.Page | Omit = omit,
        status: CommunitySttEngineStatus | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SttIntegrationListResponse:
        """
        List every community STT engine your organization has registered, at any status
        or visibility. Use `GET /stt_integrations/discoverable` instead to also see
        other organizations' public, active engines.

        Args:
          page: Consolidated page parameter (deepObject style). Originally: page[size],
              page[number]

          status: Filter by status.

          visibility: Filter by visibility.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/stt_integrations",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "status": status,
                        "visibility": visibility,
                    },
                    stt_integration_list_params.SttIntegrationListParams,
                ),
            ),
            cast_to=SttIntegrationListResponse,
        )

    def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete one of your own community STT engines.

        The engine disappears from every
        listing and lookup and can no longer serve traffic, but its `name` stays
        reserved for your organization: no other organization can register it, and you
        can register it again later. An assistant or call still configured with that
        engine name cannot use it until an engine with that name exists again.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/stt_integrations/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def disable(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """
        Pause an `active` engine so it stops serving traffic, without deleting it.
        Owner-initiated and owner-reversible via `enable`. Only an `active` engine can
        be disabled. While an engine is disabled, no organization can use it, including
        other organizations if it is `public`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/stt_integrations/{id}/disable", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    def enable(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """Resume a `disabled` engine.

        Only a `disabled` engine can be enabled — this
        cannot clear a Telnyx-initiated `suspended` status (an SLA or abuse action).
        Contact support if your engine is suspended.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/stt_integrations/{id}/enable", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    def replace(
        self,
        id: str,
        *,
        connect_timeout_ms: int | Omit = omit,
        contact_email: Optional[str] | Omit = omit,
        data_retention_policy_url: Optional[str] | Omit = omit,
        default_model: str | Omit = omit,
        documentation_url: Optional[str] | Omit = omit,
        fallback_engine: Optional[str] | Omit = omit,
        models: Iterable[CommunitySttEngineModelParam] | Omit = omit,
        name: str | Omit = omit,
        supported_encodings: List[Literal["linear16", "linear32", "mulaw", "alaw", "opus", "amr_nb", "speex"]]
        | Omit = omit,
        supported_sample_rates: Iterable[int] | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        websocket_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """Update one of your own community STT engines.

        Only the fields you send are
        changed. `name` cannot be changed after creation: it may be sent only if it
        equals the engine's current name, otherwise the request is rejected with a
        `422`. Changing `websocket_url`, any `supported_*` field, `models` (including
        any model's `supported_languages`), `default_model`, or narrowing-to-public
        `visibility` invalidates an existing approval — the engine returns to
        `review_status: null` and must be re-reviewed, since what was approved is no
        longer what's being served.

        Args:
          contact_email: Send `null` to clear it; omit the field to leave it unchanged.

          data_retention_policy_url: Send `null` to clear it; omit the field to leave it unchanged.

          default_model: The model used when a call names none. Must be the `name` of one of `models`.
              Required when the engine has more than one model; with a single model it is that
              model and may be omitted.

          documentation_url: An `https://` page where callers learn how to get a key for your engine and how
              to use it, with a host and no credentials in it, at most 2048 characters. Send
              `null` to clear it; omit the field to leave it unchanged.

          fallback_engine: Send `null` to clear it; omit the field to leave it unchanged.

          models: The models your engine offers, each with the languages it supports. A caller
              selects one by sending its `name` as `model` next to the engine's name; your
              engine receives it as the `model` connect parameter. At least one, up to 20;
              each `name` is 1-32 characters: lowercase letters, digits, hyphens, underscores
              and dots, starting with a letter or digit. A model's `supported_languages` is
              its own list: a model that lists none accepts any language. Models and their
              languages are reviewed with the engine: changing them requires re-approval.
              Sending `models` replaces the whole list.

          name: The engine's unique name, and how you select it: send it as the engine (the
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

          supported_encodings: Audio formats your engine accepts: any of `linear16`, `linear32`, `mulaw`,
              `alaw`, `opus`, `amr_nb` and `speex`. It must include `linear32`, the format
              calls and AI Assistants send. Declaring none (or an empty list) means your
              engine receives `linear16`, `linear32`, `mulaw` or `alaw`; to receive `opus`,
              `amr_nb` or `speex`, list them.

          supported_sample_rates: Audio sample rates (Hz) your engine accepts, from 1 to 48000. It must include
              `16000`, the rate calls and AI Assistants send. Declaring none (or an empty
              list) means your engine receives 8000 or 16000 Hz audio; to receive any other
              rate, list it.

          visibility: `private`: listed only for the owning organization, and usable only by it while
              `status` is `draft` or `active`. `public`: once `status` is `active`, listed for
              every organization via `GET /stt_integrations/discoverable` and usable by any
              organization, by the engine's `name`. A public engine that is not `active`
              (`draft`, `disabled` or `suspended`) is not usable by other organizations.

          websocket_url: Must be a `wss://` URL with a host on the public internet; the same rules as
              when registering.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._put(
            path_template("/stt_integrations/{id}", id=id),
            body=maybe_transform(
                {
                    "connect_timeout_ms": connect_timeout_ms,
                    "contact_email": contact_email,
                    "data_retention_policy_url": data_retention_policy_url,
                    "default_model": default_model,
                    "documentation_url": documentation_url,
                    "fallback_engine": fallback_engine,
                    "models": models,
                    "name": name,
                    "supported_encodings": supported_encodings,
                    "supported_sample_rates": supported_sample_rates,
                    "visibility": visibility,
                    "websocket_url": websocket_url,
                },
                stt_integration_replace_params.SttIntegrationReplaceParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    def retrieve_discoverable(
        self,
        *,
        page: stt_integration_retrieve_discoverable_params.Page | Omit = omit,
        status: CommunitySttEngineStatus | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SttIntegrationRetrieveDiscoverableResponse:
        """
        List every engine you own (any status or visibility), plus every other
        organization's engine that is `visibility: public` and `status: active`. Each
        entry is redacted to the fields needed to reference the engine — no owner
        identifiers, contact details or review-workflow detail, even for your own rows.
        A row with `status: active` can be used: set `transcription.model` to the row's
        `name`, or to `<name>/<model>` for one of its models, and
        `transcription.api_key_ref` to your own key for the engine (see its
        `documentation_url`). Your own `draft` engine can be tried by your organization
        only; your `disabled` and `suspended` engines are listed too, but cannot serve
        traffic. Using another organization's engine sends your callers' audio to the
        publisher's server, so check its `data_retention_policy_url` first. The
        publisher can withdraw a public engine at any time (by making it private,
        disabling or deleting it), after which calls that name it stop transcribing with
        it.

        Args:
          page: Consolidated page parameter (deepObject style). Originally: page[size],
              page[number]

          status: Filter by status.

          visibility: Filter by visibility.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/stt_integrations/discoverable",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "status": status,
                        "visibility": visibility,
                    },
                    stt_integration_retrieve_discoverable_params.SttIntegrationRetrieveDiscoverableParams,
                ),
            ),
            cast_to=SttIntegrationRetrieveDiscoverableResponse,
        )


class AsyncSttIntegrationsResource(AsyncAPIResource):
    """
    Register and manage speech-to-text (STT) engines you publish, and find the public engines other organizations published, so an AI Assistant, TeXML, Call Control or a WebSocket session can transcribe with one, using your own key for it, instead of a Telnyx-integrated vendor.
    """

    @cached_property
    def with_raw_response(self) -> AsyncSttIntegrationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSttIntegrationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSttIntegrationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncSttIntegrationsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        models: Iterable[CommunitySttEngineModelParam],
        name: str,
        websocket_url: str,
        connect_timeout_ms: int | Omit = omit,
        contact_email: str | Omit = omit,
        data_retention_policy_url: str | Omit = omit,
        default_model: Optional[str] | Omit = omit,
        documentation_url: str | Omit = omit,
        fallback_engine: str | Omit = omit,
        supported_encodings: List[Literal["linear16", "linear32", "mulaw", "alaw", "opus", "amr_nb", "speex"]]
        | Omit = omit,
        supported_sample_rates: Iterable[int] | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """Register a WebSocket speech-to-text engine.

        The engine starts at `status: draft`
        and cannot serve other organizations' traffic until an admin approves it (your
        own organization can try it with its own key meanwhile). It is
        `visibility: private` unless you set `public`: a private engine can be used only
        by your organization, a public one by any organization once it is `active`. See
        the [Community STT engines guide](/docs/voice/stt/community-engines) for the
        full review flow.

        `websocket_url` must be `wss://` with a real host; a plain `ws://` URL is
        rejected, and so is a credential embedded in it. Callers bring their own key for
        your engine: Telnyx stores none, so there is nothing to register here. The
        engine needs at least one `models` entry.

        Args:
          models: The models your engine offers, each with the languages it supports. A caller
              selects one by sending its `name` as `model` next to the engine's name; your
              engine receives it as the `model` connect parameter. At least one, up to 20;
              each `name` is 1-32 characters: lowercase letters, digits, hyphens, underscores
              and dots, starting with a letter or digit. A model's `supported_languages` is
              its own list: a model that lists none accepts any language. Models and their
              languages are reviewed with the engine: changing them requires re-approval.
              Sending `models` replaces the whole list.

          name: The engine's unique name, and how you select it: send it as the engine (the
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

          websocket_url: The engine's WebSocket endpoint. Must be a `wss://` URL with a host on the
              public internet: plaintext `ws://`, private, loopback, link-local, shared
              (carrier-grade NAT), benchmarking, documentation, multicast and reserved
              addresses, numeric spellings of an address other than the plain dotted form, and
              internal hostnames (single-label names and names ending in `.local`,
              `.internal`, `.consul`, `.svc` or `.telnyx.io`, for example) are rejected. Do
              not embed credentials in the URL: a query parameter whose name looks like a
              credential (it contains `token`, `key`, `secret`, `password`, `pwd`, `auth`,
              `credential` or `bearer`) is rejected, and callers send their own key.

          connect_timeout_ms: How long a caller waits for your engine's WebSocket handshake before giving up.

          contact_email: Not shown on `GET /stt_integrations/discoverable`; visible only on your own
              engine record.

          default_model: The model used when a call names none. Must be the `name` of one of `models`.
              Required when the engine has more than one model; with a single model it is that
              model and may be omitted.

          documentation_url: An `https://` page where callers learn how to get a key for your engine and how
              to use it, with a host and no credentials in it, at most 2048 characters. Shown
              in `GET /stt_integrations/discoverable`.

          fallback_engine: Stored for your own reference only — not currently read by any caller, so
              setting it has no effect on call behavior yet.

          supported_encodings: Audio formats your engine accepts: any of `linear16`, `linear32`, `mulaw`,
              `alaw`, `opus`, `amr_nb` and `speex`. It must include `linear32`, the format
              calls and AI Assistants send. Declaring none (or an empty list) means your
              engine receives `linear16`, `linear32`, `mulaw` or `alaw`; to receive `opus`,
              `amr_nb` or `speex`, list them.

          supported_sample_rates: Audio sample rates (Hz) your engine accepts, from 1 to 48000. It must include
              `16000`, the rate calls and AI Assistants send. Declaring none (or an empty
              list) means your engine receives 8000 or 16000 Hz audio; to receive any other
              rate, list it.

          visibility: `private`: listed only for the owning organization, and usable only by it while
              `status` is `draft` or `active`. `public`: once `status` is `active`, listed for
              every organization via `GET /stt_integrations/discoverable` and usable by any
              organization, by the engine's `name`. A public engine that is not `active`
              (`draft`, `disabled` or `suspended`) is not usable by other organizations.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/stt_integrations",
            body=await async_maybe_transform(
                {
                    "models": models,
                    "name": name,
                    "websocket_url": websocket_url,
                    "connect_timeout_ms": connect_timeout_ms,
                    "contact_email": contact_email,
                    "data_retention_policy_url": data_retention_policy_url,
                    "default_model": default_model,
                    "documentation_url": documentation_url,
                    "fallback_engine": fallback_engine,
                    "supported_encodings": supported_encodings,
                    "supported_sample_rates": supported_sample_rates,
                    "visibility": visibility,
                },
                stt_integration_create_params.SttIntegrationCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """
        Retrieve one of your own community STT engines by ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/stt_integrations/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    async def update(
        self,
        id: str,
        *,
        connect_timeout_ms: int | Omit = omit,
        contact_email: Optional[str] | Omit = omit,
        data_retention_policy_url: Optional[str] | Omit = omit,
        default_model: str | Omit = omit,
        documentation_url: Optional[str] | Omit = omit,
        fallback_engine: Optional[str] | Omit = omit,
        models: Iterable[CommunitySttEngineModelParam] | Omit = omit,
        name: str | Omit = omit,
        supported_encodings: List[Literal["linear16", "linear32", "mulaw", "alaw", "opus", "amr_nb", "speex"]]
        | Omit = omit,
        supported_sample_rates: Iterable[int] | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        websocket_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """Update one of your own community STT engines.

        `PATCH` behaves the same as `PUT`:
        only the fields you send are changed. `name` cannot be changed after creation:
        it may be sent only if it equals the engine's current name, otherwise the
        request is rejected with a `422`. Changing `websocket_url`, any `supported_*`
        field, `models` (including any model's `supported_languages`), `default_model`,
        or narrowing-to-public `visibility` invalidates an existing approval — the
        engine returns to `review_status: null` and must be re-reviewed, since what was
        approved is no longer what's being served.

        Args:
          contact_email: Send `null` to clear it; omit the field to leave it unchanged.

          data_retention_policy_url: Send `null` to clear it; omit the field to leave it unchanged.

          default_model: The model used when a call names none. Must be the `name` of one of `models`.
              Required when the engine has more than one model; with a single model it is that
              model and may be omitted.

          documentation_url: An `https://` page where callers learn how to get a key for your engine and how
              to use it, with a host and no credentials in it, at most 2048 characters. Send
              `null` to clear it; omit the field to leave it unchanged.

          fallback_engine: Send `null` to clear it; omit the field to leave it unchanged.

          models: The models your engine offers, each with the languages it supports. A caller
              selects one by sending its `name` as `model` next to the engine's name; your
              engine receives it as the `model` connect parameter. At least one, up to 20;
              each `name` is 1-32 characters: lowercase letters, digits, hyphens, underscores
              and dots, starting with a letter or digit. A model's `supported_languages` is
              its own list: a model that lists none accepts any language. Models and their
              languages are reviewed with the engine: changing them requires re-approval.
              Sending `models` replaces the whole list.

          name: The engine's unique name, and how you select it: send it as the engine (the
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

          supported_encodings: Audio formats your engine accepts: any of `linear16`, `linear32`, `mulaw`,
              `alaw`, `opus`, `amr_nb` and `speex`. It must include `linear32`, the format
              calls and AI Assistants send. Declaring none (or an empty list) means your
              engine receives `linear16`, `linear32`, `mulaw` or `alaw`; to receive `opus`,
              `amr_nb` or `speex`, list them.

          supported_sample_rates: Audio sample rates (Hz) your engine accepts, from 1 to 48000. It must include
              `16000`, the rate calls and AI Assistants send. Declaring none (or an empty
              list) means your engine receives 8000 or 16000 Hz audio; to receive any other
              rate, list it.

          visibility: `private`: listed only for the owning organization, and usable only by it while
              `status` is `draft` or `active`. `public`: once `status` is `active`, listed for
              every organization via `GET /stt_integrations/discoverable` and usable by any
              organization, by the engine's `name`. A public engine that is not `active`
              (`draft`, `disabled` or `suspended`) is not usable by other organizations.

          websocket_url: Must be a `wss://` URL with a host on the public internet; the same rules as
              when registering.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/stt_integrations/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "connect_timeout_ms": connect_timeout_ms,
                    "contact_email": contact_email,
                    "data_retention_policy_url": data_retention_policy_url,
                    "default_model": default_model,
                    "documentation_url": documentation_url,
                    "fallback_engine": fallback_engine,
                    "models": models,
                    "name": name,
                    "supported_encodings": supported_encodings,
                    "supported_sample_rates": supported_sample_rates,
                    "visibility": visibility,
                    "websocket_url": websocket_url,
                },
                stt_integration_update_params.SttIntegrationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    async def list(
        self,
        *,
        page: stt_integration_list_params.Page | Omit = omit,
        status: CommunitySttEngineStatus | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SttIntegrationListResponse:
        """
        List every community STT engine your organization has registered, at any status
        or visibility. Use `GET /stt_integrations/discoverable` instead to also see
        other organizations' public, active engines.

        Args:
          page: Consolidated page parameter (deepObject style). Originally: page[size],
              page[number]

          status: Filter by status.

          visibility: Filter by visibility.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/stt_integrations",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "page": page,
                        "status": status,
                        "visibility": visibility,
                    },
                    stt_integration_list_params.SttIntegrationListParams,
                ),
            ),
            cast_to=SttIntegrationListResponse,
        )

    async def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete one of your own community STT engines.

        The engine disappears from every
        listing and lookup and can no longer serve traffic, but its `name` stays
        reserved for your organization: no other organization can register it, and you
        can register it again later. An assistant or call still configured with that
        engine name cannot use it until an engine with that name exists again.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/stt_integrations/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def disable(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """
        Pause an `active` engine so it stops serving traffic, without deleting it.
        Owner-initiated and owner-reversible via `enable`. Only an `active` engine can
        be disabled. While an engine is disabled, no organization can use it, including
        other organizations if it is `public`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/stt_integrations/{id}/disable", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    async def enable(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """Resume a `disabled` engine.

        Only a `disabled` engine can be enabled — this
        cannot clear a Telnyx-initiated `suspended` status (an SLA or abuse action).
        Contact support if your engine is suspended.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/stt_integrations/{id}/enable", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    async def replace(
        self,
        id: str,
        *,
        connect_timeout_ms: int | Omit = omit,
        contact_email: Optional[str] | Omit = omit,
        data_retention_policy_url: Optional[str] | Omit = omit,
        default_model: str | Omit = omit,
        documentation_url: Optional[str] | Omit = omit,
        fallback_engine: Optional[str] | Omit = omit,
        models: Iterable[CommunitySttEngineModelParam] | Omit = omit,
        name: str | Omit = omit,
        supported_encodings: List[Literal["linear16", "linear32", "mulaw", "alaw", "opus", "amr_nb", "speex"]]
        | Omit = omit,
        supported_sample_rates: Iterable[int] | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        websocket_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommunitySttEngine:
        """Update one of your own community STT engines.

        Only the fields you send are
        changed. `name` cannot be changed after creation: it may be sent only if it
        equals the engine's current name, otherwise the request is rejected with a
        `422`. Changing `websocket_url`, any `supported_*` field, `models` (including
        any model's `supported_languages`), `default_model`, or narrowing-to-public
        `visibility` invalidates an existing approval — the engine returns to
        `review_status: null` and must be re-reviewed, since what was approved is no
        longer what's being served.

        Args:
          contact_email: Send `null` to clear it; omit the field to leave it unchanged.

          data_retention_policy_url: Send `null` to clear it; omit the field to leave it unchanged.

          default_model: The model used when a call names none. Must be the `name` of one of `models`.
              Required when the engine has more than one model; with a single model it is that
              model and may be omitted.

          documentation_url: An `https://` page where callers learn how to get a key for your engine and how
              to use it, with a host and no credentials in it, at most 2048 characters. Send
              `null` to clear it; omit the field to leave it unchanged.

          fallback_engine: Send `null` to clear it; omit the field to leave it unchanged.

          models: The models your engine offers, each with the languages it supports. A caller
              selects one by sending its `name` as `model` next to the engine's name; your
              engine receives it as the `model` connect parameter. At least one, up to 20;
              each `name` is 1-32 characters: lowercase letters, digits, hyphens, underscores
              and dots, starting with a letter or digit. A model's `supported_languages` is
              its own list: a model that lists none accepts any language. Models and their
              languages are reviewed with the engine: changing them requires re-approval.
              Sending `models` replaces the whole list.

          name: The engine's unique name, and how you select it: send it as the engine (the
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

          supported_encodings: Audio formats your engine accepts: any of `linear16`, `linear32`, `mulaw`,
              `alaw`, `opus`, `amr_nb` and `speex`. It must include `linear32`, the format
              calls and AI Assistants send. Declaring none (or an empty list) means your
              engine receives `linear16`, `linear32`, `mulaw` or `alaw`; to receive `opus`,
              `amr_nb` or `speex`, list them.

          supported_sample_rates: Audio sample rates (Hz) your engine accepts, from 1 to 48000. It must include
              `16000`, the rate calls and AI Assistants send. Declaring none (or an empty
              list) means your engine receives 8000 or 16000 Hz audio; to receive any other
              rate, list it.

          visibility: `private`: listed only for the owning organization, and usable only by it while
              `status` is `draft` or `active`. `public`: once `status` is `active`, listed for
              every organization via `GET /stt_integrations/discoverable` and usable by any
              organization, by the engine's `name`. A public engine that is not `active`
              (`draft`, `disabled` or `suspended`) is not usable by other organizations.

          websocket_url: Must be a `wss://` URL with a host on the public internet; the same rules as
              when registering.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._put(
            path_template("/stt_integrations/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "connect_timeout_ms": connect_timeout_ms,
                    "contact_email": contact_email,
                    "data_retention_policy_url": data_retention_policy_url,
                    "default_model": default_model,
                    "documentation_url": documentation_url,
                    "fallback_engine": fallback_engine,
                    "models": models,
                    "name": name,
                    "supported_encodings": supported_encodings,
                    "supported_sample_rates": supported_sample_rates,
                    "visibility": visibility,
                    "websocket_url": websocket_url,
                },
                stt_integration_replace_params.SttIntegrationReplaceParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommunitySttEngine,
        )

    async def retrieve_discoverable(
        self,
        *,
        page: stt_integration_retrieve_discoverable_params.Page | Omit = omit,
        status: CommunitySttEngineStatus | Omit = omit,
        visibility: CommunitySttEngineVisibility | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SttIntegrationRetrieveDiscoverableResponse:
        """
        List every engine you own (any status or visibility), plus every other
        organization's engine that is `visibility: public` and `status: active`. Each
        entry is redacted to the fields needed to reference the engine — no owner
        identifiers, contact details or review-workflow detail, even for your own rows.
        A row with `status: active` can be used: set `transcription.model` to the row's
        `name`, or to `<name>/<model>` for one of its models, and
        `transcription.api_key_ref` to your own key for the engine (see its
        `documentation_url`). Your own `draft` engine can be tried by your organization
        only; your `disabled` and `suspended` engines are listed too, but cannot serve
        traffic. Using another organization's engine sends your callers' audio to the
        publisher's server, so check its `data_retention_policy_url` first. The
        publisher can withdraw a public engine at any time (by making it private,
        disabling or deleting it), after which calls that name it stop transcribing with
        it.

        Args:
          page: Consolidated page parameter (deepObject style). Originally: page[size],
              page[number]

          status: Filter by status.

          visibility: Filter by visibility.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/stt_integrations/discoverable",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "page": page,
                        "status": status,
                        "visibility": visibility,
                    },
                    stt_integration_retrieve_discoverable_params.SttIntegrationRetrieveDiscoverableParams,
                ),
            ),
            cast_to=SttIntegrationRetrieveDiscoverableResponse,
        )


class SttIntegrationsResourceWithRawResponse:
    def __init__(self, stt_integrations: SttIntegrationsResource) -> None:
        self._stt_integrations = stt_integrations

        self.create = to_raw_response_wrapper(
            stt_integrations.create,
        )
        self.retrieve = to_raw_response_wrapper(
            stt_integrations.retrieve,
        )
        self.update = to_raw_response_wrapper(
            stt_integrations.update,
        )
        self.list = to_raw_response_wrapper(
            stt_integrations.list,
        )
        self.delete = to_raw_response_wrapper(
            stt_integrations.delete,
        )
        self.disable = to_raw_response_wrapper(
            stt_integrations.disable,
        )
        self.enable = to_raw_response_wrapper(
            stt_integrations.enable,
        )
        self.replace = to_raw_response_wrapper(
            stt_integrations.replace,
        )
        self.retrieve_discoverable = to_raw_response_wrapper(
            stt_integrations.retrieve_discoverable,
        )


class AsyncSttIntegrationsResourceWithRawResponse:
    def __init__(self, stt_integrations: AsyncSttIntegrationsResource) -> None:
        self._stt_integrations = stt_integrations

        self.create = async_to_raw_response_wrapper(
            stt_integrations.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            stt_integrations.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            stt_integrations.update,
        )
        self.list = async_to_raw_response_wrapper(
            stt_integrations.list,
        )
        self.delete = async_to_raw_response_wrapper(
            stt_integrations.delete,
        )
        self.disable = async_to_raw_response_wrapper(
            stt_integrations.disable,
        )
        self.enable = async_to_raw_response_wrapper(
            stt_integrations.enable,
        )
        self.replace = async_to_raw_response_wrapper(
            stt_integrations.replace,
        )
        self.retrieve_discoverable = async_to_raw_response_wrapper(
            stt_integrations.retrieve_discoverable,
        )


class SttIntegrationsResourceWithStreamingResponse:
    def __init__(self, stt_integrations: SttIntegrationsResource) -> None:
        self._stt_integrations = stt_integrations

        self.create = to_streamed_response_wrapper(
            stt_integrations.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            stt_integrations.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            stt_integrations.update,
        )
        self.list = to_streamed_response_wrapper(
            stt_integrations.list,
        )
        self.delete = to_streamed_response_wrapper(
            stt_integrations.delete,
        )
        self.disable = to_streamed_response_wrapper(
            stt_integrations.disable,
        )
        self.enable = to_streamed_response_wrapper(
            stt_integrations.enable,
        )
        self.replace = to_streamed_response_wrapper(
            stt_integrations.replace,
        )
        self.retrieve_discoverable = to_streamed_response_wrapper(
            stt_integrations.retrieve_discoverable,
        )


class AsyncSttIntegrationsResourceWithStreamingResponse:
    def __init__(self, stt_integrations: AsyncSttIntegrationsResource) -> None:
        self._stt_integrations = stt_integrations

        self.create = async_to_streamed_response_wrapper(
            stt_integrations.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            stt_integrations.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            stt_integrations.update,
        )
        self.list = async_to_streamed_response_wrapper(
            stt_integrations.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            stt_integrations.delete,
        )
        self.disable = async_to_streamed_response_wrapper(
            stt_integrations.disable,
        )
        self.enable = async_to_streamed_response_wrapper(
            stt_integrations.enable,
        )
        self.replace = async_to_streamed_response_wrapper(
            stt_integrations.replace,
        )
        self.retrieve_discoverable = async_to_streamed_response_wrapper(
            stt_integrations.retrieve_discoverable,
        )
