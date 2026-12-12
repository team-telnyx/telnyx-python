# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.iam import grant_list_params, grant_create_params
from ...pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from ..._base_client import AsyncPaginator, make_request_options
from ...types.iam.iam_grant import IamGrant
from ...types.iam.iam_grant_response import IamGrantResponse

__all__ = ["GrantsResource", "AsyncGrantsResource"]


class GrantsResource(SyncAPIResource):
    """Which users and service accounts hold which roles."""

    @cached_property
    def with_raw_response(self) -> GrantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return GrantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GrantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return GrantsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        principal_id: str,
        principal_type: Literal["user", "service_account", "group"],
        role_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamGrantResponse:
        """
        Grants a role to a user, a service account, or a Mission Control organization
        group of the organization. A principal can hold at most 10 roles, and the
        organization owner cannot hold grants. Groups and their active members sync from
        Mission Control every five minutes, keeping their Mission Control UUIDs.

        Its action is `iam_grants.create`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          principal_id: The ID of the user, service account, or Mission Control organization group (UUID
              from `GET /v2/organizations/groups`), in lower case as the API returns it.

          principal_type: Whether the principal is a user, a service account, or a group.

          role_id: The role to grant, one of the organization's roles.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/iam/grants",
            body=maybe_transform(
                {
                    "principal_id": principal_id,
                    "principal_type": principal_type,
                    "role_id": role_id,
                },
                grant_create_params.GrantCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamGrantResponse,
        )

    def list(
        self,
        *,
        filter_principal_id: str | Omit = omit,
        filter_principal_type: Literal["user", "service_account", "group"] | Omit = omit,
        filter_role_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[IamGrant]:
        """Lists the organization's grants, newest first.

        Filter by role to see who holds
        it, or by principal to see the roles a user or a service account holds.

        Its action is `iam_grants.read`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          filter_principal_id: Keeps the grants to this user or service account.

          filter_principal_type: Keep grants for this principal type: `user`, `service_account`, or `group`.

          filter_role_id: Keeps the grants of this role.

          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/iam/grants",
            page=SyncDefaultFlatPagination[IamGrant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_principal_id": filter_principal_id,
                        "filter_principal_type": filter_principal_type,
                        "filter_role_id": filter_role_id,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    grant_list_params.GrantListParams,
                ),
            ),
            model=IamGrant,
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
    ) -> IamGrantResponse:
        """Revokes a grant, so the principal no longer holds the role.

        While IAM is
        enabled, a user or a service account left without grants is refused every
        action, apart from the seven actions a user signed in with a session or an OAuth
        token always keeps: `account_levels.read`, `in_app_notification.read`,
        `organization.read`, `self.read`, `self.update`, `whoami.read`, and
        `workspace.read`. A change applies to new requests within five seconds.

        Its action is `iam_grants.delete`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/iam/grants/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamGrantResponse,
        )


class AsyncGrantsResource(AsyncAPIResource):
    """Which users and service accounts hold which roles."""

    @cached_property
    def with_raw_response(self) -> AsyncGrantsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncGrantsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGrantsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncGrantsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        principal_id: str,
        principal_type: Literal["user", "service_account", "group"],
        role_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamGrantResponse:
        """
        Grants a role to a user, a service account, or a Mission Control organization
        group of the organization. A principal can hold at most 10 roles, and the
        organization owner cannot hold grants. Groups and their active members sync from
        Mission Control every five minutes, keeping their Mission Control UUIDs.

        Its action is `iam_grants.create`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          principal_id: The ID of the user, service account, or Mission Control organization group (UUID
              from `GET /v2/organizations/groups`), in lower case as the API returns it.

          principal_type: Whether the principal is a user, a service account, or a group.

          role_id: The role to grant, one of the organization's roles.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/iam/grants",
            body=await async_maybe_transform(
                {
                    "principal_id": principal_id,
                    "principal_type": principal_type,
                    "role_id": role_id,
                },
                grant_create_params.GrantCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamGrantResponse,
        )

    def list(
        self,
        *,
        filter_principal_id: str | Omit = omit,
        filter_principal_type: Literal["user", "service_account", "group"] | Omit = omit,
        filter_role_id: str | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[IamGrant, AsyncDefaultFlatPagination[IamGrant]]:
        """Lists the organization's grants, newest first.

        Filter by role to see who holds
        it, or by principal to see the roles a user or a service account holds.

        Its action is `iam_grants.read`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          filter_principal_id: Keeps the grants to this user or service account.

          filter_principal_type: Keep grants for this principal type: `user`, `service_account`, or `group`.

          filter_role_id: Keeps the grants of this role.

          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/iam/grants",
            page=AsyncDefaultFlatPagination[IamGrant],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_principal_id": filter_principal_id,
                        "filter_principal_type": filter_principal_type,
                        "filter_role_id": filter_role_id,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    grant_list_params.GrantListParams,
                ),
            ),
            model=IamGrant,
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
    ) -> IamGrantResponse:
        """Revokes a grant, so the principal no longer holds the role.

        While IAM is
        enabled, a user or a service account left without grants is refused every
        action, apart from the seven actions a user signed in with a session or an OAuth
        token always keeps: `account_levels.read`, `in_app_notification.read`,
        `organization.read`, `self.read`, `self.update`, `whoami.read`, and
        `workspace.read`. A change applies to new requests within five seconds.

        Its action is `iam_grants.delete`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/iam/grants/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamGrantResponse,
        )


class GrantsResourceWithRawResponse:
    def __init__(self, grants: GrantsResource) -> None:
        self._grants = grants

        self.create = to_raw_response_wrapper(
            grants.create,
        )
        self.list = to_raw_response_wrapper(
            grants.list,
        )
        self.delete = to_raw_response_wrapper(
            grants.delete,
        )


class AsyncGrantsResourceWithRawResponse:
    def __init__(self, grants: AsyncGrantsResource) -> None:
        self._grants = grants

        self.create = async_to_raw_response_wrapper(
            grants.create,
        )
        self.list = async_to_raw_response_wrapper(
            grants.list,
        )
        self.delete = async_to_raw_response_wrapper(
            grants.delete,
        )


class GrantsResourceWithStreamingResponse:
    def __init__(self, grants: GrantsResource) -> None:
        self._grants = grants

        self.create = to_streamed_response_wrapper(
            grants.create,
        )
        self.list = to_streamed_response_wrapper(
            grants.list,
        )
        self.delete = to_streamed_response_wrapper(
            grants.delete,
        )


class AsyncGrantsResourceWithStreamingResponse:
    def __init__(self, grants: AsyncGrantsResource) -> None:
        self._grants = grants

        self.create = async_to_streamed_response_wrapper(
            grants.create,
        )
        self.list = async_to_streamed_response_wrapper(
            grants.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            grants.delete,
        )
