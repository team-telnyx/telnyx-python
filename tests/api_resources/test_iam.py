# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types import (
    IamExplainResponse,
    IamSimulateResponse,
    IamRetrieveAccessLogsResponse,
)
from telnyx._utils import parse_datetime

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestIam:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_explain(self, client: Telnyx) -> None:
        iam = client.iam.explain(
            action="number_order.create",
            auth_method="oauth2",
            principal_id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            principal_type="service_account",
        )
        assert_matches_type(IamExplainResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_explain_with_all_params(self, client: Telnyx) -> None:
        iam = client.iam.explain(
            action="number_order.create",
            auth_method="oauth2",
            principal_id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            principal_type="service_account",
            ip="ip",
        )
        assert_matches_type(IamExplainResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_explain(self, client: Telnyx) -> None:
        response = client.iam.with_raw_response.explain(
            action="number_order.create",
            auth_method="oauth2",
            principal_id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            principal_type="service_account",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        iam = response.parse()
        assert_matches_type(IamExplainResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_explain(self, client: Telnyx) -> None:
        with client.iam.with_streaming_response.explain(
            action="number_order.create",
            auth_method="oauth2",
            principal_id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            principal_type="service_account",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            iam = response.parse()
            assert_matches_type(IamExplainResponse, iam, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_access_logs(self, client: Telnyx) -> None:
        iam = client.iam.retrieve_access_logs()
        assert_matches_type(IamRetrieveAccessLogsResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_access_logs_with_all_params(self, client: Telnyx) -> None:
        iam = client.iam.retrieve_access_logs(
            end_time=parse_datetime("2019-12-27T18:11:19.117Z"),
            filter_action=["string"],
            filter_cred_id=["string"],
            filter_decision_reason=["string"],
            filter_decision="allow",
            filter_request_id=["string"],
            filter_role_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            filter_service_account_id=["string"],
            filter_user_id=["string"],
            page_after="page[after]",
            page_size=1,
            start_time=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(IamRetrieveAccessLogsResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_access_logs(self, client: Telnyx) -> None:
        response = client.iam.with_raw_response.retrieve_access_logs()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        iam = response.parse()
        assert_matches_type(IamRetrieveAccessLogsResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_access_logs(self, client: Telnyx) -> None:
        with client.iam.with_streaming_response.retrieve_access_logs() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            iam = response.parse()
            assert_matches_type(IamRetrieveAccessLogsResponse, iam, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_simulate(self, client: Telnyx) -> None:
        iam = client.iam.simulate(
            principal_id="b1d7e2c4-9a3f-4e58-8c61-0f2a7d5e9b13",
            principal_type="user",
            requests=[
                {
                    "action": "number_order.create",
                    "auth_method": "oauth2",
                },
                {
                    "action": "number.delete",
                    "auth_method": "oauth2",
                },
            ],
            with_role_ids=["8c4a9715-0246-4c6f-9eca-390e13bd8af0"],
        )
        assert_matches_type(IamSimulateResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_simulate(self, client: Telnyx) -> None:
        response = client.iam.with_raw_response.simulate(
            principal_id="b1d7e2c4-9a3f-4e58-8c61-0f2a7d5e9b13",
            principal_type="user",
            requests=[
                {
                    "action": "number_order.create",
                    "auth_method": "oauth2",
                },
                {
                    "action": "number.delete",
                    "auth_method": "oauth2",
                },
            ],
            with_role_ids=["8c4a9715-0246-4c6f-9eca-390e13bd8af0"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        iam = response.parse()
        assert_matches_type(IamSimulateResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_simulate(self, client: Telnyx) -> None:
        with client.iam.with_streaming_response.simulate(
            principal_id="b1d7e2c4-9a3f-4e58-8c61-0f2a7d5e9b13",
            principal_type="user",
            requests=[
                {
                    "action": "number_order.create",
                    "auth_method": "oauth2",
                },
                {
                    "action": "number.delete",
                    "auth_method": "oauth2",
                },
            ],
            with_role_ids=["8c4a9715-0246-4c6f-9eca-390e13bd8af0"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            iam = response.parse()
            assert_matches_type(IamSimulateResponse, iam, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncIam:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_explain(self, async_client: AsyncTelnyx) -> None:
        iam = await async_client.iam.explain(
            action="number_order.create",
            auth_method="oauth2",
            principal_id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            principal_type="service_account",
        )
        assert_matches_type(IamExplainResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_explain_with_all_params(self, async_client: AsyncTelnyx) -> None:
        iam = await async_client.iam.explain(
            action="number_order.create",
            auth_method="oauth2",
            principal_id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            principal_type="service_account",
            ip="ip",
        )
        assert_matches_type(IamExplainResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_explain(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.with_raw_response.explain(
            action="number_order.create",
            auth_method="oauth2",
            principal_id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            principal_type="service_account",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        iam = await response.parse()
        assert_matches_type(IamExplainResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_explain(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.with_streaming_response.explain(
            action="number_order.create",
            auth_method="oauth2",
            principal_id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            principal_type="service_account",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            iam = await response.parse()
            assert_matches_type(IamExplainResponse, iam, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_access_logs(self, async_client: AsyncTelnyx) -> None:
        iam = await async_client.iam.retrieve_access_logs()
        assert_matches_type(IamRetrieveAccessLogsResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_access_logs_with_all_params(self, async_client: AsyncTelnyx) -> None:
        iam = await async_client.iam.retrieve_access_logs(
            end_time=parse_datetime("2019-12-27T18:11:19.117Z"),
            filter_action=["string"],
            filter_cred_id=["string"],
            filter_decision_reason=["string"],
            filter_decision="allow",
            filter_request_id=["string"],
            filter_role_id=["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
            filter_service_account_id=["string"],
            filter_user_id=["string"],
            page_after="page[after]",
            page_size=1,
            start_time=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(IamRetrieveAccessLogsResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_access_logs(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.with_raw_response.retrieve_access_logs()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        iam = await response.parse()
        assert_matches_type(IamRetrieveAccessLogsResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_access_logs(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.with_streaming_response.retrieve_access_logs() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            iam = await response.parse()
            assert_matches_type(IamRetrieveAccessLogsResponse, iam, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_simulate(self, async_client: AsyncTelnyx) -> None:
        iam = await async_client.iam.simulate(
            principal_id="b1d7e2c4-9a3f-4e58-8c61-0f2a7d5e9b13",
            principal_type="user",
            requests=[
                {
                    "action": "number_order.create",
                    "auth_method": "oauth2",
                },
                {
                    "action": "number.delete",
                    "auth_method": "oauth2",
                },
            ],
            with_role_ids=["8c4a9715-0246-4c6f-9eca-390e13bd8af0"],
        )
        assert_matches_type(IamSimulateResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_simulate(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.with_raw_response.simulate(
            principal_id="b1d7e2c4-9a3f-4e58-8c61-0f2a7d5e9b13",
            principal_type="user",
            requests=[
                {
                    "action": "number_order.create",
                    "auth_method": "oauth2",
                },
                {
                    "action": "number.delete",
                    "auth_method": "oauth2",
                },
            ],
            with_role_ids=["8c4a9715-0246-4c6f-9eca-390e13bd8af0"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        iam = await response.parse()
        assert_matches_type(IamSimulateResponse, iam, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_simulate(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.with_streaming_response.simulate(
            principal_id="b1d7e2c4-9a3f-4e58-8c61-0f2a7d5e9b13",
            principal_type="user",
            requests=[
                {
                    "action": "number_order.create",
                    "auth_method": "oauth2",
                },
                {
                    "action": "number.delete",
                    "auth_method": "oauth2",
                },
            ],
            with_role_ids=["8c4a9715-0246-4c6f-9eca-390e13bd8af0"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            iam = await response.parse()
            assert_matches_type(IamSimulateResponse, iam, path=["response"])

        assert cast(Any, response.is_closed) is True
