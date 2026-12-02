# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ...._types import Body, Query, Headers, NoneType, NotGiven, not_given
from ...._compat import cached_property
from .statements import (
    StatementsResource,
    AsyncStatementsResource,
    StatementsResourceWithRawResponse,
    AsyncStatementsResourceWithRawResponse,
    StatementsResourceWithStreamingResponse,
    AsyncStatementsResourceWithStreamingResponse,
)
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options

__all__ = ["GuardrailResource", "AsyncGuardrailResource"]


class GuardrailResource(SyncAPIResource):
    """
    Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
    """

    @cached_property
    def statements(self) -> StatementsResource:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return StatementsResource(self._client)

    @cached_property
    def with_raw_response(self) -> GuardrailResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return GuardrailResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GuardrailResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return GuardrailResourceWithStreamingResponse(self)

    def delete_all(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes every statement of the organization's guardrail, so the organization has
        no guardrail.

        Its action is `iam_guardrail.update`.
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            "/iam/guardrail",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncGuardrailResource(AsyncAPIResource):
    """
    Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
    """

    @cached_property
    def statements(self) -> AsyncStatementsResource:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return AsyncStatementsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncGuardrailResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncGuardrailResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGuardrailResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncGuardrailResourceWithStreamingResponse(self)

    async def delete_all(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Deletes every statement of the organization's guardrail, so the organization has
        no guardrail.

        Its action is `iam_guardrail.update`.
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            "/iam/guardrail",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class GuardrailResourceWithRawResponse:
    def __init__(self, guardrail: GuardrailResource) -> None:
        self._guardrail = guardrail

        self.delete_all = to_raw_response_wrapper(
            guardrail.delete_all,
        )

    @cached_property
    def statements(self) -> StatementsResourceWithRawResponse:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return StatementsResourceWithRawResponse(self._guardrail.statements)


class AsyncGuardrailResourceWithRawResponse:
    def __init__(self, guardrail: AsyncGuardrailResource) -> None:
        self._guardrail = guardrail

        self.delete_all = async_to_raw_response_wrapper(
            guardrail.delete_all,
        )

    @cached_property
    def statements(self) -> AsyncStatementsResourceWithRawResponse:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return AsyncStatementsResourceWithRawResponse(self._guardrail.statements)


class GuardrailResourceWithStreamingResponse:
    def __init__(self, guardrail: GuardrailResource) -> None:
        self._guardrail = guardrail

        self.delete_all = to_streamed_response_wrapper(
            guardrail.delete_all,
        )

    @cached_property
    def statements(self) -> StatementsResourceWithStreamingResponse:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return StatementsResourceWithStreamingResponse(self._guardrail.statements)


class AsyncGuardrailResourceWithStreamingResponse:
    def __init__(self, guardrail: AsyncGuardrailResource) -> None:
        self._guardrail = guardrail

        self.delete_all = async_to_streamed_response_wrapper(
            guardrail.delete_all,
        )

    @cached_property
    def statements(self) -> AsyncStatementsResourceWithStreamingResponse:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return AsyncStatementsResourceWithStreamingResponse(self._guardrail.statements)
