# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal

import httpx

from .scopes import (
    ScopesResource,
    AsyncScopesResource,
    ScopesResourceWithRawResponse,
    AsyncScopesResourceWithRawResponse,
    ScopesResourceWithStreamingResponse,
    AsyncScopesResourceWithStreamingResponse,
)
from .actions import (
    ActionsResource,
    AsyncActionsResource,
    ActionsResourceWithRawResponse,
    AsyncActionsResourceWithRawResponse,
    ActionsResourceWithStreamingResponse,
    AsyncActionsResourceWithStreamingResponse,
)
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
from ....types.iam import api_key_list_params
from ....pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from ...._base_client import AsyncPaginator, make_request_options
from ....types.iam.iam_api_key import IamAPIKey
from ....types.iam.iam_api_key_response import IamAPIKeyResponse

__all__ = ["APIKeysResource", "AsyncAPIKeysResource"]


class APIKeysResource(SyncAPIResource):
    """The API keys of every user of the organization, the owner's included."""

    @cached_property
    def actions(self) -> ActionsResource:
        """The API keys of every user of the organization, the owner's included."""
        return ActionsResource(self._client)

    @cached_property
    def scopes(self) -> ScopesResource:
        """Statements on one API key that narrow what it may do."""
        return ScopesResource(self._client)

    @cached_property
    def with_raw_response(self) -> APIKeysResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return APIKeysResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> APIKeysResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return APIKeysResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        filter_status: List[Literal["active", "inactive"]] | Omit = omit,
        filter_status_ne: Literal["active", "inactive"] | Omit = omit,
        filter_user_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[IamAPIKey]:
        """
        Lists the API keys of every user of the organization, the owner's included,
        newest first, with each key's user, status, and when it was last used. Deleted
        keys and the keys of blocked users are not listed. API keys are created in
        Mission Control Portal or at `POST /v2/api_keys`, and a key's value is never
        returned here.

        Its action is `organization_api_keys.read`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          filter_status: Keeps the keys with these statuses. One value, or several separated by commas.

          filter_status_ne: Leaves out the keys with this status.

          filter_user_id: Keeps the keys of this user.

          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/iam/api_keys",
            page=SyncDefaultFlatPagination[IamAPIKey],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_status": filter_status,
                        "filter_status_ne": filter_status_ne,
                        "filter_user_id": filter_user_id,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    api_key_list_params.APIKeyListParams,
                ),
            ),
            model=IamAPIKey,
        )

    def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamAPIKeyResponse:
        """
        Deletes an API key of any user of the organization, which revokes it for good.
        The response shows the key as it was just before the deletion.

        Its action is `organization_api_keys.delete`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/iam/api_keys/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamAPIKeyResponse,
        )


class AsyncAPIKeysResource(AsyncAPIResource):
    """The API keys of every user of the organization, the owner's included."""

    @cached_property
    def actions(self) -> AsyncActionsResource:
        """The API keys of every user of the organization, the owner's included."""
        return AsyncActionsResource(self._client)

    @cached_property
    def scopes(self) -> AsyncScopesResource:
        """Statements on one API key that narrow what it may do."""
        return AsyncScopesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncAPIKeysResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAPIKeysResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAPIKeysResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncAPIKeysResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        filter_status: List[Literal["active", "inactive"]] | Omit = omit,
        filter_status_ne: Literal["active", "inactive"] | Omit = omit,
        filter_user_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[IamAPIKey, AsyncDefaultFlatPagination[IamAPIKey]]:
        """
        Lists the API keys of every user of the organization, the owner's included,
        newest first, with each key's user, status, and when it was last used. Deleted
        keys and the keys of blocked users are not listed. API keys are created in
        Mission Control Portal or at `POST /v2/api_keys`, and a key's value is never
        returned here.

        Its action is `organization_api_keys.read`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          filter_status: Keeps the keys with these statuses. One value, or several separated by commas.

          filter_status_ne: Leaves out the keys with this status.

          filter_user_id: Keeps the keys of this user.

          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/iam/api_keys",
            page=AsyncDefaultFlatPagination[IamAPIKey],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_status": filter_status,
                        "filter_status_ne": filter_status_ne,
                        "filter_user_id": filter_user_id,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    api_key_list_params.APIKeyListParams,
                ),
            ),
            model=IamAPIKey,
        )

    async def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamAPIKeyResponse:
        """
        Deletes an API key of any user of the organization, which revokes it for good.
        The response shows the key as it was just before the deletion.

        Its action is `organization_api_keys.delete`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/iam/api_keys/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamAPIKeyResponse,
        )


class APIKeysResourceWithRawResponse:
    def __init__(self, api_keys: APIKeysResource) -> None:
        self._api_keys = api_keys

        self.list = to_raw_response_wrapper(
            api_keys.list,
        )
        self.delete = to_raw_response_wrapper(
            api_keys.delete,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithRawResponse:
        """The API keys of every user of the organization, the owner's included."""
        return ActionsResourceWithRawResponse(self._api_keys.actions)

    @cached_property
    def scopes(self) -> ScopesResourceWithRawResponse:
        """Statements on one API key that narrow what it may do."""
        return ScopesResourceWithRawResponse(self._api_keys.scopes)


class AsyncAPIKeysResourceWithRawResponse:
    def __init__(self, api_keys: AsyncAPIKeysResource) -> None:
        self._api_keys = api_keys

        self.list = async_to_raw_response_wrapper(
            api_keys.list,
        )
        self.delete = async_to_raw_response_wrapper(
            api_keys.delete,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithRawResponse:
        """The API keys of every user of the organization, the owner's included."""
        return AsyncActionsResourceWithRawResponse(self._api_keys.actions)

    @cached_property
    def scopes(self) -> AsyncScopesResourceWithRawResponse:
        """Statements on one API key that narrow what it may do."""
        return AsyncScopesResourceWithRawResponse(self._api_keys.scopes)


class APIKeysResourceWithStreamingResponse:
    def __init__(self, api_keys: APIKeysResource) -> None:
        self._api_keys = api_keys

        self.list = to_streamed_response_wrapper(
            api_keys.list,
        )
        self.delete = to_streamed_response_wrapper(
            api_keys.delete,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithStreamingResponse:
        """The API keys of every user of the organization, the owner's included."""
        return ActionsResourceWithStreamingResponse(self._api_keys.actions)

    @cached_property
    def scopes(self) -> ScopesResourceWithStreamingResponse:
        """Statements on one API key that narrow what it may do."""
        return ScopesResourceWithStreamingResponse(self._api_keys.scopes)


class AsyncAPIKeysResourceWithStreamingResponse:
    def __init__(self, api_keys: AsyncAPIKeysResource) -> None:
        self._api_keys = api_keys

        self.list = async_to_streamed_response_wrapper(
            api_keys.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            api_keys.delete,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithStreamingResponse:
        """The API keys of every user of the organization, the owner's included."""
        return AsyncActionsResourceWithStreamingResponse(self._api_keys.actions)

    @cached_property
    def scopes(self) -> AsyncScopesResourceWithStreamingResponse:
        """Statements on one API key that narrow what it may do."""
        return AsyncScopesResourceWithStreamingResponse(self._api_keys.scopes)
