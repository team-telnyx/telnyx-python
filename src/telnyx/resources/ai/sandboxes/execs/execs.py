# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from typing_extensions import Literal

import httpx

from .stdin import (
    StdinResource,
    AsyncStdinResource,
    StdinResourceWithRawResponse,
    AsyncStdinResourceWithRawResponse,
    StdinResourceWithStreamingResponse,
    AsyncStdinResourceWithStreamingResponse,
)
from ....._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ....._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from ....._compat import cached_property
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .....pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from ....._base_client import AsyncPaginator, make_request_options
from .....types.ai.sandboxes import exec_kill_params, exec_list_params, exec_create_params, exec_retrieve_params
from .....types.ai.sandboxes.exec import Exec
from .....types.ai.sandboxes.exec_status import ExecStatus
from .....types.ai.sandboxes.exec_resp_data import ExecRespData

__all__ = ["ExecsResource", "AsyncExecsResource"]


class ExecsResource(SyncAPIResource):
    """Run commands in a running sandbox."""

    @cached_property
    def stdin(self) -> StdinResource:
        """Run commands in a running sandbox."""
        return StdinResource(self._client)

    @cached_property
    def with_raw_response(self) -> ExecsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return ExecsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ExecsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return ExecsResourceWithStreamingResponse(self)

    def create(
        self,
        sandbox_id: str,
        *,
        command: SequenceNotStr[str],
        env: Dict[str, str] | Omit = omit,
        api_timeout: Optional[int] | Omit = omit,
        workdir: Optional[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExecRespData:
        """
        Starts a command inside a running sandbox and returns the exec at once:
        `running`, or `exited` with its `exit_code` if it already finished. It doesn't
        wait for the command or stream its output: attach to the exec's WebSocket for
        its output and stdin, or wait for the exit code with
        `GET /ai/sandboxes/{sandbox_id}/execs/{exec_id}?wait=…`.

        If the sandbox can't confirm the start within a few seconds (it may still be
        starting up), the exec comes back `starting`, and the start completes in the
        background: follow it with `GET /ai/sandboxes/{sandbox_id}/execs/{exec_id}`. A
        start that can't be confirmed within 5 minutes ends `failed` with reason
        `agent_unavailable`.

        The process keeps running when you disconnect. It uses the sandbox's working
        directory and environment unless you override them.

        Send an `Idempotency-Key`: a retry with the same key returns the same exec
        instead of starting the command twice, and completes a start that was still
        `starting`.

        Args:
          command: Argv to run, e.g. `["python", "train.py"]`: at most 4096 arguments, each at most
              131071 bytes in UTF-8, at most 1 MiB in total, with no NUL byte (else
              `invalid_command`).

          env: Extra environment variables on top of the sandbox's environment. Same rules as
              on create: POSIX names, no `TELNYX_SANDBOX_` prefix, size limits (else
              `invalid_env`).

          api_timeout: Stop the process after this many seconds (status `terminated`, reason
              `timeout`). Default: no limit. At most 2147483647 (about 68 years); it never
              outlives the sandbox.

          workdir: Absolute working directory (else `invalid_workdir`). Defaults to the sandbox's
              working directory.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            path_template("/ai/sandboxes/{sandbox_id}/execs", sandbox_id=sandbox_id),
            body=maybe_transform(
                {
                    "command": command,
                    "env": env,
                    "api_timeout": api_timeout,
                    "workdir": workdir,
                },
                exec_create_params.ExecCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExecRespData,
        )

    def retrieve(
        self,
        exec_id: str,
        *,
        sandbox_id: str,
        wait: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExecRespData:
        """Returns the exec: `status`, `exit_code` and `reason`.

        With `wait`, it's a
        long-poll: it returns as soon as the exec has ended, or after at most 10 s,
        always with `200`; call again until `status` is `exited`, `failed` or
        `terminated`. If the sandbox can't answer, you get the last known state.

        Args:
          wait: Seconds to wait for the exec to end. `0` (default) returns at once; the server
              waits at most 10 s and clamps larger values.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not exec_id:
            raise ValueError(f"Expected a non-empty value for `exec_id` but received {exec_id!r}")
        return self._get(
            path_template("/ai/sandboxes/{sandbox_id}/execs/{exec_id}", sandbox_id=sandbox_id, exec_id=exec_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"wait": wait}, exec_retrieve_params.ExecRetrieveParams),
            ),
            cast_to=ExecRespData,
        )

    def list(
        self,
        sandbox_id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        status: List[ExecStatus] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[Exec]:
        """Lists the sandbox's execs, newest first, optionally filtered by `status`.

        Works
        on terminated sandboxes too, while they're readable. A status here may lag the
        process by up to about 15 s; `GET /ai/sandboxes/{sandbox_id}/execs/{exec_id}`
        asks the sandbox.

        Args:
          page_number: Page number (1-based).

          page_size: Number of items per page (max 100).

          status: One or more statuses (repeat the parameter).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return self._get_api_list(
            path_template("/ai/sandboxes/{sandbox_id}/execs", sandbox_id=sandbox_id),
            page=SyncDefaultFlatPagination[Exec],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                        "status": status,
                    },
                    exec_list_params.ExecListParams,
                ),
            ),
            model=Exec,
        )

    def kill(
        self,
        exec_id: str,
        *,
        sandbox_id: str,
        signal: Literal["SIGTERM", "SIGKILL", "SIGINT", "SIGHUP", "SIGQUIT", "SIGUSR1", "SIGUSR2"] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExecRespData:
        """Sends a signal to the exec's process group (default `SIGKILL`).

        It's
        asynchronous: the response shows the exec as it is right after; with `SIGKILL`
        it ends shortly after with `status` `exited` and `exit_code` 137 (128 + the
        signal number). Signalling an exec that already ended changes nothing.

        An exec still `starting` can only be cancelled: `SIGKILL` makes sure the command
        never runs (it ends `failed` with reason `cancelled`); another signal gets
        `exec_not_started`. Retry once it's `running`.

        With an `Idempotency-Key`, a retry replays the first answer. Two overlapping
        requests with the same key may both deliver the signal.

        Args:
          signal: Default `SIGKILL`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not exec_id:
            raise ValueError(f"Expected a non-empty value for `exec_id` but received {exec_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            path_template("/ai/sandboxes/{sandbox_id}/execs/{exec_id}/kill", sandbox_id=sandbox_id, exec_id=exec_id),
            body=maybe_transform({"signal": signal}, exec_kill_params.ExecKillParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExecRespData,
        )


class AsyncExecsResource(AsyncAPIResource):
    """Run commands in a running sandbox."""

    @cached_property
    def stdin(self) -> AsyncStdinResource:
        """Run commands in a running sandbox."""
        return AsyncStdinResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncExecsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncExecsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncExecsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncExecsResourceWithStreamingResponse(self)

    async def create(
        self,
        sandbox_id: str,
        *,
        command: SequenceNotStr[str],
        env: Dict[str, str] | Omit = omit,
        api_timeout: Optional[int] | Omit = omit,
        workdir: Optional[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExecRespData:
        """
        Starts a command inside a running sandbox and returns the exec at once:
        `running`, or `exited` with its `exit_code` if it already finished. It doesn't
        wait for the command or stream its output: attach to the exec's WebSocket for
        its output and stdin, or wait for the exit code with
        `GET /ai/sandboxes/{sandbox_id}/execs/{exec_id}?wait=…`.

        If the sandbox can't confirm the start within a few seconds (it may still be
        starting up), the exec comes back `starting`, and the start completes in the
        background: follow it with `GET /ai/sandboxes/{sandbox_id}/execs/{exec_id}`. A
        start that can't be confirmed within 5 minutes ends `failed` with reason
        `agent_unavailable`.

        The process keeps running when you disconnect. It uses the sandbox's working
        directory and environment unless you override them.

        Send an `Idempotency-Key`: a retry with the same key returns the same exec
        instead of starting the command twice, and completes a start that was still
        `starting`.

        Args:
          command: Argv to run, e.g. `["python", "train.py"]`: at most 4096 arguments, each at most
              131071 bytes in UTF-8, at most 1 MiB in total, with no NUL byte (else
              `invalid_command`).

          env: Extra environment variables on top of the sandbox's environment. Same rules as
              on create: POSIX names, no `TELNYX_SANDBOX_` prefix, size limits (else
              `invalid_env`).

          api_timeout: Stop the process after this many seconds (status `terminated`, reason
              `timeout`). Default: no limit. At most 2147483647 (about 68 years); it never
              outlives the sandbox.

          workdir: Absolute working directory (else `invalid_workdir`). Defaults to the sandbox's
              working directory.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            path_template("/ai/sandboxes/{sandbox_id}/execs", sandbox_id=sandbox_id),
            body=await async_maybe_transform(
                {
                    "command": command,
                    "env": env,
                    "api_timeout": api_timeout,
                    "workdir": workdir,
                },
                exec_create_params.ExecCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExecRespData,
        )

    async def retrieve(
        self,
        exec_id: str,
        *,
        sandbox_id: str,
        wait: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExecRespData:
        """Returns the exec: `status`, `exit_code` and `reason`.

        With `wait`, it's a
        long-poll: it returns as soon as the exec has ended, or after at most 10 s,
        always with `200`; call again until `status` is `exited`, `failed` or
        `terminated`. If the sandbox can't answer, you get the last known state.

        Args:
          wait: Seconds to wait for the exec to end. `0` (default) returns at once; the server
              waits at most 10 s and clamps larger values.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not exec_id:
            raise ValueError(f"Expected a non-empty value for `exec_id` but received {exec_id!r}")
        return await self._get(
            path_template("/ai/sandboxes/{sandbox_id}/execs/{exec_id}", sandbox_id=sandbox_id, exec_id=exec_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"wait": wait}, exec_retrieve_params.ExecRetrieveParams),
            ),
            cast_to=ExecRespData,
        )

    def list(
        self,
        sandbox_id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        status: List[ExecStatus] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Exec, AsyncDefaultFlatPagination[Exec]]:
        """Lists the sandbox's execs, newest first, optionally filtered by `status`.

        Works
        on terminated sandboxes too, while they're readable. A status here may lag the
        process by up to about 15 s; `GET /ai/sandboxes/{sandbox_id}/execs/{exec_id}`
        asks the sandbox.

        Args:
          page_number: Page number (1-based).

          page_size: Number of items per page (max 100).

          status: One or more statuses (repeat the parameter).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        return self._get_api_list(
            path_template("/ai/sandboxes/{sandbox_id}/execs", sandbox_id=sandbox_id),
            page=AsyncDefaultFlatPagination[Exec],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                        "status": status,
                    },
                    exec_list_params.ExecListParams,
                ),
            ),
            model=Exec,
        )

    async def kill(
        self,
        exec_id: str,
        *,
        sandbox_id: str,
        signal: Literal["SIGTERM", "SIGKILL", "SIGINT", "SIGHUP", "SIGQUIT", "SIGUSR1", "SIGUSR2"] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExecRespData:
        """Sends a signal to the exec's process group (default `SIGKILL`).

        It's
        asynchronous: the response shows the exec as it is right after; with `SIGKILL`
        it ends shortly after with `status` `exited` and `exit_code` 137 (128 + the
        signal number). Signalling an exec that already ended changes nothing.

        An exec still `starting` can only be cancelled: `SIGKILL` makes sure the command
        never runs (it ends `failed` with reason `cancelled`); another signal gets
        `exec_not_started`. Retry once it's `running`.

        With an `Idempotency-Key`, a retry replays the first answer. Two overlapping
        requests with the same key may both deliver the signal.

        Args:
          signal: Default `SIGKILL`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not sandbox_id:
            raise ValueError(f"Expected a non-empty value for `sandbox_id` but received {sandbox_id!r}")
        if not exec_id:
            raise ValueError(f"Expected a non-empty value for `exec_id` but received {exec_id!r}")
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            path_template("/ai/sandboxes/{sandbox_id}/execs/{exec_id}/kill", sandbox_id=sandbox_id, exec_id=exec_id),
            body=await async_maybe_transform({"signal": signal}, exec_kill_params.ExecKillParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExecRespData,
        )


class ExecsResourceWithRawResponse:
    def __init__(self, execs: ExecsResource) -> None:
        self._execs = execs

        self.create = to_raw_response_wrapper(
            execs.create,
        )
        self.retrieve = to_raw_response_wrapper(
            execs.retrieve,
        )
        self.list = to_raw_response_wrapper(
            execs.list,
        )
        self.kill = to_raw_response_wrapper(
            execs.kill,
        )

    @cached_property
    def stdin(self) -> StdinResourceWithRawResponse:
        """Run commands in a running sandbox."""
        return StdinResourceWithRawResponse(self._execs.stdin)


class AsyncExecsResourceWithRawResponse:
    def __init__(self, execs: AsyncExecsResource) -> None:
        self._execs = execs

        self.create = async_to_raw_response_wrapper(
            execs.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            execs.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            execs.list,
        )
        self.kill = async_to_raw_response_wrapper(
            execs.kill,
        )

    @cached_property
    def stdin(self) -> AsyncStdinResourceWithRawResponse:
        """Run commands in a running sandbox."""
        return AsyncStdinResourceWithRawResponse(self._execs.stdin)


class ExecsResourceWithStreamingResponse:
    def __init__(self, execs: ExecsResource) -> None:
        self._execs = execs

        self.create = to_streamed_response_wrapper(
            execs.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            execs.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            execs.list,
        )
        self.kill = to_streamed_response_wrapper(
            execs.kill,
        )

    @cached_property
    def stdin(self) -> StdinResourceWithStreamingResponse:
        """Run commands in a running sandbox."""
        return StdinResourceWithStreamingResponse(self._execs.stdin)


class AsyncExecsResourceWithStreamingResponse:
    def __init__(self, execs: AsyncExecsResource) -> None:
        self._execs = execs

        self.create = async_to_streamed_response_wrapper(
            execs.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            execs.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            execs.list,
        )
        self.kill = async_to_streamed_response_wrapper(
            execs.kill,
        )

    @cached_property
    def stdin(self) -> AsyncStdinResourceWithStreamingResponse:
        """Run commands in a running sandbox."""
        return AsyncStdinResourceWithStreamingResponse(self._execs.stdin)
