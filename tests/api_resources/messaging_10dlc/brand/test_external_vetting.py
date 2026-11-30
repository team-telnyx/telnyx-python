# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types.messaging_10dlc.brand import (
    ExternalVetting10dlc,
    ExternalVettingListResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestExternalVetting:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        external_vetting = client.messaging_10dlc.brand.external_vetting.list(
            brand_id="brandId",
        )
        assert_matches_type(ExternalVettingListResponse, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        external_vetting = client.messaging_10dlc.brand.external_vetting.list(
            brand_id="brandId",
            vetting_status=["PENDING"],
        )
        assert_matches_type(ExternalVettingListResponse, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.messaging_10dlc.brand.external_vetting.with_raw_response.list(
            brand_id="brandId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        external_vetting = response.parse()
        assert_matches_type(ExternalVettingListResponse, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.messaging_10dlc.brand.external_vetting.with_streaming_response.list(
            brand_id="brandId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            external_vetting = response.parse()
            assert_matches_type(ExternalVettingListResponse, external_vetting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brand_id` but received ''"):
            client.messaging_10dlc.brand.external_vetting.with_raw_response.list(
                brand_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_imports(self, client: Telnyx) -> None:
        external_vetting = client.messaging_10dlc.brand.external_vetting.imports(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_id="Vettingid",
        )
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_imports_with_all_params(self, client: Telnyx) -> None:
        external_vetting = client.messaging_10dlc.brand.external_vetting.imports(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_id="Vettingid",
            vetting_token="Vettingtoken",
        )
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_imports(self, client: Telnyx) -> None:
        response = client.messaging_10dlc.brand.external_vetting.with_raw_response.imports(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_id="Vettingid",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        external_vetting = response.parse()
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_imports(self, client: Telnyx) -> None:
        with client.messaging_10dlc.brand.external_vetting.with_streaming_response.imports(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_id="Vettingid",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            external_vetting = response.parse()
            assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_imports(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brand_id` but received ''"):
            client.messaging_10dlc.brand.external_vetting.with_raw_response.imports(
                brand_id="",
                evp_id="Evpid",
                vetting_id="Vettingid",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_order(self, client: Telnyx) -> None:
        external_vetting = client.messaging_10dlc.brand.external_vetting.order(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_class="Vettingclass",
        )
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_order(self, client: Telnyx) -> None:
        response = client.messaging_10dlc.brand.external_vetting.with_raw_response.order(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_class="Vettingclass",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        external_vetting = response.parse()
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_order(self, client: Telnyx) -> None:
        with client.messaging_10dlc.brand.external_vetting.with_streaming_response.order(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_class="Vettingclass",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            external_vetting = response.parse()
            assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_order(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brand_id` but received ''"):
            client.messaging_10dlc.brand.external_vetting.with_raw_response.order(
                brand_id="",
                evp_id="Evpid",
                vetting_class="Vettingclass",
            )


class TestAsyncExternalVetting:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        external_vetting = await async_client.messaging_10dlc.brand.external_vetting.list(
            brand_id="brandId",
        )
        assert_matches_type(ExternalVettingListResponse, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        external_vetting = await async_client.messaging_10dlc.brand.external_vetting.list(
            brand_id="brandId",
            vetting_status=["PENDING"],
        )
        assert_matches_type(ExternalVettingListResponse, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.messaging_10dlc.brand.external_vetting.with_raw_response.list(
            brand_id="brandId",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        external_vetting = await response.parse()
        assert_matches_type(ExternalVettingListResponse, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.messaging_10dlc.brand.external_vetting.with_streaming_response.list(
            brand_id="brandId",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            external_vetting = await response.parse()
            assert_matches_type(ExternalVettingListResponse, external_vetting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brand_id` but received ''"):
            await async_client.messaging_10dlc.brand.external_vetting.with_raw_response.list(
                brand_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_imports(self, async_client: AsyncTelnyx) -> None:
        external_vetting = await async_client.messaging_10dlc.brand.external_vetting.imports(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_id="Vettingid",
        )
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_imports_with_all_params(self, async_client: AsyncTelnyx) -> None:
        external_vetting = await async_client.messaging_10dlc.brand.external_vetting.imports(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_id="Vettingid",
            vetting_token="Vettingtoken",
        )
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_imports(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.messaging_10dlc.brand.external_vetting.with_raw_response.imports(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_id="Vettingid",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        external_vetting = await response.parse()
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_imports(self, async_client: AsyncTelnyx) -> None:
        async with async_client.messaging_10dlc.brand.external_vetting.with_streaming_response.imports(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_id="Vettingid",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            external_vetting = await response.parse()
            assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_imports(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brand_id` but received ''"):
            await async_client.messaging_10dlc.brand.external_vetting.with_raw_response.imports(
                brand_id="",
                evp_id="Evpid",
                vetting_id="Vettingid",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_order(self, async_client: AsyncTelnyx) -> None:
        external_vetting = await async_client.messaging_10dlc.brand.external_vetting.order(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_class="Vettingclass",
        )
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_order(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.messaging_10dlc.brand.external_vetting.with_raw_response.order(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_class="Vettingclass",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        external_vetting = await response.parse()
        assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_order(self, async_client: AsyncTelnyx) -> None:
        async with async_client.messaging_10dlc.brand.external_vetting.with_streaming_response.order(
            brand_id="brandId",
            evp_id="Evpid",
            vetting_class="Vettingclass",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            external_vetting = await response.parse()
            assert_matches_type(ExternalVetting10dlc, external_vetting, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_order(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `brand_id` but received ''"):
            await async_client.messaging_10dlc.brand.external_vetting.with_raw_response.order(
                brand_id="",
                evp_id="Evpid",
                vetting_class="Vettingclass",
            )
