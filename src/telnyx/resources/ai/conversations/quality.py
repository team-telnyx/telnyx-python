# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from ...._base_client import AsyncPaginator, make_request_options
from ....types.ai.conversations import quality_list_params
from ....types.ai.conversations.conversation_quality import ConversationQuality
from ....types.ai.conversations.quality_get_response import QualityGetResponse

__all__ = ["QualityResource", "AsyncQualityResource"]


class QualityResource(SyncAPIResource):
    """Manage historical AI assistant conversations"""

    @cached_property
    def with_raw_response(self) -> QualityResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return QualityResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> QualityResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return QualityResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        assistant_id: str | Omit = omit,
        assistant_version_id: str | Omit = omit,
        ended_at_gte: Union[str, datetime] | Omit = omit,
        ended_at_lte: Union[str, datetime] | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[ConversationQuality]:
        """
        List per-call quality records of AI Assistant voice calls, newest call first,
        filtered by assistant, assistant version and the time the call ended. See
        [Call quality signals](https://developers.telnyx.com/docs/inference/ai-insights/call-quality)
        for definitions.

        Args:
          assistant_id: Only calls handled by this assistant.

          assistant_version_id: Only calls that ran this assistant version.

          ended_at_gte: Only calls that ended at or after this time (ISO 8601).

          ended_at_lte: Only calls that ended at or before this time (ISO 8601).

          page_number: Page number (1-based).

          page_size: Records per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/ai/conversations/quality",
            page=SyncDefaultFlatPagination[ConversationQuality],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "assistant_id": assistant_id,
                        "assistant_version_id": assistant_version_id,
                        "ended_at_gte": ended_at_gte,
                        "ended_at_lte": ended_at_lte,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    quality_list_params.QualityListParams,
                ),
            ),
            model=ConversationQuality,
        )

    def get(
        self,
        conversation_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> QualityGetResponse:
        """Retrieve the per-call quality record of an AI Assistant voice call.

        See
        [Call quality signals](https://developers.telnyx.com/docs/inference/ai-insights/call-quality)
        for definitions.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not conversation_id:
            raise ValueError(f"Expected a non-empty value for `conversation_id` but received {conversation_id!r}")
        return self._get(
            path_template("/ai/conversations/{conversation_id}/quality", conversation_id=conversation_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=QualityGetResponse,
        )


class AsyncQualityResource(AsyncAPIResource):
    """Manage historical AI assistant conversations"""

    @cached_property
    def with_raw_response(self) -> AsyncQualityResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncQualityResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncQualityResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncQualityResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        assistant_id: str | Omit = omit,
        assistant_version_id: str | Omit = omit,
        ended_at_gte: Union[str, datetime] | Omit = omit,
        ended_at_lte: Union[str, datetime] | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ConversationQuality, AsyncDefaultFlatPagination[ConversationQuality]]:
        """
        List per-call quality records of AI Assistant voice calls, newest call first,
        filtered by assistant, assistant version and the time the call ended. See
        [Call quality signals](https://developers.telnyx.com/docs/inference/ai-insights/call-quality)
        for definitions.

        Args:
          assistant_id: Only calls handled by this assistant.

          assistant_version_id: Only calls that ran this assistant version.

          ended_at_gte: Only calls that ended at or after this time (ISO 8601).

          ended_at_lte: Only calls that ended at or before this time (ISO 8601).

          page_number: Page number (1-based).

          page_size: Records per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/ai/conversations/quality",
            page=AsyncDefaultFlatPagination[ConversationQuality],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "assistant_id": assistant_id,
                        "assistant_version_id": assistant_version_id,
                        "ended_at_gte": ended_at_gte,
                        "ended_at_lte": ended_at_lte,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    quality_list_params.QualityListParams,
                ),
            ),
            model=ConversationQuality,
        )

    async def get(
        self,
        conversation_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> QualityGetResponse:
        """Retrieve the per-call quality record of an AI Assistant voice call.

        See
        [Call quality signals](https://developers.telnyx.com/docs/inference/ai-insights/call-quality)
        for definitions.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not conversation_id:
            raise ValueError(f"Expected a non-empty value for `conversation_id` but received {conversation_id!r}")
        return await self._get(
            path_template("/ai/conversations/{conversation_id}/quality", conversation_id=conversation_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=QualityGetResponse,
        )


class QualityResourceWithRawResponse:
    def __init__(self, quality: QualityResource) -> None:
        self._quality = quality

        self.list = to_raw_response_wrapper(
            quality.list,
        )
        self.get = to_raw_response_wrapper(
            quality.get,
        )


class AsyncQualityResourceWithRawResponse:
    def __init__(self, quality: AsyncQualityResource) -> None:
        self._quality = quality

        self.list = async_to_raw_response_wrapper(
            quality.list,
        )
        self.get = async_to_raw_response_wrapper(
            quality.get,
        )


class QualityResourceWithStreamingResponse:
    def __init__(self, quality: QualityResource) -> None:
        self._quality = quality

        self.list = to_streamed_response_wrapper(
            quality.list,
        )
        self.get = to_streamed_response_wrapper(
            quality.get,
        )


class AsyncQualityResourceWithStreamingResponse:
    def __init__(self, quality: AsyncQualityResource) -> None:
        self._quality = quality

        self.list = async_to_streamed_response_wrapper(
            quality.list,
        )
        self.get = async_to_streamed_response_wrapper(
            quality.get,
        )
