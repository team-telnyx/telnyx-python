# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ....._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ....._utils import path_template, maybe_transform, async_maybe_transform
from ....._compat import cached_property
from ....._resource import SyncAPIResource, AsyncAPIResource
from ....._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....._base_client import make_request_options
from .....types.agent_repos.namespaces.repos import branch_create_params
from .....types.agent_repos.namespaces.repos.branch_create_response import BranchCreateResponse

__all__ = ["BranchesResource", "AsyncBranchesResource"]


class BranchesResource(SyncAPIResource):
    """Write commits and manage branches over REST."""

    @cached_property
    def with_raw_response(self) -> BranchesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return BranchesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BranchesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return BranchesResourceWithStreamingResponse(self)

    def create(
        self,
        path_name: str,
        *,
        namespace: str,
        body_name: str,
        from_: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BranchCreateResponse:
        """
        Creates one branch, refs/heads/<name>, pointing at the commit the body's from
        names: a ref or a 40-hex hash; empty means HEAD, the default branch.

        Args:
          body_name: the new branch's name, without the refs/heads/ prefix; no empty name, no "..",
              no space or ~^:?\\**[, no backslash, no leading or trailing slash, no .lock suffix

          from_: a ref or 40-character hex hash the branch starts at; empty or omitted means HEAD

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not path_name:
            raise ValueError(f"Expected a non-empty value for `path_name` but received {path_name!r}")
        return self._post(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{path_name}/branches",
                namespace=namespace,
                path_name=path_name,
            ),
            body=maybe_transform(
                {
                    "body_name": body_name,
                    "from_": from_,
                },
                branch_create_params.BranchCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BranchCreateResponse,
        )

    def delete(
        self,
        branch: str,
        *,
        namespace: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Removes refs/heads/<branch> from the repository.

        The default branch cannot be
        deleted. A branch name may contain slashes.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not branch:
            raise ValueError(f"Expected a non-empty value for `branch` but received {branch!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/branches/{branch}",
                namespace=namespace,
                name=name,
                branch=branch,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncBranchesResource(AsyncAPIResource):
    """Write commits and manage branches over REST."""

    @cached_property
    def with_raw_response(self) -> AsyncBranchesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncBranchesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncBranchesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncBranchesResourceWithStreamingResponse(self)

    async def create(
        self,
        path_name: str,
        *,
        namespace: str,
        body_name: str,
        from_: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BranchCreateResponse:
        """
        Creates one branch, refs/heads/<name>, pointing at the commit the body's from
        names: a ref or a 40-hex hash; empty means HEAD, the default branch.

        Args:
          body_name: the new branch's name, without the refs/heads/ prefix; no empty name, no "..",
              no space or ~^:?\\**[, no backslash, no leading or trailing slash, no .lock suffix

          from_: a ref or 40-character hex hash the branch starts at; empty or omitted means HEAD

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not path_name:
            raise ValueError(f"Expected a non-empty value for `path_name` but received {path_name!r}")
        return await self._post(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{path_name}/branches",
                namespace=namespace,
                path_name=path_name,
            ),
            body=await async_maybe_transform(
                {
                    "body_name": body_name,
                    "from_": from_,
                },
                branch_create_params.BranchCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BranchCreateResponse,
        )

    async def delete(
        self,
        branch: str,
        *,
        namespace: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Removes refs/heads/<branch> from the repository.

        The default branch cannot be
        deleted. A branch name may contain slashes.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        if not branch:
            raise ValueError(f"Expected a non-empty value for `branch` but received {branch!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/agent_repos/namespaces/{namespace}/repos/{name}/branches/{branch}",
                namespace=namespace,
                name=name,
                branch=branch,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class BranchesResourceWithRawResponse:
    def __init__(self, branches: BranchesResource) -> None:
        self._branches = branches

        self.create = to_raw_response_wrapper(
            branches.create,
        )
        self.delete = to_raw_response_wrapper(
            branches.delete,
        )


class AsyncBranchesResourceWithRawResponse:
    def __init__(self, branches: AsyncBranchesResource) -> None:
        self._branches = branches

        self.create = async_to_raw_response_wrapper(
            branches.create,
        )
        self.delete = async_to_raw_response_wrapper(
            branches.delete,
        )


class BranchesResourceWithStreamingResponse:
    def __init__(self, branches: BranchesResource) -> None:
        self._branches = branches

        self.create = to_streamed_response_wrapper(
            branches.create,
        )
        self.delete = to_streamed_response_wrapper(
            branches.delete,
        )


class AsyncBranchesResourceWithStreamingResponse:
    def __init__(self, branches: AsyncBranchesResource) -> None:
        self._branches = branches

        self.create = async_to_streamed_response_wrapper(
            branches.create,
        )
        self.delete = async_to_streamed_response_wrapper(
            branches.delete,
        )
