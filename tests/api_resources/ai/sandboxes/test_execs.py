# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from telnyx.types.ai.sandboxes import (
    Exec,
    ExecRespData,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestExecs:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        exec = client.ai.sandboxes.execs.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            command=["python", "evaluate.py", "--split", "test"],
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        exec = client.ai.sandboxes.execs.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            command=["python", "evaluate.py", "--split", "test"],
            env={"LOG_LEVEL": "info"},
            api_timeout=3600,
            workdir="/app",
            idempotency_key="x",
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.execs.with_raw_response.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            command=["python", "evaluate.py", "--split", "test"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        exec = response.parse()
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.ai.sandboxes.execs.with_streaming_response.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            command=["python", "evaluate.py", "--split", "test"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            exec = response.parse()
            assert_matches_type(ExecRespData, exec, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.execs.with_raw_response.create(
                sandbox_id="",
                command=["python", "evaluate.py", "--split", "test"],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Telnyx) -> None:
        exec = client.ai.sandboxes.execs.retrieve(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Telnyx) -> None:
        exec = client.ai.sandboxes.execs.retrieve(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            wait=0,
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.execs.with_raw_response.retrieve(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        exec = response.parse()
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Telnyx) -> None:
        with client.ai.sandboxes.execs.with_streaming_response.retrieve(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            exec = response.parse()
            assert_matches_type(ExecRespData, exec, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.execs.with_raw_response.retrieve(
                exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `exec_id` but received ''"):
            client.ai.sandboxes.execs.with_raw_response.retrieve(
                exec_id="",
                sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        exec = client.ai.sandboxes.execs.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SyncDefaultFlatPagination[Exec], exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        exec = client.ai.sandboxes.execs.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            page_number=1,
            page_size=1,
            status=["starting"],
        )
        assert_matches_type(SyncDefaultFlatPagination[Exec], exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.execs.with_raw_response.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        exec = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[Exec], exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.ai.sandboxes.execs.with_streaming_response.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            exec = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[Exec], exec, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.execs.with_raw_response.list(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_kill(self, client: Telnyx) -> None:
        exec = client.ai.sandboxes.execs.kill(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_kill_with_all_params(self, client: Telnyx) -> None:
        exec = client.ai.sandboxes.execs.kill(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            signal="SIGTERM",
            idempotency_key="x",
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_kill(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.execs.with_raw_response.kill(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        exec = response.parse()
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_kill(self, client: Telnyx) -> None:
        with client.ai.sandboxes.execs.with_streaming_response.kill(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            exec = response.parse()
            assert_matches_type(ExecRespData, exec, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_kill(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.execs.with_raw_response.kill(
                exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `exec_id` but received ''"):
            client.ai.sandboxes.execs.with_raw_response.kill(
                exec_id="",
                sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            )


class TestAsyncExecs:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        exec = await async_client.ai.sandboxes.execs.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            command=["python", "evaluate.py", "--split", "test"],
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        exec = await async_client.ai.sandboxes.execs.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            command=["python", "evaluate.py", "--split", "test"],
            env={"LOG_LEVEL": "info"},
            api_timeout=3600,
            workdir="/app",
            idempotency_key="x",
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.execs.with_raw_response.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            command=["python", "evaluate.py", "--split", "test"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        exec = await response.parse()
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.execs.with_streaming_response.create(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            command=["python", "evaluate.py", "--split", "test"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            exec = await response.parse()
            assert_matches_type(ExecRespData, exec, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.execs.with_raw_response.create(
                sandbox_id="",
                command=["python", "evaluate.py", "--split", "test"],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncTelnyx) -> None:
        exec = await async_client.ai.sandboxes.execs.retrieve(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncTelnyx) -> None:
        exec = await async_client.ai.sandboxes.execs.retrieve(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            wait=0,
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.execs.with_raw_response.retrieve(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        exec = await response.parse()
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.execs.with_streaming_response.retrieve(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            exec = await response.parse()
            assert_matches_type(ExecRespData, exec, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.execs.with_raw_response.retrieve(
                exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `exec_id` but received ''"):
            await async_client.ai.sandboxes.execs.with_raw_response.retrieve(
                exec_id="",
                sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        exec = await async_client.ai.sandboxes.execs.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(AsyncDefaultFlatPagination[Exec], exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        exec = await async_client.ai.sandboxes.execs.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            page_number=1,
            page_size=1,
            status=["starting"],
        )
        assert_matches_type(AsyncDefaultFlatPagination[Exec], exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.execs.with_raw_response.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        exec = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[Exec], exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.execs.with_streaming_response.list(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            exec = await response.parse()
            assert_matches_type(AsyncDefaultFlatPagination[Exec], exec, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.execs.with_raw_response.list(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_kill(self, async_client: AsyncTelnyx) -> None:
        exec = await async_client.ai.sandboxes.execs.kill(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_kill_with_all_params(self, async_client: AsyncTelnyx) -> None:
        exec = await async_client.ai.sandboxes.execs.kill(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            signal="SIGTERM",
            idempotency_key="x",
        )
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_kill(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.execs.with_raw_response.kill(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        exec = await response.parse()
        assert_matches_type(ExecRespData, exec, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_kill(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.execs.with_streaming_response.kill(
            exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            exec = await response.parse()
            assert_matches_type(ExecRespData, exec, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_kill(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.execs.with_raw_response.kill(
                exec_id="exec-0192f1c9-3e2a-7b1d-8c4f-5a6b7c8d9e0f",
                sandbox_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `exec_id` but received ''"):
            await async_client.ai.sandboxes.execs.with_raw_response.kill(
                exec_id="",
                sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            )
