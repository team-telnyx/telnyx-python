# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from telnyx.types.iam.api_keys import (
    IamAPIKeyScope,
    IamAPIKeyScopeResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestScopes:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        scope = client.iam.api_keys.scopes.create(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        )
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        scope = client.iam.api_keys.scopes.create(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
            effect="allow",
        )
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.iam.api_keys.scopes.with_raw_response.create(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        scope = response.parse()
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.iam.api_keys.scopes.with_streaming_response.create(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            scope = response.parse()
            assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.api_keys.scopes.with_raw_response.create(
                id="",
                actions=["phone_numbers.list", "number_order.create", "number.update"],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Telnyx) -> None:
        scope = client.iam.api_keys.scopes.update(
            scope_id="5d2e8f14-6a37-4b9c-8e01-7f3a9c2d4b66",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.*"],
            effect="allow",
        )
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Telnyx) -> None:
        response = client.iam.api_keys.scopes.with_raw_response.update(
            scope_id="5d2e8f14-6a37-4b9c-8e01-7f3a9c2d4b66",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.*"],
            effect="allow",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        scope = response.parse()
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Telnyx) -> None:
        with client.iam.api_keys.scopes.with_streaming_response.update(
            scope_id="5d2e8f14-6a37-4b9c-8e01-7f3a9c2d4b66",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.*"],
            effect="allow",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            scope = response.parse()
            assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.api_keys.scopes.with_raw_response.update(
                scope_id="5d2e8f14-6a37-4b9c-8e01-7f3a9c2d4b66",
                id="",
                actions=["phone_numbers.list", "number_order.*"],
                effect="allow",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `scope_id` but received ''"):
            client.iam.api_keys.scopes.with_raw_response.update(
                scope_id="",
                id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
                actions=["phone_numbers.list", "number_order.*"],
                effect="allow",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        scope = client.iam.api_keys.scopes.list(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        )
        assert_matches_type(SyncDefaultFlatPagination[IamAPIKeyScope], scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        scope = client.iam.api_keys.scopes.list(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            page_number=1,
            page_size=1,
        )
        assert_matches_type(SyncDefaultFlatPagination[IamAPIKeyScope], scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.iam.api_keys.scopes.with_raw_response.list(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        scope = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[IamAPIKeyScope], scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.iam.api_keys.scopes.with_streaming_response.list(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            scope = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[IamAPIKeyScope], scope, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.api_keys.scopes.with_raw_response.list(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        scope = client.iam.api_keys.scopes.delete(
            scope_id="9e4a1c7b-2d58-4f63-a0b9-3c6e8d1f5a27",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        )
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.iam.api_keys.scopes.with_raw_response.delete(
            scope_id="9e4a1c7b-2d58-4f63-a0b9-3c6e8d1f5a27",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        scope = response.parse()
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.iam.api_keys.scopes.with_streaming_response.delete(
            scope_id="9e4a1c7b-2d58-4f63-a0b9-3c6e8d1f5a27",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            scope = response.parse()
            assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.api_keys.scopes.with_raw_response.delete(
                scope_id="9e4a1c7b-2d58-4f63-a0b9-3c6e8d1f5a27",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `scope_id` but received ''"):
            client.iam.api_keys.scopes.with_raw_response.delete(
                scope_id="",
                id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            )


class TestAsyncScopes:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        scope = await async_client.iam.api_keys.scopes.create(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        )
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        scope = await async_client.iam.api_keys.scopes.create(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
            effect="allow",
        )
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.api_keys.scopes.with_raw_response.create(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        scope = await response.parse()
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.api_keys.scopes.with_streaming_response.create(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            scope = await response.parse()
            assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.api_keys.scopes.with_raw_response.create(
                id="",
                actions=["phone_numbers.list", "number_order.create", "number.update"],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncTelnyx) -> None:
        scope = await async_client.iam.api_keys.scopes.update(
            scope_id="5d2e8f14-6a37-4b9c-8e01-7f3a9c2d4b66",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.*"],
            effect="allow",
        )
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.api_keys.scopes.with_raw_response.update(
            scope_id="5d2e8f14-6a37-4b9c-8e01-7f3a9c2d4b66",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.*"],
            effect="allow",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        scope = await response.parse()
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.api_keys.scopes.with_streaming_response.update(
            scope_id="5d2e8f14-6a37-4b9c-8e01-7f3a9c2d4b66",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            actions=["phone_numbers.list", "number_order.*"],
            effect="allow",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            scope = await response.parse()
            assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.api_keys.scopes.with_raw_response.update(
                scope_id="5d2e8f14-6a37-4b9c-8e01-7f3a9c2d4b66",
                id="",
                actions=["phone_numbers.list", "number_order.*"],
                effect="allow",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `scope_id` but received ''"):
            await async_client.iam.api_keys.scopes.with_raw_response.update(
                scope_id="",
                id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
                actions=["phone_numbers.list", "number_order.*"],
                effect="allow",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        scope = await async_client.iam.api_keys.scopes.list(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        )
        assert_matches_type(AsyncDefaultFlatPagination[IamAPIKeyScope], scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        scope = await async_client.iam.api_keys.scopes.list(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            page_number=1,
            page_size=1,
        )
        assert_matches_type(AsyncDefaultFlatPagination[IamAPIKeyScope], scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.api_keys.scopes.with_raw_response.list(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        scope = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[IamAPIKeyScope], scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.api_keys.scopes.with_streaming_response.list(
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            scope = await response.parse()
            assert_matches_type(AsyncDefaultFlatPagination[IamAPIKeyScope], scope, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.api_keys.scopes.with_raw_response.list(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        scope = await async_client.iam.api_keys.scopes.delete(
            scope_id="9e4a1c7b-2d58-4f63-a0b9-3c6e8d1f5a27",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        )
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.api_keys.scopes.with_raw_response.delete(
            scope_id="9e4a1c7b-2d58-4f63-a0b9-3c6e8d1f5a27",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        scope = await response.parse()
        assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.api_keys.scopes.with_streaming_response.delete(
            scope_id="9e4a1c7b-2d58-4f63-a0b9-3c6e8d1f5a27",
            id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            scope = await response.parse()
            assert_matches_type(IamAPIKeyScopeResponse, scope, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.api_keys.scopes.with_raw_response.delete(
                scope_id="9e4a1c7b-2d58-4f63-a0b9-3c6e8d1f5a27",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `scope_id` but received ''"):
            await async_client.iam.api_keys.scopes.with_raw_response.delete(
                scope_id="",
                id="KEY019A6C2E5B7D4F1A8C3E9B0D2F4A6C8E",
            )
