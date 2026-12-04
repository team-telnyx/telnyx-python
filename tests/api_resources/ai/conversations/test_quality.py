# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx._utils import parse_datetime
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from telnyx.types.ai.conversations import QualityGetResponse, ConversationQuality

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestQuality:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        quality = client.ai.conversations.quality.list()
        assert_matches_type(SyncDefaultFlatPagination[ConversationQuality], quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        quality = client.ai.conversations.quality.list(
            assistant_id="assistant_id",
            assistant_version_id="assistant_version_id",
            ended_at_gte=parse_datetime("2019-12-27T18:11:19.117Z"),
            ended_at_lte=parse_datetime("2019-12-27T18:11:19.117Z"),
            page_number=1,
            page_size=1,
        )
        assert_matches_type(SyncDefaultFlatPagination[ConversationQuality], quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.ai.conversations.quality.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        quality = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[ConversationQuality], quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.ai.conversations.quality.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            quality = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[ConversationQuality], quality, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get(self, client: Telnyx) -> None:
        quality = client.ai.conversations.quality.get(
            "1d3c7b9a-5e2f-4a61-8b0d-7c9e2f4a6b13",
        )
        assert_matches_type(QualityGetResponse, quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get(self, client: Telnyx) -> None:
        response = client.ai.conversations.quality.with_raw_response.get(
            "1d3c7b9a-5e2f-4a61-8b0d-7c9e2f4a6b13",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        quality = response.parse()
        assert_matches_type(QualityGetResponse, quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get(self, client: Telnyx) -> None:
        with client.ai.conversations.quality.with_streaming_response.get(
            "1d3c7b9a-5e2f-4a61-8b0d-7c9e2f4a6b13",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            quality = response.parse()
            assert_matches_type(QualityGetResponse, quality, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `conversation_id` but received ''"):
            client.ai.conversations.quality.with_raw_response.get(
                "",
            )


class TestAsyncQuality:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        quality = await async_client.ai.conversations.quality.list()
        assert_matches_type(AsyncDefaultFlatPagination[ConversationQuality], quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        quality = await async_client.ai.conversations.quality.list(
            assistant_id="assistant_id",
            assistant_version_id="assistant_version_id",
            ended_at_gte=parse_datetime("2019-12-27T18:11:19.117Z"),
            ended_at_lte=parse_datetime("2019-12-27T18:11:19.117Z"),
            page_number=1,
            page_size=1,
        )
        assert_matches_type(AsyncDefaultFlatPagination[ConversationQuality], quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.conversations.quality.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        quality = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[ConversationQuality], quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.conversations.quality.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            quality = await response.parse()
            assert_matches_type(AsyncDefaultFlatPagination[ConversationQuality], quality, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get(self, async_client: AsyncTelnyx) -> None:
        quality = await async_client.ai.conversations.quality.get(
            "1d3c7b9a-5e2f-4a61-8b0d-7c9e2f4a6b13",
        )
        assert_matches_type(QualityGetResponse, quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.conversations.quality.with_raw_response.get(
            "1d3c7b9a-5e2f-4a61-8b0d-7c9e2f4a6b13",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        quality = await response.parse()
        assert_matches_type(QualityGetResponse, quality, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.conversations.quality.with_streaming_response.get(
            "1d3c7b9a-5e2f-4a61-8b0d-7c9e2f4a6b13",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            quality = await response.parse()
            assert_matches_type(QualityGetResponse, quality, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `conversation_id` but received ''"):
            await async_client.ai.conversations.quality.with_raw_response.get(
                "",
            )
