# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types import (
    CommunitySttEngine,
    SttIntegrationListResponse,
    SttIntegrationRetrieveDiscoverableResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSttIntegrations:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.create(
            models=[{"name": "v1"}],
            name="my-transcription-engine",
            websocket_url="wss://stt.example.com/stream",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.create(
            models=[
                {
                    "name": "v1",
                    "supported_languages": ["en"],
                }
            ],
            name="my-transcription-engine",
            websocket_url="wss://stt.example.com/stream",
            connect_timeout_ms=0,
            contact_email="contact_email",
            data_retention_policy_url="data_retention_policy_url",
            default_model="v2",
            documentation_url="https://stt.example.com/docs",
            fallback_engine="fallback_engine",
            supported_encodings=["linear16", "linear32"],
            supported_sample_rates=[8000, 16000],
            visibility="private",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.stt_integrations.with_raw_response.create(
            models=[{"name": "v1"}],
            name="my-transcription-engine",
            websocket_url="wss://stt.example.com/stream",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.stt_integrations.with_streaming_response.create(
            models=[{"name": "v1"}],
            name="my-transcription-engine",
            websocket_url="wss://stt.example.com/stream",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.retrieve(
            "id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Telnyx) -> None:
        response = client.stt_integrations.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Telnyx) -> None:
        with client.stt_integrations.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.stt_integrations.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.update(
            id="id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.update(
            id="id",
            connect_timeout_ms=0,
            contact_email="stt-oncall@example.com",
            data_retention_policy_url="data_retention_policy_url",
            default_model="v2",
            documentation_url="https://example.com",
            fallback_engine="fallback_engine",
            models=[
                {
                    "name": "v1",
                    "supported_languages": ["en"],
                },
                {
                    "name": "v2",
                    "supported_languages": ["en", "es"],
                },
            ],
            name="name",
            supported_encodings=[],
            supported_sample_rates=[],
            visibility="private",
            websocket_url="wss://stt.example.com/stream",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Telnyx) -> None:
        response = client.stt_integrations.with_raw_response.update(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Telnyx) -> None:
        with client.stt_integrations.with_streaming_response.update(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.stt_integrations.with_raw_response.update(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.list()
        assert_matches_type(SttIntegrationListResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.list(
            page={
                "number": 1,
                "size": 20,
            },
            status="draft",
            visibility="private",
        )
        assert_matches_type(SttIntegrationListResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.stt_integrations.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = response.parse()
        assert_matches_type(SttIntegrationListResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.stt_integrations.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = response.parse()
            assert_matches_type(SttIntegrationListResponse, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.delete(
            "id",
        )
        assert stt_integration is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.stt_integrations.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = response.parse()
        assert stt_integration is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.stt_integrations.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = response.parse()
            assert stt_integration is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.stt_integrations.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_disable(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.disable(
            "id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_disable(self, client: Telnyx) -> None:
        response = client.stt_integrations.with_raw_response.disable(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_disable(self, client: Telnyx) -> None:
        with client.stt_integrations.with_streaming_response.disable(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_disable(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.stt_integrations.with_raw_response.disable(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_enable(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.enable(
            "id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_enable(self, client: Telnyx) -> None:
        response = client.stt_integrations.with_raw_response.enable(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_enable(self, client: Telnyx) -> None:
        with client.stt_integrations.with_streaming_response.enable(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_enable(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.stt_integrations.with_raw_response.enable(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_replace(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.replace(
            id="id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_replace_with_all_params(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.replace(
            id="id",
            connect_timeout_ms=0,
            contact_email="stt-oncall@example.com",
            data_retention_policy_url="data_retention_policy_url",
            default_model="v2",
            documentation_url="https://example.com",
            fallback_engine="fallback_engine",
            models=[
                {
                    "name": "v1",
                    "supported_languages": ["en"],
                },
                {
                    "name": "v2",
                    "supported_languages": ["en", "es"],
                },
            ],
            name="name",
            supported_encodings=[],
            supported_sample_rates=[],
            visibility="private",
            websocket_url="wss://stt.example.com/stream",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_replace(self, client: Telnyx) -> None:
        response = client.stt_integrations.with_raw_response.replace(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_replace(self, client: Telnyx) -> None:
        with client.stt_integrations.with_streaming_response.replace(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_replace(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.stt_integrations.with_raw_response.replace(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_discoverable(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.retrieve_discoverable()
        assert_matches_type(SttIntegrationRetrieveDiscoverableResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_discoverable_with_all_params(self, client: Telnyx) -> None:
        stt_integration = client.stt_integrations.retrieve_discoverable(
            page={
                "number": 1,
                "size": 20,
            },
            status="draft",
            visibility="private",
        )
        assert_matches_type(SttIntegrationRetrieveDiscoverableResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_discoverable(self, client: Telnyx) -> None:
        response = client.stt_integrations.with_raw_response.retrieve_discoverable()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = response.parse()
        assert_matches_type(SttIntegrationRetrieveDiscoverableResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_discoverable(self, client: Telnyx) -> None:
        with client.stt_integrations.with_streaming_response.retrieve_discoverable() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = response.parse()
            assert_matches_type(SttIntegrationRetrieveDiscoverableResponse, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncSttIntegrations:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.create(
            models=[{"name": "v1"}],
            name="my-transcription-engine",
            websocket_url="wss://stt.example.com/stream",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.create(
            models=[
                {
                    "name": "v1",
                    "supported_languages": ["en"],
                }
            ],
            name="my-transcription-engine",
            websocket_url="wss://stt.example.com/stream",
            connect_timeout_ms=0,
            contact_email="contact_email",
            data_retention_policy_url="data_retention_policy_url",
            default_model="v2",
            documentation_url="https://stt.example.com/docs",
            fallback_engine="fallback_engine",
            supported_encodings=["linear16", "linear32"],
            supported_sample_rates=[8000, 16000],
            visibility="private",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.stt_integrations.with_raw_response.create(
            models=[{"name": "v1"}],
            name="my-transcription-engine",
            websocket_url="wss://stt.example.com/stream",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = await response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.stt_integrations.with_streaming_response.create(
            models=[{"name": "v1"}],
            name="my-transcription-engine",
            websocket_url="wss://stt.example.com/stream",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = await response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.retrieve(
            "id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.stt_integrations.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = await response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        async with async_client.stt_integrations.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = await response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.stt_integrations.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.update(
            id="id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.update(
            id="id",
            connect_timeout_ms=0,
            contact_email="stt-oncall@example.com",
            data_retention_policy_url="data_retention_policy_url",
            default_model="v2",
            documentation_url="https://example.com",
            fallback_engine="fallback_engine",
            models=[
                {
                    "name": "v1",
                    "supported_languages": ["en"],
                },
                {
                    "name": "v2",
                    "supported_languages": ["en", "es"],
                },
            ],
            name="name",
            supported_encodings=[],
            supported_sample_rates=[],
            visibility="private",
            websocket_url="wss://stt.example.com/stream",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.stt_integrations.with_raw_response.update(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = await response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncTelnyx) -> None:
        async with async_client.stt_integrations.with_streaming_response.update(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = await response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.stt_integrations.with_raw_response.update(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.list()
        assert_matches_type(SttIntegrationListResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.list(
            page={
                "number": 1,
                "size": 20,
            },
            status="draft",
            visibility="private",
        )
        assert_matches_type(SttIntegrationListResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.stt_integrations.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = await response.parse()
        assert_matches_type(SttIntegrationListResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.stt_integrations.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = await response.parse()
            assert_matches_type(SttIntegrationListResponse, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.delete(
            "id",
        )
        assert stt_integration is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.stt_integrations.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = await response.parse()
        assert stt_integration is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.stt_integrations.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = await response.parse()
            assert stt_integration is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.stt_integrations.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_disable(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.disable(
            "id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_disable(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.stt_integrations.with_raw_response.disable(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = await response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_disable(self, async_client: AsyncTelnyx) -> None:
        async with async_client.stt_integrations.with_streaming_response.disable(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = await response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_disable(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.stt_integrations.with_raw_response.disable(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_enable(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.enable(
            "id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_enable(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.stt_integrations.with_raw_response.enable(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = await response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_enable(self, async_client: AsyncTelnyx) -> None:
        async with async_client.stt_integrations.with_streaming_response.enable(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = await response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_enable(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.stt_integrations.with_raw_response.enable(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_replace(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.replace(
            id="id",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_replace_with_all_params(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.replace(
            id="id",
            connect_timeout_ms=0,
            contact_email="stt-oncall@example.com",
            data_retention_policy_url="data_retention_policy_url",
            default_model="v2",
            documentation_url="https://example.com",
            fallback_engine="fallback_engine",
            models=[
                {
                    "name": "v1",
                    "supported_languages": ["en"],
                },
                {
                    "name": "v2",
                    "supported_languages": ["en", "es"],
                },
            ],
            name="name",
            supported_encodings=[],
            supported_sample_rates=[],
            visibility="private",
            websocket_url="wss://stt.example.com/stream",
        )
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_replace(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.stt_integrations.with_raw_response.replace(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = await response.parse()
        assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_replace(self, async_client: AsyncTelnyx) -> None:
        async with async_client.stt_integrations.with_streaming_response.replace(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = await response.parse()
            assert_matches_type(CommunitySttEngine, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_replace(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.stt_integrations.with_raw_response.replace(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_discoverable(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.retrieve_discoverable()
        assert_matches_type(SttIntegrationRetrieveDiscoverableResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_discoverable_with_all_params(self, async_client: AsyncTelnyx) -> None:
        stt_integration = await async_client.stt_integrations.retrieve_discoverable(
            page={
                "number": 1,
                "size": 20,
            },
            status="draft",
            visibility="private",
        )
        assert_matches_type(SttIntegrationRetrieveDiscoverableResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_discoverable(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.stt_integrations.with_raw_response.retrieve_discoverable()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stt_integration = await response.parse()
        assert_matches_type(SttIntegrationRetrieveDiscoverableResponse, stt_integration, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_discoverable(self, async_client: AsyncTelnyx) -> None:
        async with async_client.stt_integrations.with_streaming_response.retrieve_discoverable() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stt_integration = await response.parse()
            assert_matches_type(SttIntegrationRetrieveDiscoverableResponse, stt_integration, path=["response"])

        assert cast(Any, response.is_closed) is True
