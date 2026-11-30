# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types import (
    AISummarizeResponse,
    AIRetrieveSandboxAccessResponse,
    AIRetrieveSandboxGPUTypesResponse,
    AIRetrieveConversationHistoriesResponse,
)
from telnyx._utils import parse_datetime
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAI:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_conversation_histories(self, client: Telnyx) -> None:
        ai = client.ai.retrieve_conversation_histories(
            q="customer called about billing issue",
        )
        assert_matches_type(SyncDefaultFlatPagination[AIRetrieveConversationHistoriesResponse], ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_conversation_histories_with_all_params(self, client: Telnyx) -> None:
        ai = client.ai.retrieve_conversation_histories(
            q="customer called about billing issue",
            filter_ingested_at_gte=parse_datetime("2026-01-01T00:00:00Z"),
            filter_ingested_at_lte=parse_datetime("2026-12-31T23:59:59Z"),
            filter_record_created_at_gte=parse_datetime("2026-01-01T00:00:00Z"),
            filter_record_created_at_lte=parse_datetime("2026-12-31T23:59:59Z"),
            filter_record_id="rec-001",
            filter_region_in="USA,DEU",
            filter_retention="filter[retention]",
            filter_user_id="user-123",
            min_score=0.5,
            page_number=1,
            page_size=10,
            region="USA",
        )
        assert_matches_type(SyncDefaultFlatPagination[AIRetrieveConversationHistoriesResponse], ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_conversation_histories(self, client: Telnyx) -> None:
        response = client.ai.with_raw_response.retrieve_conversation_histories(
            q="customer called about billing issue",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ai = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[AIRetrieveConversationHistoriesResponse], ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_conversation_histories(self, client: Telnyx) -> None:
        with client.ai.with_streaming_response.retrieve_conversation_histories(
            q="customer called about billing issue",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ai = response.parse()
            assert_matches_type(
                SyncDefaultFlatPagination[AIRetrieveConversationHistoriesResponse], ai, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_sandbox_access(self, client: Telnyx) -> None:
        ai = client.ai.retrieve_sandbox_access()
        assert_matches_type(AIRetrieveSandboxAccessResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_sandbox_access(self, client: Telnyx) -> None:
        response = client.ai.with_raw_response.retrieve_sandbox_access()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ai = response.parse()
        assert_matches_type(AIRetrieveSandboxAccessResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_sandbox_access(self, client: Telnyx) -> None:
        with client.ai.with_streaming_response.retrieve_sandbox_access() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ai = response.parse()
            assert_matches_type(AIRetrieveSandboxAccessResponse, ai, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_sandbox_gpu_types(self, client: Telnyx) -> None:
        ai = client.ai.retrieve_sandbox_gpu_types()
        assert_matches_type(AIRetrieveSandboxGPUTypesResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_sandbox_gpu_types_with_all_params(self, client: Telnyx) -> None:
        ai = client.ai.retrieve_sandbox_gpu_types(
            page_number=1,
            page_size=1,
        )
        assert_matches_type(AIRetrieveSandboxGPUTypesResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_sandbox_gpu_types(self, client: Telnyx) -> None:
        response = client.ai.with_raw_response.retrieve_sandbox_gpu_types()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ai = response.parse()
        assert_matches_type(AIRetrieveSandboxGPUTypesResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_sandbox_gpu_types(self, client: Telnyx) -> None:
        with client.ai.with_streaming_response.retrieve_sandbox_gpu_types() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ai = response.parse()
            assert_matches_type(AIRetrieveSandboxGPUTypesResponse, ai, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_summarize(self, client: Telnyx) -> None:
        ai = client.ai.summarize(
            bucket="string",
            filename="string",
        )
        assert_matches_type(AISummarizeResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_summarize_with_all_params(self, client: Telnyx) -> None:
        ai = client.ai.summarize(
            bucket="string",
            filename="string",
            system_prompt="string",
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(AISummarizeResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_summarize(self, client: Telnyx) -> None:
        response = client.ai.with_raw_response.summarize(
            bucket="string",
            filename="string",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ai = response.parse()
        assert_matches_type(AISummarizeResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_summarize(self, client: Telnyx) -> None:
        with client.ai.with_streaming_response.summarize(
            bucket="string",
            filename="string",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ai = response.parse()
            assert_matches_type(AISummarizeResponse, ai, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncAI:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_conversation_histories(self, async_client: AsyncTelnyx) -> None:
        ai = await async_client.ai.retrieve_conversation_histories(
            q="customer called about billing issue",
        )
        assert_matches_type(AsyncDefaultFlatPagination[AIRetrieveConversationHistoriesResponse], ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_conversation_histories_with_all_params(self, async_client: AsyncTelnyx) -> None:
        ai = await async_client.ai.retrieve_conversation_histories(
            q="customer called about billing issue",
            filter_ingested_at_gte=parse_datetime("2026-01-01T00:00:00Z"),
            filter_ingested_at_lte=parse_datetime("2026-12-31T23:59:59Z"),
            filter_record_created_at_gte=parse_datetime("2026-01-01T00:00:00Z"),
            filter_record_created_at_lte=parse_datetime("2026-12-31T23:59:59Z"),
            filter_record_id="rec-001",
            filter_region_in="USA,DEU",
            filter_retention="filter[retention]",
            filter_user_id="user-123",
            min_score=0.5,
            page_number=1,
            page_size=10,
            region="USA",
        )
        assert_matches_type(AsyncDefaultFlatPagination[AIRetrieveConversationHistoriesResponse], ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_conversation_histories(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.with_raw_response.retrieve_conversation_histories(
            q="customer called about billing issue",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ai = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[AIRetrieveConversationHistoriesResponse], ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_conversation_histories(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.with_streaming_response.retrieve_conversation_histories(
            q="customer called about billing issue",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ai = await response.parse()
            assert_matches_type(
                AsyncDefaultFlatPagination[AIRetrieveConversationHistoriesResponse], ai, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_sandbox_access(self, async_client: AsyncTelnyx) -> None:
        ai = await async_client.ai.retrieve_sandbox_access()
        assert_matches_type(AIRetrieveSandboxAccessResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_sandbox_access(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.with_raw_response.retrieve_sandbox_access()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ai = await response.parse()
        assert_matches_type(AIRetrieveSandboxAccessResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_sandbox_access(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.with_streaming_response.retrieve_sandbox_access() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ai = await response.parse()
            assert_matches_type(AIRetrieveSandboxAccessResponse, ai, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_sandbox_gpu_types(self, async_client: AsyncTelnyx) -> None:
        ai = await async_client.ai.retrieve_sandbox_gpu_types()
        assert_matches_type(AIRetrieveSandboxGPUTypesResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_sandbox_gpu_types_with_all_params(self, async_client: AsyncTelnyx) -> None:
        ai = await async_client.ai.retrieve_sandbox_gpu_types(
            page_number=1,
            page_size=1,
        )
        assert_matches_type(AIRetrieveSandboxGPUTypesResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_sandbox_gpu_types(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.with_raw_response.retrieve_sandbox_gpu_types()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ai = await response.parse()
        assert_matches_type(AIRetrieveSandboxGPUTypesResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_sandbox_gpu_types(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.with_streaming_response.retrieve_sandbox_gpu_types() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ai = await response.parse()
            assert_matches_type(AIRetrieveSandboxGPUTypesResponse, ai, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_summarize(self, async_client: AsyncTelnyx) -> None:
        ai = await async_client.ai.summarize(
            bucket="string",
            filename="string",
        )
        assert_matches_type(AISummarizeResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_summarize_with_all_params(self, async_client: AsyncTelnyx) -> None:
        ai = await async_client.ai.summarize(
            bucket="string",
            filename="string",
            system_prompt="string",
            idempotency_key="8e03978e-40d5-43e8-bc93-6894a57f9326",
        )
        assert_matches_type(AISummarizeResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_summarize(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.with_raw_response.summarize(
            bucket="string",
            filename="string",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ai = await response.parse()
        assert_matches_type(AISummarizeResponse, ai, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_summarize(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.with_streaming_response.summarize(
            bucket="string",
            filename="string",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ai = await response.parse()
            assert_matches_type(AISummarizeResponse, ai, path=["response"])

        assert cast(Any, response.is_closed) is True
