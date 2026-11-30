# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types.ai import SandboxRespData

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestStdin:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_close(self, client: Telnyx) -> None:
        stdin = client.ai.sandboxes.stdin.close(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRespData, stdin, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_close_with_all_params(self, client: Telnyx) -> None:
        stdin = client.ai.sandboxes.stdin.close(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            idempotency_key="x",
        )
        assert_matches_type(SandboxRespData, stdin, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_close(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.stdin.with_raw_response.close(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stdin = response.parse()
        assert_matches_type(SandboxRespData, stdin, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_close(self, client: Telnyx) -> None:
        with client.ai.sandboxes.stdin.with_streaming_response.close(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stdin = response.parse()
            assert_matches_type(SandboxRespData, stdin, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_close(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.stdin.with_raw_response.close(
                sandbox_id="",
            )


class TestAsyncStdin:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_close(self, async_client: AsyncTelnyx) -> None:
        stdin = await async_client.ai.sandboxes.stdin.close(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRespData, stdin, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_close_with_all_params(self, async_client: AsyncTelnyx) -> None:
        stdin = await async_client.ai.sandboxes.stdin.close(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            idempotency_key="x",
        )
        assert_matches_type(SandboxRespData, stdin, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_close(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.stdin.with_raw_response.close(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stdin = await response.parse()
        assert_matches_type(SandboxRespData, stdin, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_close(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.stdin.with_streaming_response.close(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stdin = await response.parse()
            assert_matches_type(SandboxRespData, stdin, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_close(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.stdin.with_raw_response.close(
                sandbox_id="",
            )
