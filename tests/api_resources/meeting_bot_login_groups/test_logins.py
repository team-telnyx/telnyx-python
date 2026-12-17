# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types.meeting_bot_login_groups import LoginCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestLogins:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_1(self, client: Telnyx) -> None:
        login = client.meeting_bot_login_groups.logins.create(
            id="id",
            email="xxx",
            password="x",
        )
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_1(self, client: Telnyx) -> None:
        response = client.meeting_bot_login_groups.logins.with_raw_response.create(
            id="id",
            email="xxx",
            password="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        login = response.parse()
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_1(self, client: Telnyx) -> None:
        with client.meeting_bot_login_groups.logins.with_streaming_response.create(
            id="id",
            email="xxx",
            password="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            login = response.parse()
            assert_matches_type(LoginCreateResponse, login, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create_overload_1(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.meeting_bot_login_groups.logins.with_raw_response.create(
                id="",
                email="xxx",
                password="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_2(self, client: Telnyx) -> None:
        login = client.meeting_bot_login_groups.logins.create(
            id="id",
            certificate="x",
            email="xxx",
            private_key="x",
        )
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: Telnyx) -> None:
        login = client.meeting_bot_login_groups.logins.create(
            id="id",
            certificate="x",
            email="xxx",
            private_key="x",
            workspace_domain="x",
        )
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_2(self, client: Telnyx) -> None:
        response = client.meeting_bot_login_groups.logins.with_raw_response.create(
            id="id",
            certificate="x",
            email="xxx",
            private_key="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        login = response.parse()
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_2(self, client: Telnyx) -> None:
        with client.meeting_bot_login_groups.logins.with_streaming_response.create(
            id="id",
            certificate="x",
            email="xxx",
            private_key="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            login = response.parse()
            assert_matches_type(LoginCreateResponse, login, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create_overload_2(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.meeting_bot_login_groups.logins.with_raw_response.create(
                id="",
                certificate="x",
                email="xxx",
                private_key="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        login = client.meeting_bot_login_groups.logins.delete(
            login_id="login_id",
            id="id",
        )
        assert login is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.meeting_bot_login_groups.logins.with_raw_response.delete(
            login_id="login_id",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        login = response.parse()
        assert login is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.meeting_bot_login_groups.logins.with_streaming_response.delete(
            login_id="login_id",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            login = response.parse()
            assert login is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.meeting_bot_login_groups.logins.with_raw_response.delete(
                login_id="login_id",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `login_id` but received ''"):
            client.meeting_bot_login_groups.logins.with_raw_response.delete(
                login_id="",
                id="id",
            )


class TestAsyncLogins:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncTelnyx) -> None:
        login = await async_client.meeting_bot_login_groups.logins.create(
            id="id",
            email="xxx",
            password="x",
        )
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.meeting_bot_login_groups.logins.with_raw_response.create(
            id="id",
            email="xxx",
            password="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        login = await response.parse()
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncTelnyx) -> None:
        async with async_client.meeting_bot_login_groups.logins.with_streaming_response.create(
            id="id",
            email="xxx",
            password="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            login = await response.parse()
            assert_matches_type(LoginCreateResponse, login, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create_overload_1(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.meeting_bot_login_groups.logins.with_raw_response.create(
                id="",
                email="xxx",
                password="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncTelnyx) -> None:
        login = await async_client.meeting_bot_login_groups.logins.create(
            id="id",
            certificate="x",
            email="xxx",
            private_key="x",
        )
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncTelnyx) -> None:
        login = await async_client.meeting_bot_login_groups.logins.create(
            id="id",
            certificate="x",
            email="xxx",
            private_key="x",
            workspace_domain="x",
        )
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.meeting_bot_login_groups.logins.with_raw_response.create(
            id="id",
            certificate="x",
            email="xxx",
            private_key="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        login = await response.parse()
        assert_matches_type(LoginCreateResponse, login, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncTelnyx) -> None:
        async with async_client.meeting_bot_login_groups.logins.with_streaming_response.create(
            id="id",
            certificate="x",
            email="xxx",
            private_key="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            login = await response.parse()
            assert_matches_type(LoginCreateResponse, login, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create_overload_2(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.meeting_bot_login_groups.logins.with_raw_response.create(
                id="",
                certificate="x",
                email="xxx",
                private_key="x",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        login = await async_client.meeting_bot_login_groups.logins.delete(
            login_id="login_id",
            id="id",
        )
        assert login is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.meeting_bot_login_groups.logins.with_raw_response.delete(
            login_id="login_id",
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        login = await response.parse()
        assert login is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.meeting_bot_login_groups.logins.with_streaming_response.delete(
            login_id="login_id",
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            login = await response.parse()
            assert login is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.meeting_bot_login_groups.logins.with_raw_response.delete(
                login_id="login_id",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `login_id` but received ''"):
            await async_client.meeting_bot_login_groups.logins.with_raw_response.delete(
                login_id="",
                id="id",
            )
