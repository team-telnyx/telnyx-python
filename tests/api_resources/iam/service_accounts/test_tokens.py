# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx._utils import parse_datetime
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from telnyx.types.iam.service_accounts import (
    TokenCreateResponse,
    IamServiceAccountToken,
    IamServiceAccountTokenResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTokens:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        token = client.iam.service_accounts.tokens.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="release-pipeline",
        )
        assert_matches_type(TokenCreateResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        token = client.iam.service_accounts.tokens.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="release-pipeline",
            expires_at=parse_datetime("2027-05-24T00:00:00Z"),
            tags=["ci"],
        )
        assert_matches_type(TokenCreateResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.tokens.with_raw_response.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="release-pipeline",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = response.parse()
        assert_matches_type(TokenCreateResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.iam.service_accounts.tokens.with_streaming_response.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="release-pipeline",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = response.parse()
            assert_matches_type(TokenCreateResponse, token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.tokens.with_raw_response.create(
                id="",
                name="release-pipeline",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Telnyx) -> None:
        token = client.iam.service_accounts.tokens.retrieve(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.tokens.with_raw_response.retrieve(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Telnyx) -> None:
        with client.iam.service_accounts.tokens.with_streaming_response.retrieve(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.tokens.with_raw_response.retrieve(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            client.iam.service_accounts.tokens.with_raw_response.retrieve(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Telnyx) -> None:
        token = client.iam.service_accounts.tokens.update(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Telnyx) -> None:
        token = client.iam.service_accounts.tokens.update(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="x",
            tags=["ci", "numbers"],
        )
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.tokens.with_raw_response.update(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Telnyx) -> None:
        with client.iam.service_accounts.tokens.with_streaming_response.update(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.tokens.with_raw_response.update(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            client.iam.service_accounts.tokens.with_raw_response.update(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        token = client.iam.service_accounts.tokens.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(SyncDefaultFlatPagination[IamServiceAccountToken], token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        token = client.iam.service_accounts.tokens.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            filter_name_contains="filter[name][contains]",
            filter_status=["active"],
            filter_tags_overlaps=["string"],
            filter_used=True,
            page_number=1,
            page_size=1,
        )
        assert_matches_type(SyncDefaultFlatPagination[IamServiceAccountToken], token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.tokens.with_raw_response.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[IamServiceAccountToken], token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.iam.service_accounts.tokens.with_streaming_response.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[IamServiceAccountToken], token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.tokens.with_raw_response.list(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        token = client.iam.service_accounts.tokens.delete(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.tokens.with_raw_response.delete(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.iam.service_accounts.tokens.with_streaming_response.delete(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.tokens.with_raw_response.delete(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            client.iam.service_accounts.tokens.with_raw_response.delete(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )


class TestAsyncTokens:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        token = await async_client.iam.service_accounts.tokens.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="release-pipeline",
        )
        assert_matches_type(TokenCreateResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        token = await async_client.iam.service_accounts.tokens.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="release-pipeline",
            expires_at=parse_datetime("2027-05-24T00:00:00Z"),
            tags=["ci"],
        )
        assert_matches_type(TokenCreateResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.tokens.with_raw_response.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="release-pipeline",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = await response.parse()
        assert_matches_type(TokenCreateResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.tokens.with_streaming_response.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="release-pipeline",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = await response.parse()
            assert_matches_type(TokenCreateResponse, token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.tokens.with_raw_response.create(
                id="",
                name="release-pipeline",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncTelnyx) -> None:
        token = await async_client.iam.service_accounts.tokens.retrieve(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.tokens.with_raw_response.retrieve(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = await response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.tokens.with_streaming_response.retrieve(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = await response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.tokens.with_raw_response.retrieve(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            await async_client.iam.service_accounts.tokens.with_raw_response.retrieve(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncTelnyx) -> None:
        token = await async_client.iam.service_accounts.tokens.update(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncTelnyx) -> None:
        token = await async_client.iam.service_accounts.tokens.update(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            name="x",
            tags=["ci", "numbers"],
        )
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.tokens.with_raw_response.update(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = await response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.tokens.with_streaming_response.update(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = await response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.tokens.with_raw_response.update(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            await async_client.iam.service_accounts.tokens.with_raw_response.update(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        token = await async_client.iam.service_accounts.tokens.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(AsyncDefaultFlatPagination[IamServiceAccountToken], token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        token = await async_client.iam.service_accounts.tokens.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            filter_name_contains="filter[name][contains]",
            filter_status=["active"],
            filter_tags_overlaps=["string"],
            filter_used=True,
            page_number=1,
            page_size=1,
        )
        assert_matches_type(AsyncDefaultFlatPagination[IamServiceAccountToken], token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.tokens.with_raw_response.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[IamServiceAccountToken], token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.tokens.with_streaming_response.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = await response.parse()
            assert_matches_type(AsyncDefaultFlatPagination[IamServiceAccountToken], token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.tokens.with_raw_response.list(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        token = await async_client.iam.service_accounts.tokens.delete(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.tokens.with_raw_response.delete(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        token = await response.parse()
        assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.tokens.with_streaming_response.delete(
            token_id="SAT01A1D0299A618C233DCFFB31B8490913",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            token = await response.parse()
            assert_matches_type(IamServiceAccountTokenResponse, token, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.tokens.with_raw_response.delete(
                token_id="SAT01A1D0299A618C233DCFFB31B8490913",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `token_id` but received ''"):
            await async_client.iam.service_accounts.tokens.with_raw_response.delete(
                token_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )
