# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types.agent_repos import MaintenanceSweepResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMaintenance:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_sweep(self, client: Telnyx) -> None:
        maintenance = client.agent_repos.maintenance.sweep()
        assert_matches_type(MaintenanceSweepResponse, maintenance, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_sweep(self, client: Telnyx) -> None:
        response = client.agent_repos.maintenance.with_raw_response.sweep()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        maintenance = response.parse()
        assert_matches_type(MaintenanceSweepResponse, maintenance, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_sweep(self, client: Telnyx) -> None:
        with client.agent_repos.maintenance.with_streaming_response.sweep() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            maintenance = response.parse()
            assert_matches_type(MaintenanceSweepResponse, maintenance, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncMaintenance:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_sweep(self, async_client: AsyncTelnyx) -> None:
        maintenance = await async_client.agent_repos.maintenance.sweep()
        assert_matches_type(MaintenanceSweepResponse, maintenance, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_sweep(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.maintenance.with_raw_response.sweep()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        maintenance = await response.parse()
        assert_matches_type(MaintenanceSweepResponse, maintenance, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_sweep(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.maintenance.with_streaming_response.sweep() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            maintenance = await response.parse()
            assert_matches_type(MaintenanceSweepResponse, maintenance, path=["response"])

        assert cast(Any, response.is_closed) is True
