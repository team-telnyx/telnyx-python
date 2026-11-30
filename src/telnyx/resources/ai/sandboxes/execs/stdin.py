# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ....._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ....._utils import path_template, strip_not_given
from ....._compat import cached_property
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....._base_client import make_request_options
from .....types.ai.sandboxes.exec_resp_data import ExecRespData

__all__ = ["StdinResource", "AsyncStdinResource"]


class StdinResource(SyncAPIResource):
    """Run commands in a running sandbox."""

    @cached_property
    def with_raw_response(self) -> StdinResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return StdinResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> StdinResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return StdinResourceWithStreamingResponse(self)

    def close(
        self,
        exec_id: str,
        *,
        sandbox_id: str,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExecRespData:
        """
        Sends EOF to the exec's stdin, as the exec attach WebSocket's `stdin_eof`
        message does: the process sees it once the input already accepted has been
        written. Disconnecting never sends EOF; a process reading stdin keeps waiting
        until you call this. Closing it twice, or on an exec that ended, changes
        nothing.

        An exec still `starting` is started first. While your organization's sandboxes
        are disabled, that's refused with `sandboxes_disabled`.

        Args:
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
            path_template(
                "/ai/sandboxes/{sandbox_id}/execs/{exec_id}/stdin/close", sandbox_id=sandbox_id, exec_id=exec_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExecRespData,
        )


class AsyncStdinResource(AsyncAPIResource):
    """Run commands in a running sandbox."""

    @cached_property
    def with_raw_response(self) -> AsyncStdinResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncStdinResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncStdinResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncStdinResourceWithStreamingResponse(self)

    async def close(
        self,
        exec_id: str,
        *,
        sandbox_id: str,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ExecRespData:
        """
        Sends EOF to the exec's stdin, as the exec attach WebSocket's `stdin_eof`
        message does: the process sees it once the input already accepted has been
        written. Disconnecting never sends EOF; a process reading stdin keeps waiting
        until you call this. Closing it twice, or on an exec that ended, changes
        nothing.

        An exec still `starting` is started first. While your organization's sandboxes
        are disabled, that's refused with `sandboxes_disabled`.

        Args:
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
            path_template(
                "/ai/sandboxes/{sandbox_id}/execs/{exec_id}/stdin/close", sandbox_id=sandbox_id, exec_id=exec_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ExecRespData,
        )


class StdinResourceWithRawResponse:
    def __init__(self, stdin: StdinResource) -> None:
        self._stdin = stdin

        self.close = to_raw_response_wrapper(
            stdin.close,
        )


class AsyncStdinResourceWithRawResponse:
    def __init__(self, stdin: AsyncStdinResource) -> None:
        self._stdin = stdin

        self.close = async_to_raw_response_wrapper(
            stdin.close,
        )


class StdinResourceWithStreamingResponse:
    def __init__(self, stdin: StdinResource) -> None:
        self._stdin = stdin

        self.close = to_streamed_response_wrapper(
            stdin.close,
        )


class AsyncStdinResourceWithStreamingResponse:
    def __init__(self, stdin: AsyncStdinResource) -> None:
        self._stdin = stdin

        self.close = async_to_streamed_response_wrapper(
            stdin.close,
        )
