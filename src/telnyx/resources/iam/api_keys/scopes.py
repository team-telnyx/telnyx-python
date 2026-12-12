# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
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
from ....types.iam.api_keys import scope_list_params, scope_create_params, scope_update_params
from ....types.iam.api_keys.iam_api_key_scope import IamAPIKeyScope
from ....types.iam.api_keys.iam_api_key_scope_response import IamAPIKeyScopeResponse

__all__ = ["ScopesResource", "AsyncScopesResource"]


class ScopesResource(SyncAPIResource):
    """Statements on one API key that narrow what it may do."""

    @cached_property
    def with_raw_response(self) -> ScopesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return ScopesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ScopesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return ScopesResourceWithStreamingResponse(self)

    def create(
        self,
        id: str,
        *,
        actions: SequenceNotStr[str],
        effect: Literal["allow", "deny"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamAPIKeyScopeResponse:
        """
        Adds one scope statement to an API key of any user of the organization, the
        owner's own keys included. A scope narrows what the key may do and never adds to
        it. A request with the key needs an allow from the user's roles and an allow
        from the scope, and a deny in the scope refuses its actions. For the
        organization owner, who holds no roles, the scope alone narrows the key.

        A scope statement has an effect, `allow` unless it says `deny`, and a list of
        actions: exact action IDs, wildcards such as `number_order.*`, or `*`. Scopes
        apply only while the organization has enabled IAM. While IAM is disabled, a
        scoped key does whatever its user may do. A change applies to new requests
        within five seconds.

        Its action is `organization_api_keys.update`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
              which covers every action ID that starts with `number_order.`, or `*`, which
              covers every action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions to the key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/iam/api_keys/{id}/scopes", id=id),
            body=maybe_transform(
                {
                    "actions": actions,
                    "effect": effect,
                },
                scope_create_params.ScopeCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamAPIKeyScopeResponse,
        )

    def update(
        self,
        scope_id: str,
        *,
        id: str,
        actions: SequenceNotStr[str],
        effect: Literal["allow", "deny"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamAPIKeyScopeResponse:
        """Replaces a scope statement's effect and actions.

        Both are required. A change
        applies to new requests within five seconds.

        Its action is `organization_api_keys.update`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
              which covers every action ID that starts with `number_order.`, or `*`, which
              covers every action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions to the key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not scope_id:
            raise ValueError(f"Expected a non-empty value for `scope_id` but received {scope_id!r}")
        return self._put(
            path_template("/iam/api_keys/{id}/scopes/{scope_id}", id=id, scope_id=scope_id),
            body=maybe_transform(
                {
                    "actions": actions,
                    "effect": effect,
                },
                scope_update_params.ScopeUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamAPIKeyScopeResponse,
        )

    def list(
        self,
        id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[IamAPIKeyScope]:
        """Lists the scope statements of an API key, oldest first.

        A key without scope
        statements may do everything its user may do.

        Its action is `organization_api_keys.read`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get_api_list(
            path_template("/iam/api_keys/{id}/scopes", id=id),
            page=SyncDefaultFlatPagination[IamAPIKeyScope],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    scope_list_params.ScopeListParams,
                ),
            ),
            model=IamAPIKeyScope,
        )

    def delete(
        self,
        scope_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamAPIKeyScopeResponse:
        """Deletes one scope statement.

        A key left without scope statements is no longer
        narrowed.

        Its action is `organization_api_keys.update`. The organization owner can always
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
        if not scope_id:
            raise ValueError(f"Expected a non-empty value for `scope_id` but received {scope_id!r}")
        return self._delete(
            path_template("/iam/api_keys/{id}/scopes/{scope_id}", id=id, scope_id=scope_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamAPIKeyScopeResponse,
        )


class AsyncScopesResource(AsyncAPIResource):
    """Statements on one API key that narrow what it may do."""

    @cached_property
    def with_raw_response(self) -> AsyncScopesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncScopesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncScopesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncScopesResourceWithStreamingResponse(self)

    async def create(
        self,
        id: str,
        *,
        actions: SequenceNotStr[str],
        effect: Literal["allow", "deny"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamAPIKeyScopeResponse:
        """
        Adds one scope statement to an API key of any user of the organization, the
        owner's own keys included. A scope narrows what the key may do and never adds to
        it. A request with the key needs an allow from the user's roles and an allow
        from the scope, and a deny in the scope refuses its actions. For the
        organization owner, who holds no roles, the scope alone narrows the key.

        A scope statement has an effect, `allow` unless it says `deny`, and a list of
        actions: exact action IDs, wildcards such as `number_order.*`, or `*`. Scopes
        apply only while the organization has enabled IAM. While IAM is disabled, a
        scoped key does whatever its user may do. A change applies to new requests
        within five seconds.

        Its action is `organization_api_keys.update`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
              which covers every action ID that starts with `number_order.`, or `*`, which
              covers every action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions to the key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/iam/api_keys/{id}/scopes", id=id),
            body=await async_maybe_transform(
                {
                    "actions": actions,
                    "effect": effect,
                },
                scope_create_params.ScopeCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamAPIKeyScopeResponse,
        )

    async def update(
        self,
        scope_id: str,
        *,
        id: str,
        actions: SequenceNotStr[str],
        effect: Literal["allow", "deny"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamAPIKeyScopeResponse:
        """Replaces a scope statement's effect and actions.

        Both are required. A change
        applies to new requests within five seconds.

        Its action is `organization_api_keys.update`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
              which covers every action ID that starts with `number_order.`, or `*`, which
              covers every action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions to the key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not scope_id:
            raise ValueError(f"Expected a non-empty value for `scope_id` but received {scope_id!r}")
        return await self._put(
            path_template("/iam/api_keys/{id}/scopes/{scope_id}", id=id, scope_id=scope_id),
            body=await async_maybe_transform(
                {
                    "actions": actions,
                    "effect": effect,
                },
                scope_update_params.ScopeUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamAPIKeyScopeResponse,
        )

    def list(
        self,
        id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[IamAPIKeyScope, AsyncDefaultFlatPagination[IamAPIKeyScope]]:
        """Lists the scope statements of an API key, oldest first.

        A key without scope
        statements may do everything its user may do.

        Its action is `organization_api_keys.read`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get_api_list(
            path_template("/iam/api_keys/{id}/scopes", id=id),
            page=AsyncDefaultFlatPagination[IamAPIKeyScope],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    scope_list_params.ScopeListParams,
                ),
            ),
            model=IamAPIKeyScope,
        )

    async def delete(
        self,
        scope_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamAPIKeyScopeResponse:
        """Deletes one scope statement.

        A key left without scope statements is no longer
        narrowed.

        Its action is `organization_api_keys.update`. The organization owner can always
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
        if not scope_id:
            raise ValueError(f"Expected a non-empty value for `scope_id` but received {scope_id!r}")
        return await self._delete(
            path_template("/iam/api_keys/{id}/scopes/{scope_id}", id=id, scope_id=scope_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamAPIKeyScopeResponse,
        )


class ScopesResourceWithRawResponse:
    def __init__(self, scopes: ScopesResource) -> None:
        self._scopes = scopes

        self.create = to_raw_response_wrapper(
            scopes.create,
        )
        self.update = to_raw_response_wrapper(
            scopes.update,
        )
        self.list = to_raw_response_wrapper(
            scopes.list,
        )
        self.delete = to_raw_response_wrapper(
            scopes.delete,
        )


class AsyncScopesResourceWithRawResponse:
    def __init__(self, scopes: AsyncScopesResource) -> None:
        self._scopes = scopes

        self.create = async_to_raw_response_wrapper(
            scopes.create,
        )
        self.update = async_to_raw_response_wrapper(
            scopes.update,
        )
        self.list = async_to_raw_response_wrapper(
            scopes.list,
        )
        self.delete = async_to_raw_response_wrapper(
            scopes.delete,
        )


class ScopesResourceWithStreamingResponse:
    def __init__(self, scopes: ScopesResource) -> None:
        self._scopes = scopes

        self.create = to_streamed_response_wrapper(
            scopes.create,
        )
        self.update = to_streamed_response_wrapper(
            scopes.update,
        )
        self.list = to_streamed_response_wrapper(
            scopes.list,
        )
        self.delete = to_streamed_response_wrapper(
            scopes.delete,
        )


class AsyncScopesResourceWithStreamingResponse:
    def __init__(self, scopes: AsyncScopesResource) -> None:
        self._scopes = scopes

        self.create = async_to_streamed_response_wrapper(
            scopes.create,
        )
        self.update = async_to_streamed_response_wrapper(
            scopes.update,
        )
        self.list = async_to_streamed_response_wrapper(
            scopes.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            scopes.delete,
        )
