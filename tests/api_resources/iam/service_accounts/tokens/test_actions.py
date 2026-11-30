# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types.iam.service_accounts import IamServiceAccountTokenResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestActions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_activate(self, client: Telnyx) -> None:
        action = client.iam.service_accounts.tokens.actions.activate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_activate(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.tokens.actions.with_raw_response.activate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_activate(self, client: Telnyx) -> None:
        with client.iam.service_accounts.tokens.actions.with_streaming_response.activate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_activate(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.tokens.actions.with_raw_response.activate(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            client.iam.service_accounts.tokens.actions.with_raw_response.activate(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_deactivate(self, client: Telnyx) -> None:
        action = client.iam.service_accounts.tokens.actions.deactivate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_deactivate(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.tokens.actions.with_raw_response.deactivate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_deactivate(self, client: Telnyx) -> None:
        with client.iam.service_accounts.tokens.actions.with_streaming_response.deactivate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_deactivate(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.tokens.actions.with_raw_response.deactivate(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            client.iam.service_accounts.tokens.actions.with_raw_response.deactivate(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )


class TestAsyncActions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_activate(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.iam.service_accounts.tokens.actions.activate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_activate(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.tokens.actions.with_raw_response.activate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_activate(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.tokens.actions.with_streaming_response.activate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_activate(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.tokens.actions.with_raw_response.activate(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            await async_client.iam.service_accounts.tokens.actions.with_raw_response.activate(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_deactivate(self, async_client: AsyncTelnyx) -> None:
        action = await async_client.iam.service_accounts.tokens.actions.deactivate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_deactivate(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.tokens.actions.with_raw_response.deactivate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        action = await response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_deactivate(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.tokens.actions.with_streaming_response.deactivate(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            action = await response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, action, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_deactivate(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.tokens.actions.with_raw_response.deactivate(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            await async_client.iam.service_accounts.tokens.actions.with_raw_response.deactivate(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )
