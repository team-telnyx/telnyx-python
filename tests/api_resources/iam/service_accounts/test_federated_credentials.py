# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from telnyx.types.iam.service_accounts import (
    IamServiceAccountFederatedCredential,
    IamServiceAccountFederatedCredentialResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestFederatedCredentials:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        federated_credential = client.iam.service_accounts.federated_credentials.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            params={
                "owner": "acme",
                "repository": "voice-ivr",
            },
            type="github",
        )
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        federated_credential = client.iam.service_accounts.federated_credentials.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            params={
                "owner": "acme",
                "repository": "voice-ivr",
                "ref": "refs/heads/main",
            },
            type="github",
        )
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.federated_credentials.with_raw_response.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            params={
                "owner": "acme",
                "repository": "voice-ivr",
            },
            type="github",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        federated_credential = response.parse()
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.iam.service_accounts.federated_credentials.with_streaming_response.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            params={
                "owner": "acme",
                "repository": "voice-ivr",
            },
            type="github",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            federated_credential = response.parse()
            assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.federated_credentials.with_raw_response.create(
                id="",
                params={
                    "owner": "acme",
                    "repository": "voice-ivr",
                },
                type="github",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        federated_credential = client.iam.service_accounts.federated_credentials.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(
            SyncDefaultFlatPagination[IamServiceAccountFederatedCredential], federated_credential, path=["response"]
        )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        federated_credential = client.iam.service_accounts.federated_credentials.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            page_number=1,
            page_size=1,
        )
        assert_matches_type(
            SyncDefaultFlatPagination[IamServiceAccountFederatedCredential], federated_credential, path=["response"]
        )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.federated_credentials.with_raw_response.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        federated_credential = response.parse()
        assert_matches_type(
            SyncDefaultFlatPagination[IamServiceAccountFederatedCredential], federated_credential, path=["response"]
        )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.iam.service_accounts.federated_credentials.with_streaming_response.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            federated_credential = response.parse()
            assert_matches_type(
                SyncDefaultFlatPagination[IamServiceAccountFederatedCredential], federated_credential, path=["response"]
            )

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.federated_credentials.with_raw_response.list(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        federated_credential = client.iam.service_accounts.federated_credentials.delete(
            credential_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.iam.service_accounts.federated_credentials.with_raw_response.delete(
            credential_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        federated_credential = response.parse()
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.iam.service_accounts.federated_credentials.with_streaming_response.delete(
            credential_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            federated_credential = response.parse()
            assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.iam.service_accounts.federated_credentials.with_raw_response.delete(
                credential_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `credential_id` but received ''"):
            client.iam.service_accounts.federated_credentials.with_raw_response.delete(
                credential_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )


class TestAsyncFederatedCredentials:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        federated_credential = await async_client.iam.service_accounts.federated_credentials.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            params={
                "owner": "acme",
                "repository": "voice-ivr",
            },
            type="github",
        )
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        federated_credential = await async_client.iam.service_accounts.federated_credentials.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            params={
                "owner": "acme",
                "repository": "voice-ivr",
                "ref": "refs/heads/main",
            },
            type="github",
        )
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.federated_credentials.with_raw_response.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            params={
                "owner": "acme",
                "repository": "voice-ivr",
            },
            type="github",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        federated_credential = await response.parse()
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.federated_credentials.with_streaming_response.create(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            params={
                "owner": "acme",
                "repository": "voice-ivr",
            },
            type="github",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            federated_credential = await response.parse()
            assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.federated_credentials.with_raw_response.create(
                id="",
                params={
                    "owner": "acme",
                    "repository": "voice-ivr",
                },
                type="github",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        federated_credential = await async_client.iam.service_accounts.federated_credentials.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(
            AsyncDefaultFlatPagination[IamServiceAccountFederatedCredential], federated_credential, path=["response"]
        )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        federated_credential = await async_client.iam.service_accounts.federated_credentials.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            page_number=1,
            page_size=1,
        )
        assert_matches_type(
            AsyncDefaultFlatPagination[IamServiceAccountFederatedCredential], federated_credential, path=["response"]
        )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.federated_credentials.with_raw_response.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        federated_credential = await response.parse()
        assert_matches_type(
            AsyncDefaultFlatPagination[IamServiceAccountFederatedCredential], federated_credential, path=["response"]
        )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.federated_credentials.with_streaming_response.list(
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            federated_credential = await response.parse()
            assert_matches_type(
                AsyncDefaultFlatPagination[IamServiceAccountFederatedCredential],
                federated_credential,
                path=["response"],
            )

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.federated_credentials.with_raw_response.list(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        federated_credential = await async_client.iam.service_accounts.federated_credentials.delete(
            credential_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.iam.service_accounts.federated_credentials.with_raw_response.delete(
            credential_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        federated_credential = await response.parse()
        assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.iam.service_accounts.federated_credentials.with_streaming_response.delete(
            credential_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            federated_credential = await response.parse()
            assert_matches_type(IamServiceAccountFederatedCredentialResponse, federated_credential, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.iam.service_accounts.federated_credentials.with_raw_response.delete(
                credential_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
                id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `credential_id` but received ''"):
            await async_client.iam.service_accounts.federated_credentials.with_raw_response.delete(
                credential_id="",
                id="e6cd1ff6-6e3a-4ff3-88d5-2234142c1df2",
            )
