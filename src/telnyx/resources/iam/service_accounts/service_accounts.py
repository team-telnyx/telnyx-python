# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

import httpx

from .actions import (
    ActionsResource,
    AsyncActionsResource,
    ActionsResourceWithRawResponse,
    AsyncActionsResourceWithRawResponse,
    ActionsResourceWithStreamingResponse,
    AsyncActionsResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....types.iam import service_account_list_params, service_account_create_params, service_account_update_params
from ....pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from .tokens.tokens import (
    TokensResource,
    AsyncTokensResource,
    TokensResourceWithRawResponse,
    AsyncTokensResourceWithRawResponse,
    TokensResourceWithStreamingResponse,
    AsyncTokensResourceWithStreamingResponse,
)
from ...._base_client import AsyncPaginator, make_request_options
from .federated_credentials import (
    FederatedCredentialsResource,
    AsyncFederatedCredentialsResource,
    FederatedCredentialsResourceWithRawResponse,
    AsyncFederatedCredentialsResourceWithRawResponse,
    FederatedCredentialsResourceWithStreamingResponse,
    AsyncFederatedCredentialsResourceWithStreamingResponse,
)
from ....types.iam.iam_service_account import IamServiceAccount
from ....types.iam.iam_service_account_response import IamServiceAccountResponse

__all__ = ["ServiceAccountsResource", "AsyncServiceAccountsResource"]


class ServiceAccountsResource(SyncAPIResource):
    """Principals for workloads, such as servers, pipelines, and integrations."""

    @cached_property
    def actions(self) -> ActionsResource:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return ActionsResource(self._client)

    @cached_property
    def tokens(self) -> TokensResource:
        """The credentials a service account authenticates with."""
        return TokensResource(self._client)

    @cached_property
    def federated_credentials(self) -> FederatedCredentialsResource:
        """
        Which workloads outside Telnyx, such as a GitHub Actions workflow, act as a service account with the token their own platform signs.
        """
        return FederatedCredentialsResource(self._client)

    @cached_property
    def with_raw_response(self) -> ServiceAccountsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return ServiceAccountsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ServiceAccountsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return ServiceAccountsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        description: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountResponse:
        """
        Creates a service account, a principal for a workload such as a server, a
        pipeline, or an integration. It starts `active` and authenticates with tokens of
        its own, created at `POST /v2/iam/service_accounts/{id}/tokens`. Give it roles
        with `POST /v2/iam/grants`.

        Its action is `service_accounts.create`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          name: The service account's name, unique among the organization's service accounts.

          description: What the service account is for.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/iam/service_accounts",
            body=maybe_transform(
                {
                    "name": name,
                    "description": description,
                },
                service_account_create_params.ServiceAccountCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountResponse,
        )

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountResponse:
        """
        Returns one of the organization's service accounts.

        Its action is `service_accounts.read`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/iam/service_accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountResponse,
        )

    def update(
        self,
        id: str,
        *,
        description: Optional[str] | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountResponse:
        """Changes a service account's name, its description, or both.

        A field left out
        keeps its value.

        Its action is `service_accounts.update`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          description: What the service account is for.

          name: The service account's name, unique among the organization's service accounts.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/iam/service_accounts/{id}", id=id),
            body=maybe_transform(
                {
                    "description": description,
                    "name": name,
                },
                service_account_update_params.ServiceAccountUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountResponse,
        )

    def list(
        self,
        *,
        filter_name_contains: str | Omit = omit,
        filter_status: List[Literal["active", "inactive"]] | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[IamServiceAccount]:
        """Lists the organization's service accounts, newest first.

        Deleted service
        accounts are not listed.

        Its action is `service_accounts.read`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          filter_name_contains: Keeps the service accounts whose name contains this text, without regard to
              case.

          filter_status: Keeps the service accounts with these statuses. One value, or several separated
              by commas.

          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/iam/service_accounts",
            page=SyncDefaultFlatPagination[IamServiceAccount],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_name_contains": filter_name_contains,
                        "filter_status": filter_status,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    service_account_list_params.ServiceAccountListParams,
                ),
            ),
            model=IamServiceAccount,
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
    ) -> IamServiceAccountResponse:
        """Deletes a service account and every token it holds.

        A deleted service account is
        no longer listed, and its tokens no longer authenticate.

        Its action is `service_accounts.delete`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/iam/service_accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountResponse,
        )


class AsyncServiceAccountsResource(AsyncAPIResource):
    """Principals for workloads, such as servers, pipelines, and integrations."""

    @cached_property
    def actions(self) -> AsyncActionsResource:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return AsyncActionsResource(self._client)

    @cached_property
    def tokens(self) -> AsyncTokensResource:
        """The credentials a service account authenticates with."""
        return AsyncTokensResource(self._client)

    @cached_property
    def federated_credentials(self) -> AsyncFederatedCredentialsResource:
        """
        Which workloads outside Telnyx, such as a GitHub Actions workflow, act as a service account with the token their own platform signs.
        """
        return AsyncFederatedCredentialsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncServiceAccountsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncServiceAccountsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncServiceAccountsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncServiceAccountsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        description: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountResponse:
        """
        Creates a service account, a principal for a workload such as a server, a
        pipeline, or an integration. It starts `active` and authenticates with tokens of
        its own, created at `POST /v2/iam/service_accounts/{id}/tokens`. Give it roles
        with `POST /v2/iam/grants`.

        Its action is `service_accounts.create`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          name: The service account's name, unique among the organization's service accounts.

          description: What the service account is for.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/iam/service_accounts",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "description": description,
                },
                service_account_create_params.ServiceAccountCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountResponse,
        )

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountResponse:
        """
        Returns one of the organization's service accounts.

        Its action is `service_accounts.read`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/iam/service_accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountResponse,
        )

    async def update(
        self,
        id: str,
        *,
        description: Optional[str] | Omit = omit,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountResponse:
        """Changes a service account's name, its description, or both.

        A field left out
        keeps its value.

        Its action is `service_accounts.update`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          description: What the service account is for.

          name: The service account's name, unique among the organization's service accounts.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/iam/service_accounts/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "description": description,
                    "name": name,
                },
                service_account_update_params.ServiceAccountUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountResponse,
        )

    def list(
        self,
        *,
        filter_name_contains: str | Omit = omit,
        filter_status: List[Literal["active", "inactive"]] | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[IamServiceAccount, AsyncDefaultFlatPagination[IamServiceAccount]]:
        """Lists the organization's service accounts, newest first.

        Deleted service
        accounts are not listed.

        Its action is `service_accounts.read`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          filter_name_contains: Keeps the service accounts whose name contains this text, without regard to
              case.

          filter_status: Keeps the service accounts with these statuses. One value, or several separated
              by commas.

          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/iam/service_accounts",
            page=AsyncDefaultFlatPagination[IamServiceAccount],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_name_contains": filter_name_contains,
                        "filter_status": filter_status,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    service_account_list_params.ServiceAccountListParams,
                ),
            ),
            model=IamServiceAccount,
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
    ) -> IamServiceAccountResponse:
        """Deletes a service account and every token it holds.

        A deleted service account is
        no longer listed, and its tokens no longer authenticate.

        Its action is `service_accounts.delete`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/iam/service_accounts/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountResponse,
        )


class ServiceAccountsResourceWithRawResponse:
    def __init__(self, service_accounts: ServiceAccountsResource) -> None:
        self._service_accounts = service_accounts

        self.create = to_raw_response_wrapper(
            service_accounts.create,
        )
        self.retrieve = to_raw_response_wrapper(
            service_accounts.retrieve,
        )
        self.update = to_raw_response_wrapper(
            service_accounts.update,
        )
        self.list = to_raw_response_wrapper(
            service_accounts.list,
        )
        self.delete = to_raw_response_wrapper(
            service_accounts.delete,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithRawResponse:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return ActionsResourceWithRawResponse(self._service_accounts.actions)

    @cached_property
    def tokens(self) -> TokensResourceWithRawResponse:
        """The credentials a service account authenticates with."""
        return TokensResourceWithRawResponse(self._service_accounts.tokens)

    @cached_property
    def federated_credentials(self) -> FederatedCredentialsResourceWithRawResponse:
        """
        Which workloads outside Telnyx, such as a GitHub Actions workflow, act as a service account with the token their own platform signs.
        """
        return FederatedCredentialsResourceWithRawResponse(self._service_accounts.federated_credentials)


class AsyncServiceAccountsResourceWithRawResponse:
    def __init__(self, service_accounts: AsyncServiceAccountsResource) -> None:
        self._service_accounts = service_accounts

        self.create = async_to_raw_response_wrapper(
            service_accounts.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            service_accounts.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            service_accounts.update,
        )
        self.list = async_to_raw_response_wrapper(
            service_accounts.list,
        )
        self.delete = async_to_raw_response_wrapper(
            service_accounts.delete,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithRawResponse:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return AsyncActionsResourceWithRawResponse(self._service_accounts.actions)

    @cached_property
    def tokens(self) -> AsyncTokensResourceWithRawResponse:
        """The credentials a service account authenticates with."""
        return AsyncTokensResourceWithRawResponse(self._service_accounts.tokens)

    @cached_property
    def federated_credentials(self) -> AsyncFederatedCredentialsResourceWithRawResponse:
        """
        Which workloads outside Telnyx, such as a GitHub Actions workflow, act as a service account with the token their own platform signs.
        """
        return AsyncFederatedCredentialsResourceWithRawResponse(self._service_accounts.federated_credentials)


class ServiceAccountsResourceWithStreamingResponse:
    def __init__(self, service_accounts: ServiceAccountsResource) -> None:
        self._service_accounts = service_accounts

        self.create = to_streamed_response_wrapper(
            service_accounts.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            service_accounts.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            service_accounts.update,
        )
        self.list = to_streamed_response_wrapper(
            service_accounts.list,
        )
        self.delete = to_streamed_response_wrapper(
            service_accounts.delete,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithStreamingResponse:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return ActionsResourceWithStreamingResponse(self._service_accounts.actions)

    @cached_property
    def tokens(self) -> TokensResourceWithStreamingResponse:
        """The credentials a service account authenticates with."""
        return TokensResourceWithStreamingResponse(self._service_accounts.tokens)

    @cached_property
    def federated_credentials(self) -> FederatedCredentialsResourceWithStreamingResponse:
        """
        Which workloads outside Telnyx, such as a GitHub Actions workflow, act as a service account with the token their own platform signs.
        """
        return FederatedCredentialsResourceWithStreamingResponse(self._service_accounts.federated_credentials)


class AsyncServiceAccountsResourceWithStreamingResponse:
    def __init__(self, service_accounts: AsyncServiceAccountsResource) -> None:
        self._service_accounts = service_accounts

        self.create = async_to_streamed_response_wrapper(
            service_accounts.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            service_accounts.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            service_accounts.update,
        )
        self.list = async_to_streamed_response_wrapper(
            service_accounts.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            service_accounts.delete,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithStreamingResponse:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return AsyncActionsResourceWithStreamingResponse(self._service_accounts.actions)

    @cached_property
    def tokens(self) -> AsyncTokensResourceWithStreamingResponse:
        """The credentials a service account authenticates with."""
        return AsyncTokensResourceWithStreamingResponse(self._service_accounts.tokens)

    @cached_property
    def federated_credentials(self) -> AsyncFederatedCredentialsResourceWithStreamingResponse:
        """
        Which workloads outside Telnyx, such as a GitHub Actions workflow, act as a service account with the token their own platform signs.
        """
        return AsyncFederatedCredentialsResourceWithStreamingResponse(self._service_accounts.federated_credentials)
