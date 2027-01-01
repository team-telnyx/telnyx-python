# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Mapping, cast
from typing_extensions import Literal

import httpx

from ..types import (
    voice_sample_list_params,
    voice_sample_create_params,
    voice_sample_from_clone_params,
    voice_sample_retrieve_audio_params,
    voice_sample_retrieve_reference_params,
)
from .._files import deepcopy_with_paths
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, FileTypes, omit, not_given
from .._utils import extract_files, path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    to_custom_raw_response_wrapper,
    async_to_streamed_response_wrapper,
    to_custom_streamed_response_wrapper,
    async_to_custom_raw_response_wrapper,
    async_to_custom_streamed_response_wrapper,
)
from ..pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from .._base_client import AsyncPaginator, make_request_options
from ..types.voice_sample_data import VoiceSampleData
from ..types.voice_sample_response import VoiceSampleResponse
from ..types.voice_sample_retrieve_reference_response import VoiceSampleRetrieveReferenceResponse

__all__ = ["VoiceSamplesResource", "AsyncVoiceSamplesResource"]


class VoiceSamplesResource(SyncAPIResource):
    """
    Store reusable reference recordings and clone them with any voice clone provider and model.
    """

    @cached_property
    def with_raw_response(self) -> VoiceSamplesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return VoiceSamplesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VoiceSamplesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return VoiceSamplesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        audio_file: FileTypes,
        language: str,
        name: str,
        ref_text: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceSampleResponse:
        """
        Stores a reference recording that can seed voice clones for any provider and
        model. Supported formats: WAV, MP3, FLAC, OGG, M4A. Maximum file size: 20MB. The
        audio is converted to 24 kHz mono WAV and trimmed to 60 seconds; each clone
        derives its own cut from it.

        Args:
          audio_file:
              Reference audio file. Supported formats: WAV, MP3, FLAC, OGG, M4A. Maximum size:
              20MB. Trimmed to 60 seconds.

          language: ISO 639-1 language spoken in the sample (for example `en` or `ar`). Must be
              supported by at least one voice clone model. A regional code such as `en-US` is
              stored as its base code (`en`); each voice clone maps it to its model's form.

          name: Name of the voice sample. Must not be blank and must be unique per organization.

          ref_text: Optional exact transcript of the uploaded audio.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths(
            {
                "audio_file": audio_file,
                "language": language,
                "name": name,
                "ref_text": ref_text,
            },
            [["audio_file"]],
        )
        files = extract_files(cast(Mapping[str, object], body), paths=[["audio_file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return self._post(
            "/voice_samples",
            body=maybe_transform(body, voice_sample_create_params.VoiceSampleCreateParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceSampleResponse,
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
    ) -> VoiceSampleResponse:
        """
        Returns a single voice sample by ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/voice_samples/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceSampleResponse,
        )

    def list(
        self,
        *,
        filter_name: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        sort: Literal["name", "-name", "created_at", "-created_at"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[VoiceSampleData]:
        """
        Returns a paginated list of voice samples for the authenticated organization.

        Args:
          filter_name: Case-insensitive substring filter on the name field.

          page_number: Page number for pagination (1-based).

          page_size: Number of results per page.

          sort: Sort order. Prefix with `-` for descending. Defaults to `-created_at`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/voice_samples",
            page=SyncDefaultFlatPagination[VoiceSampleData],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_name": filter_name,
                        "page_number": page_number,
                        "page_size": page_size,
                        "sort": sort,
                    },
                    voice_sample_list_params.VoiceSampleListParams,
                ),
            ),
            model=VoiceSampleData,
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
        """Deletes the voice sample and its stored audio.

        Voice clones created from it keep
        working; their `voice_sample_id` becomes `null`. If the audio cannot be deleted,
        nothing is deleted and the request can be retried.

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
            path_template("/voice_samples/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def from_clone(
        self,
        *,
        voice_clone_id: str,
        language: str | Omit = omit,
        name: str | Omit = omit,
        ref_text: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceSampleResponse:
        """
        Turns an existing uploaded voice clone's stored audio into a reusable voice
        sample and links the clone to it. The audio is the clone's processed copy (often
        10 seconds), so the sample has `source: clone`.

        Args:
          voice_clone_id: UUID of an uploaded voice clone of this organization.

          language: ISO 639-1 language of the audio. Defaults to the clone's language; required when
              the clone's language is `auto` or unset.

          name: Name of the voice sample. Must be unique per organization. Defaults to the
              clone's name.

          ref_text: Optional exact transcript of the clone's stored audio.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/voice_samples/from_clone",
            body=maybe_transform(
                {
                    "voice_clone_id": voice_clone_id,
                    "language": language,
                    "name": name,
                    "ref_text": ref_text,
                },
                voice_sample_from_clone_params.VoiceSampleFromCloneParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceSampleResponse,
        )

    def retrieve_audio(
        self,
        id: str,
        *,
        language: str | Omit = omit,
        model_id: Literal["Qwen3TTS", "Ultra", "Bayan", "speech-2.8-turbo", "Pro", "Turbo", "Urdu"] | Omit = omit,
        provider: Literal["telnyx", "minimax", "resemble"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        Downloads the stored master recording (24 kHz mono WAV, at most 60 seconds).
        With `model_id`, returns the exact cut a voice clone with that model would use
        instead.

        Args:
          language: Clone language to check against the target model, as on
              `POST /voice_clones/from_sample`. Defaults to the voice sample's language,
              mapped to the model's language code. A language the model doesn't support
              returns `422` with `source.pointer` `/language`. On `/audio`, ignored without
              `model_id`.

          model_id: Target voice clone model. Must match `provider`: `telnyx` with `Qwen3TTS`,
              `Ultra`, or `Bayan`; `minimax` with `speech-2.8-turbo`; `resemble` with `Pro`,
              `Turbo`, or `Urdu`. Any other pair returns `422`. On `/reference`, defaults to
              `Qwen3TTS` for `telnyx` or `speech-2.8-turbo` for `minimax`. On `/audio`, omit
              it to download the full stored recording.

          provider: Provider of the target model. Defaults to `telnyx`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "audio/wav", **(extra_headers or {})}
        return self._get(
            path_template("/voice_samples/{id}/audio", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "language": language,
                        "model_id": model_id,
                        "provider": provider,
                    },
                    voice_sample_retrieve_audio_params.VoiceSampleRetrieveAudioParams,
                ),
            ),
            cast_to=BinaryAPIResponse,
        )

    def retrieve_reference(
        self,
        id: str,
        *,
        language: str | Omit = omit,
        model_id: Literal["Qwen3TTS", "Ultra", "Bayan", "speech-2.8-turbo", "Pro", "Turbo", "Urdu"] | Omit = omit,
        provider: Literal["telnyx", "minimax", "resemble"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceSampleRetrieveReferenceResponse:
        """
        Returns the cut a voice clone with this model would use (listen to it with
        `GET /voice_samples/{id}/audio`, passing the `provider` and `model_id` returned
        here and the same `language`; without `model_id`, `/audio` returns the full
        recording instead) and, for models that use a transcript (Qwen3TTS, Bayan), the
        transcript of that cut. Listen, fix the text if needed, and pass it as
        `ref_text` to `POST /voice_clones/from_sample`.

        Args:
          language: Clone language to check against the target model, as on
              `POST /voice_clones/from_sample`. Defaults to the voice sample's language,
              mapped to the model's language code. A language the model doesn't support
              returns `422` with `source.pointer` `/language`. On `/audio`, ignored without
              `model_id`.

          model_id: Target voice clone model. Must match `provider`: `telnyx` with `Qwen3TTS`,
              `Ultra`, or `Bayan`; `minimax` with `speech-2.8-turbo`; `resemble` with `Pro`,
              `Turbo`, or `Urdu`. Any other pair returns `422`. On `/reference`, defaults to
              `Qwen3TTS` for `telnyx` or `speech-2.8-turbo` for `minimax`. On `/audio`, omit
              it to download the full stored recording.

          provider: Provider of the target model. Defaults to `telnyx`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/voice_samples/{id}/reference", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "language": language,
                        "model_id": model_id,
                        "provider": provider,
                    },
                    voice_sample_retrieve_reference_params.VoiceSampleRetrieveReferenceParams,
                ),
            ),
            cast_to=VoiceSampleRetrieveReferenceResponse,
        )


class AsyncVoiceSamplesResource(AsyncAPIResource):
    """
    Store reusable reference recordings and clone them with any voice clone provider and model.
    """

    @cached_property
    def with_raw_response(self) -> AsyncVoiceSamplesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncVoiceSamplesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVoiceSamplesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncVoiceSamplesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        audio_file: FileTypes,
        language: str,
        name: str,
        ref_text: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceSampleResponse:
        """
        Stores a reference recording that can seed voice clones for any provider and
        model. Supported formats: WAV, MP3, FLAC, OGG, M4A. Maximum file size: 20MB. The
        audio is converted to 24 kHz mono WAV and trimmed to 60 seconds; each clone
        derives its own cut from it.

        Args:
          audio_file:
              Reference audio file. Supported formats: WAV, MP3, FLAC, OGG, M4A. Maximum size:
              20MB. Trimmed to 60 seconds.

          language: ISO 639-1 language spoken in the sample (for example `en` or `ar`). Must be
              supported by at least one voice clone model. A regional code such as `en-US` is
              stored as its base code (`en`); each voice clone maps it to its model's form.

          name: Name of the voice sample. Must not be blank and must be unique per organization.

          ref_text: Optional exact transcript of the uploaded audio.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths(
            {
                "audio_file": audio_file,
                "language": language,
                "name": name,
                "ref_text": ref_text,
            },
            [["audio_file"]],
        )
        files = extract_files(cast(Mapping[str, object], body), paths=[["audio_file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return await self._post(
            "/voice_samples",
            body=await async_maybe_transform(body, voice_sample_create_params.VoiceSampleCreateParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceSampleResponse,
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
    ) -> VoiceSampleResponse:
        """
        Returns a single voice sample by ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/voice_samples/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceSampleResponse,
        )

    def list(
        self,
        *,
        filter_name: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        sort: Literal["name", "-name", "created_at", "-created_at"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[VoiceSampleData, AsyncDefaultFlatPagination[VoiceSampleData]]:
        """
        Returns a paginated list of voice samples for the authenticated organization.

        Args:
          filter_name: Case-insensitive substring filter on the name field.

          page_number: Page number for pagination (1-based).

          page_size: Number of results per page.

          sort: Sort order. Prefix with `-` for descending. Defaults to `-created_at`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/voice_samples",
            page=AsyncDefaultFlatPagination[VoiceSampleData],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_name": filter_name,
                        "page_number": page_number,
                        "page_size": page_size,
                        "sort": sort,
                    },
                    voice_sample_list_params.VoiceSampleListParams,
                ),
            ),
            model=VoiceSampleData,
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
        """Deletes the voice sample and its stored audio.

        Voice clones created from it keep
        working; their `voice_sample_id` becomes `null`. If the audio cannot be deleted,
        nothing is deleted and the request can be retried.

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
            path_template("/voice_samples/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def from_clone(
        self,
        *,
        voice_clone_id: str,
        language: str | Omit = omit,
        name: str | Omit = omit,
        ref_text: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceSampleResponse:
        """
        Turns an existing uploaded voice clone's stored audio into a reusable voice
        sample and links the clone to it. The audio is the clone's processed copy (often
        10 seconds), so the sample has `source: clone`.

        Args:
          voice_clone_id: UUID of an uploaded voice clone of this organization.

          language: ISO 639-1 language of the audio. Defaults to the clone's language; required when
              the clone's language is `auto` or unset.

          name: Name of the voice sample. Must be unique per organization. Defaults to the
              clone's name.

          ref_text: Optional exact transcript of the clone's stored audio.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/voice_samples/from_clone",
            body=await async_maybe_transform(
                {
                    "voice_clone_id": voice_clone_id,
                    "language": language,
                    "name": name,
                    "ref_text": ref_text,
                },
                voice_sample_from_clone_params.VoiceSampleFromCloneParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VoiceSampleResponse,
        )

    async def retrieve_audio(
        self,
        id: str,
        *,
        language: str | Omit = omit,
        model_id: Literal["Qwen3TTS", "Ultra", "Bayan", "speech-2.8-turbo", "Pro", "Turbo", "Urdu"] | Omit = omit,
        provider: Literal["telnyx", "minimax", "resemble"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        Downloads the stored master recording (24 kHz mono WAV, at most 60 seconds).
        With `model_id`, returns the exact cut a voice clone with that model would use
        instead.

        Args:
          language: Clone language to check against the target model, as on
              `POST /voice_clones/from_sample`. Defaults to the voice sample's language,
              mapped to the model's language code. A language the model doesn't support
              returns `422` with `source.pointer` `/language`. On `/audio`, ignored without
              `model_id`.

          model_id: Target voice clone model. Must match `provider`: `telnyx` with `Qwen3TTS`,
              `Ultra`, or `Bayan`; `minimax` with `speech-2.8-turbo`; `resemble` with `Pro`,
              `Turbo`, or `Urdu`. Any other pair returns `422`. On `/reference`, defaults to
              `Qwen3TTS` for `telnyx` or `speech-2.8-turbo` for `minimax`. On `/audio`, omit
              it to download the full stored recording.

          provider: Provider of the target model. Defaults to `telnyx`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "audio/wav", **(extra_headers or {})}
        return await self._get(
            path_template("/voice_samples/{id}/audio", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "language": language,
                        "model_id": model_id,
                        "provider": provider,
                    },
                    voice_sample_retrieve_audio_params.VoiceSampleRetrieveAudioParams,
                ),
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def retrieve_reference(
        self,
        id: str,
        *,
        language: str | Omit = omit,
        model_id: Literal["Qwen3TTS", "Ultra", "Bayan", "speech-2.8-turbo", "Pro", "Turbo", "Urdu"] | Omit = omit,
        provider: Literal["telnyx", "minimax", "resemble"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VoiceSampleRetrieveReferenceResponse:
        """
        Returns the cut a voice clone with this model would use (listen to it with
        `GET /voice_samples/{id}/audio`, passing the `provider` and `model_id` returned
        here and the same `language`; without `model_id`, `/audio` returns the full
        recording instead) and, for models that use a transcript (Qwen3TTS, Bayan), the
        transcript of that cut. Listen, fix the text if needed, and pass it as
        `ref_text` to `POST /voice_clones/from_sample`.

        Args:
          language: Clone language to check against the target model, as on
              `POST /voice_clones/from_sample`. Defaults to the voice sample's language,
              mapped to the model's language code. A language the model doesn't support
              returns `422` with `source.pointer` `/language`. On `/audio`, ignored without
              `model_id`.

          model_id: Target voice clone model. Must match `provider`: `telnyx` with `Qwen3TTS`,
              `Ultra`, or `Bayan`; `minimax` with `speech-2.8-turbo`; `resemble` with `Pro`,
              `Turbo`, or `Urdu`. Any other pair returns `422`. On `/reference`, defaults to
              `Qwen3TTS` for `telnyx` or `speech-2.8-turbo` for `minimax`. On `/audio`, omit
              it to download the full stored recording.

          provider: Provider of the target model. Defaults to `telnyx`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/voice_samples/{id}/reference", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "language": language,
                        "model_id": model_id,
                        "provider": provider,
                    },
                    voice_sample_retrieve_reference_params.VoiceSampleRetrieveReferenceParams,
                ),
            ),
            cast_to=VoiceSampleRetrieveReferenceResponse,
        )


class VoiceSamplesResourceWithRawResponse:
    def __init__(self, voice_samples: VoiceSamplesResource) -> None:
        self._voice_samples = voice_samples

        self.create = to_raw_response_wrapper(
            voice_samples.create,
        )
        self.retrieve = to_raw_response_wrapper(
            voice_samples.retrieve,
        )
        self.list = to_raw_response_wrapper(
            voice_samples.list,
        )
        self.delete = to_raw_response_wrapper(
            voice_samples.delete,
        )
        self.from_clone = to_raw_response_wrapper(
            voice_samples.from_clone,
        )
        self.retrieve_audio = to_custom_raw_response_wrapper(
            voice_samples.retrieve_audio,
            BinaryAPIResponse,
        )
        self.retrieve_reference = to_raw_response_wrapper(
            voice_samples.retrieve_reference,
        )


class AsyncVoiceSamplesResourceWithRawResponse:
    def __init__(self, voice_samples: AsyncVoiceSamplesResource) -> None:
        self._voice_samples = voice_samples

        self.create = async_to_raw_response_wrapper(
            voice_samples.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            voice_samples.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            voice_samples.list,
        )
        self.delete = async_to_raw_response_wrapper(
            voice_samples.delete,
        )
        self.from_clone = async_to_raw_response_wrapper(
            voice_samples.from_clone,
        )
        self.retrieve_audio = async_to_custom_raw_response_wrapper(
            voice_samples.retrieve_audio,
            AsyncBinaryAPIResponse,
        )
        self.retrieve_reference = async_to_raw_response_wrapper(
            voice_samples.retrieve_reference,
        )


class VoiceSamplesResourceWithStreamingResponse:
    def __init__(self, voice_samples: VoiceSamplesResource) -> None:
        self._voice_samples = voice_samples

        self.create = to_streamed_response_wrapper(
            voice_samples.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            voice_samples.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            voice_samples.list,
        )
        self.delete = to_streamed_response_wrapper(
            voice_samples.delete,
        )
        self.from_clone = to_streamed_response_wrapper(
            voice_samples.from_clone,
        )
        self.retrieve_audio = to_custom_streamed_response_wrapper(
            voice_samples.retrieve_audio,
            StreamedBinaryAPIResponse,
        )
        self.retrieve_reference = to_streamed_response_wrapper(
            voice_samples.retrieve_reference,
        )


class AsyncVoiceSamplesResourceWithStreamingResponse:
    def __init__(self, voice_samples: AsyncVoiceSamplesResource) -> None:
        self._voice_samples = voice_samples

        self.create = async_to_streamed_response_wrapper(
            voice_samples.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            voice_samples.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            voice_samples.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            voice_samples.delete,
        )
        self.from_clone = async_to_streamed_response_wrapper(
            voice_samples.from_clone,
        )
        self.retrieve_audio = async_to_custom_streamed_response_wrapper(
            voice_samples.retrieve_audio,
            AsyncStreamedBinaryAPIResponse,
        )
        self.retrieve_reference = async_to_streamed_response_wrapper(
            voice_samples.retrieve_reference,
        )
