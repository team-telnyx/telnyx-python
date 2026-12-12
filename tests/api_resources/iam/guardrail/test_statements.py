# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from telnyx.types.iam.guardrail import (
    IamGuardrailStatement,
    IamGuardrailStatementResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestStatements:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        statement = client.iam.guardrail.statements.create(
            actions=["*"],
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        statement = client.iam.guardrail.statements.create(
            actions=["*"],
            conditions={"auth_methods": ["v2_api_key"]},
            effect="allow",
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.iam.guardrail.statements.with_raw_response.create(
            actions=["*"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = response.parse()
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.iam.guardrail.statements.with_streaming_response.create(
            actions=["*"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = response.parse()
            assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Telnyx) -> None:
        statement = client.iam.guardrail.statements.update(
            statement_id="b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
            actions=["number.delete"],
            effect="deny",
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Telnyx) -> None:
        statement = client.iam.guardrail.statements.update(
            statement_id="b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
            actions=["number.delete"],
            effect="deny",
            conditions={"auth_methods": ["v2_api_key"]},
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Telnyx) -> None:
        response = client.iam.guardrail.statements.with_raw_response.update(
            statement_id="b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
            actions=["number.delete"],
            effect="deny",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = response.parse()
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Telnyx) -> None:
        with client.iam.guardrail.statements.with_streaming_response.update(
            statement_id="b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
            actions=["number.delete"],
            effect="deny",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = response.parse()
            assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `statement_id` but received ''"):
            client.iam.guardrail.statements.with_raw_response.update(
                statement_id="",
                actions=["number.delete"],
                effect="deny",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        statement = client.iam.guardrail.statements.list()
        assert_matches_type(SyncDefaultFlatPagination[IamGuardrailStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        statement = client.iam.guardrail.statements.list(
            page_number=1,
            page_size=1,
        )
        assert_matches_type(SyncDefaultFlatPagination[IamGuardrailStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.iam.guardrail.statements.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[IamGuardrailStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.iam.guardrail.statements.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[IamGuardrailStatement], statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        statement = client.iam.guardrail.statements.delete(
            "b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.iam.guardrail.statements.with_raw_response.delete(
            "b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = response.parse()
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.iam.guardrail.statements.with_streaming_response.delete(
            "b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = response.parse()
            assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `statement_id` but received ''"):
            client.iam.guardrail.statements.with_raw_response.delete(
                "",
            )


class TestAsyncStatements:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.guardrail.statements.create(
            actions=["*"],
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.guardrail.statements.create(
            actions=["*"],
            conditions={"auth_methods": ["v2_api_key"]},
            effect="allow",
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.guardrail.statements.with_raw_response.create(
            actions=["*"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = await response.parse()
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.guardrail.statements.with_streaming_response.create(
            actions=["*"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = await response.parse()
            assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.guardrail.statements.update(
            statement_id="b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
            actions=["number.delete"],
            effect="deny",
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.guardrail.statements.update(
            statement_id="b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
            actions=["number.delete"],
            effect="deny",
            conditions={"auth_methods": ["v2_api_key"]},
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.guardrail.statements.with_raw_response.update(
            statement_id="b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
            actions=["number.delete"],
            effect="deny",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = await response.parse()
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.guardrail.statements.with_streaming_response.update(
            statement_id="b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
            actions=["number.delete"],
            effect="deny",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = await response.parse()
            assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `statement_id` but received ''"):
            await async_client.iam.guardrail.statements.with_raw_response.update(
                statement_id="",
                actions=["number.delete"],
                effect="deny",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.guardrail.statements.list()
        assert_matches_type(AsyncDefaultFlatPagination[IamGuardrailStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.guardrail.statements.list(
            page_number=1,
            page_size=1,
        )
        assert_matches_type(AsyncDefaultFlatPagination[IamGuardrailStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.guardrail.statements.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[IamGuardrailStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.guardrail.statements.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = await response.parse()
            assert_matches_type(AsyncDefaultFlatPagination[IamGuardrailStatement], statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.guardrail.statements.delete(
            "b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
        )
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.guardrail.statements.with_raw_response.delete(
            "b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = await response.parse()
        assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.guardrail.statements.with_streaming_response.delete(
            "b7e2d9f4-1a3c-4f6e-8d20-5c9a0e3f7b61",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = await response.parse()
            assert_matches_type(IamGuardrailStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `statement_id` but received ''"):
            await async_client.iam.guardrail.statements.with_raw_response.delete(
                "",
            )
