# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx._utils import parse_datetime
from telnyx.types.ai import (
    Sandbox,
    SandboxRespData,
    SandboxRetrieveLogsResponse,
    SandboxRetrieveMetricsResponse,
)
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSandboxes:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.create(
            gpu={
                "count": 8,
                "type": "B300",
            },
            image={"ref": "ghcr.io/acme/trainer:1.4"},
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.create(
            gpu={
                "count": 8,
                "type": "B300",
            },
            image={"ref": "ghcr.io/acme/trainer:1.4"},
            block_network=True,
            cidr_allowlist=["string"],
            command=["python", "train.py"],
            env={"EPOCHS": "3"},
            idle_timeout=1,
            log_bucket="36.9",
            name="train-run-42",
            queue_timeout=1800,
            readiness_probe={
                "tcp_port": 1,
                "exec": None,
            },
            secrets=["_1k__0"],
            tags={"project": "llm-ft"},
            api_timeout=36000,
            workdir="/app",
            idempotency_key="x",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.with_raw_response.create(
            gpu={
                "count": 8,
                "type": "B300",
            },
            image={"ref": "ghcr.io/acme/trainer:1.4"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.ai.sandboxes.with_streaming_response.create(
            gpu={
                "count": 8,
                "type": "B300",
            },
            image={"ref": "ghcr.io/acme/trainer:1.4"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.retrieve(
            "sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.with_raw_response.retrieve(
            "sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Telnyx) -> None:
        with client.ai.sandboxes.with_streaming_response.retrieve(
            "sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.update(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            tags={
                "project": "llm-ft",
                "stage": "eval",
            },
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.update(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            tags={
                "project": "llm-ft",
                "stage": "eval",
            },
            idempotency_key="x",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.with_raw_response.update(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            tags={
                "project": "llm-ft",
                "stage": "eval",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Telnyx) -> None:
        with client.ai.sandboxes.with_streaming_response.update(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            tags={
                "project": "llm-ft",
                "stage": "eval",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.with_raw_response.update(
                sandbox_id="",
                tags={
                    "project": "llm-ft",
                    "stage": "eval",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.list()
        assert_matches_type(SyncDefaultFlatPagination[Sandbox], sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.list(
            name="name",
            page_number=1,
            page_size=1,
            state=["queued"],
            tag={"foo": "string"},
        )
        assert_matches_type(SyncDefaultFlatPagination[Sandbox], sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[Sandbox], sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.ai.sandboxes.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[Sandbox], sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_logs(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.retrieve_logs(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRetrieveLogsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_logs_with_all_params(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.retrieve_logs(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            follow=True,
            page_after="page[after]",
            page_size=1,
            stream="stdout",
            last_event_id="Last-Event-ID",
        )
        assert_matches_type(SandboxRetrieveLogsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_logs(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.with_raw_response.retrieve_logs(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = response.parse()
        assert_matches_type(SandboxRetrieveLogsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_logs(self, client: Telnyx) -> None:
        with client.ai.sandboxes.with_streaming_response.retrieve_logs(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = response.parse()
            assert_matches_type(SandboxRetrieveLogsResponse, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_logs(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.with_raw_response.retrieve_logs(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_metrics(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.retrieve_metrics(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRetrieveMetricsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_metrics_with_all_params(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.retrieve_metrics(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            from_=parse_datetime("2019-12-27T18:11:19.117Z"),
            to=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(SandboxRetrieveMetricsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_metrics(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.with_raw_response.retrieve_metrics(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = response.parse()
        assert_matches_type(SandboxRetrieveMetricsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_metrics(self, client: Telnyx) -> None:
        with client.ai.sandboxes.with_streaming_response.retrieve_metrics(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = response.parse()
            assert_matches_type(SandboxRetrieveMetricsResponse, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_metrics(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.with_raw_response.retrieve_metrics(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_wait(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.retrieve_wait(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_wait_with_all_params(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.retrieve_wait(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            api_timeout=0,
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_wait(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.with_raw_response.retrieve_wait(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_wait(self, client: Telnyx) -> None:
        with client.ai.sandboxes.with_streaming_response.retrieve_wait(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_wait(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.with_raw_response.retrieve_wait(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_terminate(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.terminate(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_terminate_with_all_params(self, client: Telnyx) -> None:
        sandbox = client.ai.sandboxes.terminate(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            idempotency_key="x",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_terminate(self, client: Telnyx) -> None:
        response = client.ai.sandboxes.with_raw_response.terminate(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_terminate(self, client: Telnyx) -> None:
        with client.ai.sandboxes.with_streaming_response.terminate(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_terminate(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            client.ai.sandboxes.with_raw_response.terminate(
                sandbox_id="",
            )


class TestAsyncSandboxes:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.create(
            gpu={
                "count": 8,
                "type": "B300",
            },
            image={"ref": "ghcr.io/acme/trainer:1.4"},
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.create(
            gpu={
                "count": 8,
                "type": "B300",
            },
            image={"ref": "ghcr.io/acme/trainer:1.4"},
            block_network=True,
            cidr_allowlist=["string"],
            command=["python", "train.py"],
            env={"EPOCHS": "3"},
            idle_timeout=1,
            log_bucket="36.9",
            name="train-run-42",
            queue_timeout=1800,
            readiness_probe={
                "tcp_port": 1,
                "exec": None,
            },
            secrets=["_1k__0"],
            tags={"project": "llm-ft"},
            api_timeout=36000,
            workdir="/app",
            idempotency_key="x",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.with_raw_response.create(
            gpu={
                "count": 8,
                "type": "B300",
            },
            image={"ref": "ghcr.io/acme/trainer:1.4"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = await response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.with_streaming_response.create(
            gpu={
                "count": 8,
                "type": "B300",
            },
            image={"ref": "ghcr.io/acme/trainer:1.4"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = await response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.retrieve(
            "sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.with_raw_response.retrieve(
            "sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = await response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.with_streaming_response.retrieve(
            "sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = await response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.update(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            tags={
                "project": "llm-ft",
                "stage": "eval",
            },
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.update(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            tags={
                "project": "llm-ft",
                "stage": "eval",
            },
            idempotency_key="x",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.with_raw_response.update(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            tags={
                "project": "llm-ft",
                "stage": "eval",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = await response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.with_streaming_response.update(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            tags={
                "project": "llm-ft",
                "stage": "eval",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = await response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.with_raw_response.update(
                sandbox_id="",
                tags={
                    "project": "llm-ft",
                    "stage": "eval",
                },
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.list()
        assert_matches_type(AsyncDefaultFlatPagination[Sandbox], sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.list(
            name="name",
            page_number=1,
            page_size=1,
            state=["queued"],
            tag={"foo": "string"},
        )
        assert_matches_type(AsyncDefaultFlatPagination[Sandbox], sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[Sandbox], sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = await response.parse()
            assert_matches_type(AsyncDefaultFlatPagination[Sandbox], sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_logs(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.retrieve_logs(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRetrieveLogsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_logs_with_all_params(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.retrieve_logs(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            follow=True,
            page_after="page[after]",
            page_size=1,
            stream="stdout",
            last_event_id="Last-Event-ID",
        )
        assert_matches_type(SandboxRetrieveLogsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_logs(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.with_raw_response.retrieve_logs(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = await response.parse()
        assert_matches_type(SandboxRetrieveLogsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_logs(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.with_streaming_response.retrieve_logs(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = await response.parse()
            assert_matches_type(SandboxRetrieveLogsResponse, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_logs(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.with_raw_response.retrieve_logs(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_metrics(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.retrieve_metrics(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRetrieveMetricsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_metrics_with_all_params(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.retrieve_metrics(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            from_=parse_datetime("2019-12-27T18:11:19.117Z"),
            to=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(SandboxRetrieveMetricsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_metrics(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.with_raw_response.retrieve_metrics(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = await response.parse()
        assert_matches_type(SandboxRetrieveMetricsResponse, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_metrics(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.with_streaming_response.retrieve_metrics(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = await response.parse()
            assert_matches_type(SandboxRetrieveMetricsResponse, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_metrics(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.with_raw_response.retrieve_metrics(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_wait(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.retrieve_wait(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_wait_with_all_params(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.retrieve_wait(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            api_timeout=0,
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_wait(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.with_raw_response.retrieve_wait(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = await response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_wait(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.with_streaming_response.retrieve_wait(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = await response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_wait(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.with_raw_response.retrieve_wait(
                sandbox_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_terminate(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.terminate(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_terminate_with_all_params(self, async_client: AsyncTelnyx) -> None:
        sandbox = await async_client.ai.sandboxes.terminate(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
            idempotency_key="x",
        )
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_terminate(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.ai.sandboxes.with_raw_response.terminate(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        sandbox = await response.parse()
        assert_matches_type(SandboxRespData, sandbox, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_terminate(self, async_client: AsyncTelnyx) -> None:
        async with async_client.ai.sandboxes.with_streaming_response.terminate(
            sandbox_id="sb-0192f1c2-7a4b-7c3e-9d1e-2f3a4b5c6d7e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            sandbox = await response.parse()
            assert_matches_type(SandboxRespData, sandbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_terminate(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `sandbox_id` but received ''"):
            await async_client.ai.sandboxes.with_raw_response.terminate(
                sandbox_id="",
            )
