# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from telnyx.types.agent_gateways import (
    AgentGatewayCaCertificate,
    AgentGatewayCaCertificateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCaCertificates:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        ca_certificate = client.agent_gateways.ca_certificates.create(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            certificate="-----BEGIN CERTIFICATE-----\nMIID...\n-----END CERTIFICATE-----\n",
            name="corp-ca",
        )
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.agent_gateways.ca_certificates.with_raw_response.create(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            certificate="-----BEGIN CERTIFICATE-----\nMIID...\n-----END CERTIFICATE-----\n",
            name="corp-ca",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ca_certificate = response.parse()
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.agent_gateways.ca_certificates.with_streaming_response.create(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            certificate="-----BEGIN CERTIFICATE-----\nMIID...\n-----END CERTIFICATE-----\n",
            name="corp-ca",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ca_certificate = response.parse()
            assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `instance_id` but received ''"):
            client.agent_gateways.ca_certificates.with_raw_response.create(
                instance_id="",
                certificate="-----BEGIN CERTIFICATE-----\nMIID...\n-----END CERTIFICATE-----\n",
                name="corp-ca",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Telnyx) -> None:
        ca_certificate = client.agent_gateways.ca_certificates.retrieve(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Telnyx) -> None:
        response = client.agent_gateways.ca_certificates.with_raw_response.retrieve(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ca_certificate = response.parse()
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Telnyx) -> None:
        with client.agent_gateways.ca_certificates.with_streaming_response.retrieve(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ca_certificate = response.parse()
            assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `instance_id` but received ''"):
            client.agent_gateways.ca_certificates.with_raw_response.retrieve(
                certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
                instance_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `certificate_id` but received ''"):
            client.agent_gateways.ca_certificates.with_raw_response.retrieve(
                certificate_id="",
                instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        ca_certificate = client.agent_gateways.ca_certificates.list(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )
        assert_matches_type(SyncDefaultFlatPagination[AgentGatewayCaCertificate], ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        ca_certificate = client.agent_gateways.ca_certificates.list(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            page_number=1,
            page_size=1,
        )
        assert_matches_type(SyncDefaultFlatPagination[AgentGatewayCaCertificate], ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.agent_gateways.ca_certificates.with_raw_response.list(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ca_certificate = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[AgentGatewayCaCertificate], ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.agent_gateways.ca_certificates.with_streaming_response.list(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ca_certificate = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[AgentGatewayCaCertificate], ca_certificate, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `instance_id` but received ''"):
            client.agent_gateways.ca_certificates.with_raw_response.list(
                instance_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        ca_certificate = client.agent_gateways.ca_certificates.delete(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.agent_gateways.ca_certificates.with_raw_response.delete(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ca_certificate = response.parse()
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.agent_gateways.ca_certificates.with_streaming_response.delete(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ca_certificate = response.parse()
            assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `instance_id` but received ''"):
            client.agent_gateways.ca_certificates.with_raw_response.delete(
                certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
                instance_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `certificate_id` but received ''"):
            client.agent_gateways.ca_certificates.with_raw_response.delete(
                certificate_id="",
                instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            )


class TestAsyncCaCertificates:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        ca_certificate = await async_client.agent_gateways.ca_certificates.create(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            certificate="-----BEGIN CERTIFICATE-----\nMIID...\n-----END CERTIFICATE-----\n",
            name="corp-ca",
        )
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_gateways.ca_certificates.with_raw_response.create(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            certificate="-----BEGIN CERTIFICATE-----\nMIID...\n-----END CERTIFICATE-----\n",
            name="corp-ca",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ca_certificate = await response.parse()
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_gateways.ca_certificates.with_streaming_response.create(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            certificate="-----BEGIN CERTIFICATE-----\nMIID...\n-----END CERTIFICATE-----\n",
            name="corp-ca",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ca_certificate = await response.parse()
            assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `instance_id` but received ''"):
            await async_client.agent_gateways.ca_certificates.with_raw_response.create(
                instance_id="",
                certificate="-----BEGIN CERTIFICATE-----\nMIID...\n-----END CERTIFICATE-----\n",
                name="corp-ca",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncTelnyx) -> None:
        ca_certificate = await async_client.agent_gateways.ca_certificates.retrieve(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_gateways.ca_certificates.with_raw_response.retrieve(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ca_certificate = await response.parse()
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_gateways.ca_certificates.with_streaming_response.retrieve(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ca_certificate = await response.parse()
            assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `instance_id` but received ''"):
            await async_client.agent_gateways.ca_certificates.with_raw_response.retrieve(
                certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
                instance_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `certificate_id` but received ''"):
            await async_client.agent_gateways.ca_certificates.with_raw_response.retrieve(
                certificate_id="",
                instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        ca_certificate = await async_client.agent_gateways.ca_certificates.list(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )
        assert_matches_type(AsyncDefaultFlatPagination[AgentGatewayCaCertificate], ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        ca_certificate = await async_client.agent_gateways.ca_certificates.list(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            page_number=1,
            page_size=1,
        )
        assert_matches_type(AsyncDefaultFlatPagination[AgentGatewayCaCertificate], ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_gateways.ca_certificates.with_raw_response.list(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ca_certificate = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[AgentGatewayCaCertificate], ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_gateways.ca_certificates.with_streaming_response.list(
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ca_certificate = await response.parse()
            assert_matches_type(
                AsyncDefaultFlatPagination[AgentGatewayCaCertificate], ca_certificate, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `instance_id` but received ''"):
            await async_client.agent_gateways.ca_certificates.with_raw_response.list(
                instance_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        ca_certificate = await async_client.agent_gateways.ca_certificates.delete(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.agent_gateways.ca_certificates.with_raw_response.delete(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        ca_certificate = await response.parse()
        assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.agent_gateways.ca_certificates.with_streaming_response.delete(
            certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
            instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            ca_certificate = await response.parse()
            assert_matches_type(AgentGatewayCaCertificateResponse, ca_certificate, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `instance_id` but received ''"):
            await async_client.agent_gateways.ca_certificates.with_raw_response.delete(
                certificate_id="57be77cf-dd91-4fe6-8465-7f9d92bfec59",
                instance_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `certificate_id` but received ''"):
            await async_client.agent_gateways.ca_certificates.with_raw_response.delete(
                certificate_id="",
                instance_id="4c11a359-ce65-4daf-b754-af9e2f321c20",
            )
