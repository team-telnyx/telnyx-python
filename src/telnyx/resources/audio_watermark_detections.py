# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Mapping, cast

import httpx

from ..types import audio_watermark_detection_create_params
from .._files import deepcopy_with_paths
from .._types import Body, Query, Headers, NotGiven, FileTypes, not_given
from .._utils import extract_files, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.audio_watermark_detection_create_response import AudioWatermarkDetectionCreateResponse

__all__ = ["AudioWatermarkDetectionsResource", "AsyncAudioWatermarkDetectionsResource"]


class AudioWatermarkDetectionsResource(SyncAPIResource):
    """Detect the Telnyx text-to-speech watermark in audio."""

    @cached_property
    def with_raw_response(self) -> AudioWatermarkDetectionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AudioWatermarkDetectionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AudioWatermarkDetectionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AudioWatermarkDetectionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        file: FileTypes,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AudioWatermarkDetectionCreateResponse:
        """
        Upload an audio file and check whether it contains the watermark that Telnyx
        text-to-speech embeds in synthesized speech. The request is synchronous: the
        response carries the result. Every channel is read on its own, so in a call
        recorded with one channel per leg, the result shows which leg carries Telnyx TTS
        audio.

        Supported formats: WAV (PCM, µ-law, A-law, float), MP3, FLAC, OGG (Vorbis or
        Opus) and AIFF, with up to 8 channels. Audio from 8 kHz to 48 kHz is read at its
        own rate; other rates are resampled to 24 kHz first. The file can be up to 100
        MB and 60 minutes per channel. AAC/M4A and video containers are not supported;
        convert them first.

        The audio is held in memory for the read only and is not stored. The response
        never contains the watermark payload or the organization the audio was
        synthesized for.

        For audio that is still coming in, use the WebSocket endpoint
        `wss://api.telnyx.com/v2/audio_watermark_detections/stream`.

        Args:
          file: The audio file: WAV (PCM, µ-law, A-law, float), MP3, FLAC, OGG (Vorbis or Opus)
              or AIFF, up to 8 channels, 100 MB and 60 minutes per channel. Send each call leg
              on its own channel when you have them: a mono mix of both parties reads less
              reliably.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths({"file": file}, [["file"]])
        files = extract_files(cast(Mapping[str, object], body), paths=[["file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return self._post(
            "/audio_watermark_detections",
            body=maybe_transform(body, audio_watermark_detection_create_params.AudioWatermarkDetectionCreateParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AudioWatermarkDetectionCreateResponse,
        )


class AsyncAudioWatermarkDetectionsResource(AsyncAPIResource):
    """Detect the Telnyx text-to-speech watermark in audio."""

    @cached_property
    def with_raw_response(self) -> AsyncAudioWatermarkDetectionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAudioWatermarkDetectionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAudioWatermarkDetectionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncAudioWatermarkDetectionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        file: FileTypes,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AudioWatermarkDetectionCreateResponse:
        """
        Upload an audio file and check whether it contains the watermark that Telnyx
        text-to-speech embeds in synthesized speech. The request is synchronous: the
        response carries the result. Every channel is read on its own, so in a call
        recorded with one channel per leg, the result shows which leg carries Telnyx TTS
        audio.

        Supported formats: WAV (PCM, µ-law, A-law, float), MP3, FLAC, OGG (Vorbis or
        Opus) and AIFF, with up to 8 channels. Audio from 8 kHz to 48 kHz is read at its
        own rate; other rates are resampled to 24 kHz first. The file can be up to 100
        MB and 60 minutes per channel. AAC/M4A and video containers are not supported;
        convert them first.

        The audio is held in memory for the read only and is not stored. The response
        never contains the watermark payload or the organization the audio was
        synthesized for.

        For audio that is still coming in, use the WebSocket endpoint
        `wss://api.telnyx.com/v2/audio_watermark_detections/stream`.

        Args:
          file: The audio file: WAV (PCM, µ-law, A-law, float), MP3, FLAC, OGG (Vorbis or Opus)
              or AIFF, up to 8 channels, 100 MB and 60 minutes per channel. Send each call leg
              on its own channel when you have them: a mono mix of both parties reads less
              reliably.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths({"file": file}, [["file"]])
        files = extract_files(cast(Mapping[str, object], body), paths=[["file"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return await self._post(
            "/audio_watermark_detections",
            body=await async_maybe_transform(
                body, audio_watermark_detection_create_params.AudioWatermarkDetectionCreateParams
            ),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AudioWatermarkDetectionCreateResponse,
        )


class AudioWatermarkDetectionsResourceWithRawResponse:
    def __init__(self, audio_watermark_detections: AudioWatermarkDetectionsResource) -> None:
        self._audio_watermark_detections = audio_watermark_detections

        self.create = to_raw_response_wrapper(
            audio_watermark_detections.create,
        )


class AsyncAudioWatermarkDetectionsResourceWithRawResponse:
    def __init__(self, audio_watermark_detections: AsyncAudioWatermarkDetectionsResource) -> None:
        self._audio_watermark_detections = audio_watermark_detections

        self.create = async_to_raw_response_wrapper(
            audio_watermark_detections.create,
        )


class AudioWatermarkDetectionsResourceWithStreamingResponse:
    def __init__(self, audio_watermark_detections: AudioWatermarkDetectionsResource) -> None:
        self._audio_watermark_detections = audio_watermark_detections

        self.create = to_streamed_response_wrapper(
            audio_watermark_detections.create,
        )


class AsyncAudioWatermarkDetectionsResourceWithStreamingResponse:
    def __init__(self, audio_watermark_detections: AsyncAudioWatermarkDetectionsResource) -> None:
        self._audio_watermark_detections = audio_watermark_detections

        self.create = async_to_streamed_response_wrapper(
            audio_watermark_detections.create,
        )
