# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types import AudioWatermarkDetectionCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAudioWatermarkDetections:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        audio_watermark_detection = client.audio_watermark_detections.create(
            file=b"Example data",
        )
        assert_matches_type(AudioWatermarkDetectionCreateResponse, audio_watermark_detection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.audio_watermark_detections.with_raw_response.create(
            file=b"Example data",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        audio_watermark_detection = response.parse()
        assert_matches_type(AudioWatermarkDetectionCreateResponse, audio_watermark_detection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.audio_watermark_detections.with_streaming_response.create(
            file=b"Example data",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            audio_watermark_detection = response.parse()
            assert_matches_type(AudioWatermarkDetectionCreateResponse, audio_watermark_detection, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncAudioWatermarkDetections:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        audio_watermark_detection = await async_client.audio_watermark_detections.create(
            file=b"Example data",
        )
        assert_matches_type(AudioWatermarkDetectionCreateResponse, audio_watermark_detection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.audio_watermark_detections.with_raw_response.create(
            file=b"Example data",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        audio_watermark_detection = await response.parse()
        assert_matches_type(AudioWatermarkDetectionCreateResponse, audio_watermark_detection, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.audio_watermark_detections.with_streaming_response.create(
            file=b"Example data",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            audio_watermark_detection = await response.parse()
            assert_matches_type(AudioWatermarkDetectionCreateResponse, audio_watermark_detection, path=["response"])

        assert cast(Any, response.is_closed) is True
