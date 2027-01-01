# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types import AgentRepoRetrieveEventsResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAgentRepos:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_events(self, client: Telnyx) -> None:
        agent_repo = client.agent_repos.retrieve_events()
        assert_matches_type(AgentRepoRetrieveEventsResponse, agent_repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_events_with_all_params(self, client: Telnyx) -> None:
        agent_repo = client.agent_repos.retrieve_events(
            cursor="cursor",
            limit=1,
        )
        assert_matches_type(AgentRepoRetrieveEventsResponse, agent_repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_events(self, client: Telnyx) -> None:
        response = client.agent_repos.with_raw_response.retrieve_events()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_repo = response.parse()
        assert_matches_type(AgentRepoRetrieveEventsResponse, agent_repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_events(self, client: Telnyx) -> None:
        with client.agent_repos.with_streaming_response.retrieve_events() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_repo = response.parse()
            assert_matches_type(AgentRepoRetrieveEventsResponse, agent_repo, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncAgentRepos:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_events(self, async_client: AsyncTelnyx) -> None:
        agent_repo = await async_client.agent_repos.retrieve_events()
        assert_matches_type(AgentRepoRetrieveEventsResponse, agent_repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_events_with_all_params(self, async_client: AsyncTelnyx) -> None:
        agent_repo = await async_client.agent_repos.retrieve_events(
            cursor="cursor",
            limit=1,
        )
        assert_matches_type(AgentRepoRetrieveEventsResponse, agent_repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_events(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.with_raw_response.retrieve_events()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agent_repo = await response.parse()
        assert_matches_type(AgentRepoRetrieveEventsResponse, agent_repo, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_events(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.with_streaming_response.retrieve_events() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agent_repo = await response.parse()
            assert_matches_type(AgentRepoRetrieveEventsResponse, agent_repo, path=["response"])

        assert cast(Any, response.is_closed) is True
