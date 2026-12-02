# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from telnyx.types.iam.roles import (
    IamRoleStatement,
    IamRoleStatementResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestStatements:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        statement = client.iam.roles.statements.create(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        statement = client.iam.roles.statements.create(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
            conditions={"ip": ["string"]},
            effect="allow",
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.iam.roles.statements.with_raw_response.create(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = response.parse()
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.iam.roles.statements.with_streaming_response.create(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = response.parse()
            assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `role_id` but received ''"):
            client.iam.roles.statements.with_raw_response.create(
                role_id="",
                actions=["phone_numbers.list", "number_order.create", "number.update"],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Telnyx) -> None:
        statement = client.iam.roles.statements.update(
            statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["number.*", "number_order.*", "phone_numbers.list"],
            effect="allow",
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Telnyx) -> None:
        statement = client.iam.roles.statements.update(
            statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["number.*", "number_order.*", "phone_numbers.list"],
            effect="allow",
            conditions={"ip": ["string"]},
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Telnyx) -> None:
        response = client.iam.roles.statements.with_raw_response.update(
            statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["number.*", "number_order.*", "phone_numbers.list"],
            effect="allow",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = response.parse()
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Telnyx) -> None:
        with client.iam.roles.statements.with_streaming_response.update(
            statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["number.*", "number_order.*", "phone_numbers.list"],
            effect="allow",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = response.parse()
            assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `role_id` but received ''"):
            client.iam.roles.statements.with_raw_response.update(
                statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
                role_id="",
                actions=["number.*", "number_order.*", "phone_numbers.list"],
                effect="allow",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `statement_id` but received ''"):
            client.iam.roles.statements.with_raw_response.update(
                statement_id="",
                role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
                actions=["number.*", "number_order.*", "phone_numbers.list"],
                effect="allow",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        statement = client.iam.roles.statements.list(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        )
        assert_matches_type(SyncDefaultFlatPagination[IamRoleStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        statement = client.iam.roles.statements.list(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            page_number=1,
            page_size=1,
        )
        assert_matches_type(SyncDefaultFlatPagination[IamRoleStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.iam.roles.statements.with_raw_response.list(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[IamRoleStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.iam.roles.statements.with_streaming_response.list(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[IamRoleStatement], statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `role_id` but received ''"):
            client.iam.roles.statements.with_raw_response.list(
                role_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        statement = client.iam.roles.statements.delete(
            statement_id="a52c8e71-3d94-4f0b-b6e2-9c17d4f8a023",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.iam.roles.statements.with_raw_response.delete(
            statement_id="a52c8e71-3d94-4f0b-b6e2-9c17d4f8a023",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = response.parse()
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.iam.roles.statements.with_streaming_response.delete(
            statement_id="a52c8e71-3d94-4f0b-b6e2-9c17d4f8a023",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = response.parse()
            assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `role_id` but received ''"):
            client.iam.roles.statements.with_raw_response.delete(
                statement_id="a52c8e71-3d94-4f0b-b6e2-9c17d4f8a023",
                role_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `statement_id` but received ''"):
            client.iam.roles.statements.with_raw_response.delete(
                statement_id="",
                role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            )


class TestAsyncStatements:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.roles.statements.create(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.roles.statements.create(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
            conditions={"ip": ["string"]},
            effect="allow",
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.roles.statements.with_raw_response.create(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = await response.parse()
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.roles.statements.with_streaming_response.create(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["phone_numbers.list", "number_order.create", "number.update"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = await response.parse()
            assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `role_id` but received ''"):
            await async_client.iam.roles.statements.with_raw_response.create(
                role_id="",
                actions=["phone_numbers.list", "number_order.create", "number.update"],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.roles.statements.update(
            statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["number.*", "number_order.*", "phone_numbers.list"],
            effect="allow",
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.roles.statements.update(
            statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["number.*", "number_order.*", "phone_numbers.list"],
            effect="allow",
            conditions={"ip": ["string"]},
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.roles.statements.with_raw_response.update(
            statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["number.*", "number_order.*", "phone_numbers.list"],
            effect="allow",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = await response.parse()
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.roles.statements.with_streaming_response.update(
            statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            actions=["number.*", "number_order.*", "phone_numbers.list"],
            effect="allow",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = await response.parse()
            assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `role_id` but received ''"):
            await async_client.iam.roles.statements.with_raw_response.update(
                statement_id="f319340f-b0f0-4c3e-a0e5-d5f65bc1bc4a",
                role_id="",
                actions=["number.*", "number_order.*", "phone_numbers.list"],
                effect="allow",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `statement_id` but received ''"):
            await async_client.iam.roles.statements.with_raw_response.update(
                statement_id="",
                role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
                actions=["number.*", "number_order.*", "phone_numbers.list"],
                effect="allow",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.roles.statements.list(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        )
        assert_matches_type(AsyncDefaultFlatPagination[IamRoleStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.roles.statements.list(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            page_number=1,
            page_size=1,
        )
        assert_matches_type(AsyncDefaultFlatPagination[IamRoleStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.roles.statements.with_raw_response.list(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[IamRoleStatement], statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.roles.statements.with_streaming_response.list(
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = await response.parse()
            assert_matches_type(AsyncDefaultFlatPagination[IamRoleStatement], statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `role_id` but received ''"):
            await async_client.iam.roles.statements.with_raw_response.list(
                role_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        statement = await async_client.iam.roles.statements.delete(
            statement_id="a52c8e71-3d94-4f0b-b6e2-9c17d4f8a023",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        )
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.roles.statements.with_raw_response.delete(
            statement_id="a52c8e71-3d94-4f0b-b6e2-9c17d4f8a023",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        statement = await response.parse()
        assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.roles.statements.with_streaming_response.delete(
            statement_id="a52c8e71-3d94-4f0b-b6e2-9c17d4f8a023",
            role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            statement = await response.parse()
            assert_matches_type(IamRoleStatementResponse, statement, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `role_id` but received ''"):
            await async_client.iam.roles.statements.with_raw_response.delete(
                statement_id="a52c8e71-3d94-4f0b-b6e2-9c17d4f8a023",
                role_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `statement_id` but received ''"):
            await async_client.iam.roles.statements.with_raw_response.delete(
                statement_id="",
                role_id="8c4a9715-0246-4c6f-9eca-390e13bd8af0",
            )
