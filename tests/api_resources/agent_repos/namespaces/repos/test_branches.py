# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types.agent_repos.namespaces.repos import BranchCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestBranches:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        branch = client.agent_repos.namespaces.repos.branches.create(
            path_name="name",
            namespace="namespace",
            body_name="experiment",
        )
        assert_matches_type(BranchCreateResponse, branch, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        branch = client.agent_repos.namespaces.repos.branches.create(
            path_name="name",
            namespace="namespace",
            body_name="experiment",
            from_="refs/heads/main",
        )
        assert_matches_type(BranchCreateResponse, branch, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.branches.with_raw_response.create(
            path_name="name",
            namespace="namespace",
            body_name="experiment",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        branch = response.parse()
        assert_matches_type(BranchCreateResponse, branch, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.branches.with_streaming_response.create(
            path_name="name",
            namespace="namespace",
            body_name="experiment",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            branch = response.parse()
            assert_matches_type(BranchCreateResponse, branch, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.branches.with_raw_response.create(
                path_name="name",
                namespace="",
                body_name="experiment",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_name` but received ''"):
            client.agent_repos.namespaces.repos.branches.with_raw_response.create(
                path_name="",
                namespace="namespace",
                body_name="experiment",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        branch = client.agent_repos.namespaces.repos.branches.delete(
            branch="branch",
            namespace="namespace",
            name="name",
        )
        assert branch is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.agent_repos.namespaces.repos.branches.with_raw_response.delete(
            branch="branch",
            namespace="namespace",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        branch = response.parse()
        assert branch is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.agent_repos.namespaces.repos.branches.with_streaming_response.delete(
            branch="branch",
            namespace="namespace",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            branch = response.parse()
            assert branch is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            client.agent_repos.namespaces.repos.branches.with_raw_response.delete(
                branch="branch",
                namespace="",
                name="name",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            client.agent_repos.namespaces.repos.branches.with_raw_response.delete(
                branch="branch",
                namespace="namespace",
                name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `branch` but received ''"):
            client.agent_repos.namespaces.repos.branches.with_raw_response.delete(
                branch="",
                namespace="namespace",
                name="name",
            )


class TestAsyncBranches:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        branch = await async_client.agent_repos.namespaces.repos.branches.create(
            path_name="name",
            namespace="namespace",
            body_name="experiment",
        )
        assert_matches_type(BranchCreateResponse, branch, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        branch = await async_client.agent_repos.namespaces.repos.branches.create(
            path_name="name",
            namespace="namespace",
            body_name="experiment",
            from_="refs/heads/main",
        )
        assert_matches_type(BranchCreateResponse, branch, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.branches.with_raw_response.create(
            path_name="name",
            namespace="namespace",
            body_name="experiment",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        branch = await response.parse()
        assert_matches_type(BranchCreateResponse, branch, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.branches.with_streaming_response.create(
            path_name="name",
            namespace="namespace",
            body_name="experiment",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            branch = await response.parse()
            assert_matches_type(BranchCreateResponse, branch, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.branches.with_raw_response.create(
                path_name="name",
                namespace="",
                body_name="experiment",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `path_name` but received ''"):
            await async_client.agent_repos.namespaces.repos.branches.with_raw_response.create(
                path_name="",
                namespace="namespace",
                body_name="experiment",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        branch = await async_client.agent_repos.namespaces.repos.branches.delete(
            branch="branch",
            namespace="namespace",
            name="name",
        )
        assert branch is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_repos.namespaces.repos.branches.with_raw_response.delete(
            branch="branch",
            namespace="namespace",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        branch = await response.parse()
        assert branch is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_repos.namespaces.repos.branches.with_streaming_response.delete(
            branch="branch",
            namespace="namespace",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            branch = await response.parse()
            assert branch is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `namespace` but received ''"):
            await async_client.agent_repos.namespaces.repos.branches.with_raw_response.delete(
                branch="branch",
                namespace="",
                name="name",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `name` but received ''"):
            await async_client.agent_repos.namespaces.repos.branches.with_raw_response.delete(
                branch="branch",
                namespace="namespace",
                name="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `branch` but received ''"):
            await async_client.agent_repos.namespaces.repos.branches.with_raw_response.delete(
                branch="",
                namespace="namespace",
                name="name",
            )
