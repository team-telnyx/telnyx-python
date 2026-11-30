# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from telnyx.types.ai.sandboxes import (
    FileEntry,
    FileCreateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestFiles:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        file = client.ai.sandboxes.files.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            body=b"Example data",
            path="/",
        )
        assert_matches_type(FileCreateResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        file = client.ai.sandboxes.files.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            body=b"Example data",
            path="/",
            directory=True,
            idempotency_key="x",
        )
        assert_matches_type(FileCreateResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.files.with_raw_response.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            body=b"Example data",
            path="/",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert_matches_type(FileCreateResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.ai.sandboxes.files.with_streaming_response.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            body=b"Example data",
            path="/",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert_matches_type(FileCreateResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.files.with_raw_response.create(
                sandbox_id="",
                body=b"Example data",
                path="/",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        file = client.ai.sandboxes.files.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        )
        assert_matches_type(SyncDefaultFlatPagination[FileEntry], file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        file = client.ai.sandboxes.files.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
            list=True,
            page_number=1,
            page_size=1,
        )
        assert_matches_type(SyncDefaultFlatPagination[FileEntry], file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.files.with_raw_response.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[FileEntry], file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.ai.sandboxes.files.with_streaming_response.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[FileEntry], file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.files.with_raw_response.list(
                sandbox_id="",
                path="/",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_all(self, client: Telnyx) -> None:
        file = client.ai.sandboxes.files.delete_all(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        )
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_all_with_all_params(self, client: Telnyx) -> None:
        file = client.ai.sandboxes.files.delete_all(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
            recursive=True,
            idempotency_key="x",
        )
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete_all(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.files.with_raw_response.delete_all(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete_all(self, client: Telnyx) -> None:
        with client.ai.sandboxes.files.with_streaming_response.delete_all(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert file is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete_all(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.files.with_raw_response.delete_all(
                sandbox_id="",
                path="/",
            )


class TestAsyncFiles:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        file = await async_client.ai.sandboxes.files.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            body=b"Example data",
            path="/",
        )
        assert_matches_type(FileCreateResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        file = await async_client.ai.sandboxes.files.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            body=b"Example data",
            path="/",
            directory=True,
            idempotency_key="x",
        )
        assert_matches_type(FileCreateResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.files.with_raw_response.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            body=b"Example data",
            path="/",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert_matches_type(FileCreateResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.files.with_streaming_response.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            body=b"Example data",
            path="/",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert_matches_type(FileCreateResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.files.with_raw_response.create(
                sandbox_id="",
                body=b"Example data",
                path="/",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        file = await async_client.ai.sandboxes.files.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        )
        assert_matches_type(AsyncDefaultFlatPagination[FileEntry], file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        file = await async_client.ai.sandboxes.files.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
            list=True,
            page_number=1,
            page_size=1,
        )
        assert_matches_type(AsyncDefaultFlatPagination[FileEntry], file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.files.with_raw_response.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[FileEntry], file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.files.with_streaming_response.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert_matches_type(AsyncDefaultFlatPagination[FileEntry], file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.files.with_raw_response.list(
                sandbox_id="",
                path="/",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_all(self, async_client: AsyncTelnyx) -> None:
        file = await async_client.ai.sandboxes.files.delete_all(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        )
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_all_with_all_params(self, async_client: AsyncTelnyx) -> None:
        file = await async_client.ai.sandboxes.files.delete_all(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
            recursive=True,
            idempotency_key="x",
        )
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete_all(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.files.with_raw_response.delete_all(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete_all(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.files.with_streaming_response.delete_all(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            path="/",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert file is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete_all(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.files.with_raw_response.delete_all(
                sandbox_id="",
                path="/",
            )
