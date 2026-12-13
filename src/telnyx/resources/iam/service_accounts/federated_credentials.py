# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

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
from ....pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from ...._base_client import AsyncPaginator, make_request_options
from ....types.iam.service_accounts import (
    federated_credential_list_params,
    federated_credential_create_params,
)
from ....types.iam.service_accounts.iam_service_account_federated_credential import IamServiceAccountFederatedCredential
from ....types.iam.service_accounts.iam_service_account_federated_credential_response import (
    IamServiceAccountFederatedCredentialResponse,
)
from ....types.iam.service_accounts.iam_service_account_federated_credential_github_params_param import (
    IamServiceAccountFederatedCredentialGitHubParamsParam,
)

__all__ = ["FederatedCredentialsResource", "AsyncFederatedCredentialsResource"]


class FederatedCredentialsResource(SyncAPIResource):
    """
    Which workloads outside Telnyx, such as a GitHub Actions workflow, act as a service account with the token their own platform signs.
    """

    @cached_property
    def with_raw_response(self) -> FederatedCredentialsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return FederatedCredentialsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FederatedCredentialsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return FederatedCredentialsResourceWithStreamingResponse(self)

    def create(
        self,
        id: str,
        *,
        params: IamServiceAccountFederatedCredentialGitHubParamsParam,
        type: Literal["github"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountFederatedCredentialResponse:
        """Adds a federated credential to an active service account.

        A federated credential
        names GitHub Actions workflow runs of a repository. A token GitHub signs for one
        of those runs then authenticates as the service account, when its audience is
        `https://api.telnyx.com/v2/iam/service_accounts/{id}`, so the workload stores no
        Telnyx credential.

        This endpoint takes an API key or a Mission Control Portal session, not an OAuth
        access token.

        Its action is `service_accounts.update`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          params: The GitHub Actions workflow runs a federated credential of type `github` names.

          type: The platform that signs the workloads' tokens.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/iam/service_accounts/{id}/federated_credentials", id=id),
            body=maybe_transform(
                {
                    "params": params,
                    "type": type,
                },
                federated_credential_create_params.FederatedCredentialCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountFederatedCredentialResponse,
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
    ) -> SyncDefaultFlatPagination[IamServiceAccountFederatedCredential]:
        """
        Lists a service account's federated credentials.

        Its action is `service_accounts.read`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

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
            path_template("/iam/service_accounts/{id}/federated_credentials", id=id),
            page=SyncDefaultFlatPagination[IamServiceAccountFederatedCredential],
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
                    federated_credential_list_params.FederatedCredentialListParams,
                ),
            ),
            model=IamServiceAccountFederatedCredential,
        )

    def delete(
        self,
        credential_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountFederatedCredentialResponse:
        """Deletes a federated credential.

        Tokens of the workloads it named no longer
        authenticate as the service account, unless another of its federated credentials
        names them.

        Its action is `service_accounts.update`. The organization owner can always call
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
        if not credential_id:
            raise ValueError(f"Expected a non-empty value for `credential_id` but received {credential_id!r}")
        return self._delete(
            path_template(
                "/iam/service_accounts/{id}/federated_credentials/{credential_id}", id=id, credential_id=credential_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountFederatedCredentialResponse,
        )


class AsyncFederatedCredentialsResource(AsyncAPIResource):
    """
    Which workloads outside Telnyx, such as a GitHub Actions workflow, act as a service account with the token their own platform signs.
    """

    @cached_property
    def with_raw_response(self) -> AsyncFederatedCredentialsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFederatedCredentialsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFederatedCredentialsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncFederatedCredentialsResourceWithStreamingResponse(self)

    async def create(
        self,
        id: str,
        *,
        params: IamServiceAccountFederatedCredentialGitHubParamsParam,
        type: Literal["github"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountFederatedCredentialResponse:
        """Adds a federated credential to an active service account.

        A federated credential
        names GitHub Actions workflow runs of a repository. A token GitHub signs for one
        of those runs then authenticates as the service account, when its audience is
        `https://api.telnyx.com/v2/iam/service_accounts/{id}`, so the workload stores no
        Telnyx credential.

        This endpoint takes an API key or a Mission Control Portal session, not an OAuth
        access token.

        Its action is `service_accounts.update`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          params: The GitHub Actions workflow runs a federated credential of type `github` names.

          type: The platform that signs the workloads' tokens.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/iam/service_accounts/{id}/federated_credentials", id=id),
            body=await async_maybe_transform(
                {
                    "params": params,
                    "type": type,
                },
                federated_credential_create_params.FederatedCredentialCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountFederatedCredentialResponse,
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
    ) -> AsyncPaginator[
        IamServiceAccountFederatedCredential, AsyncDefaultFlatPagination[IamServiceAccountFederatedCredential]
    ]:
        """
        Lists a service account's federated credentials.

        Its action is `service_accounts.read`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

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
            path_template("/iam/service_accounts/{id}/federated_credentials", id=id),
            page=AsyncDefaultFlatPagination[IamServiceAccountFederatedCredential],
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
                    federated_credential_list_params.FederatedCredentialListParams,
                ),
            ),
            model=IamServiceAccountFederatedCredential,
        )

    async def delete(
        self,
        credential_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountFederatedCredentialResponse:
        """Deletes a federated credential.

        Tokens of the workloads it named no longer
        authenticate as the service account, unless another of its federated credentials
        names them.

        Its action is `service_accounts.update`. The organization owner can always call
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
        if not credential_id:
            raise ValueError(f"Expected a non-empty value for `credential_id` but received {credential_id!r}")
        return await self._delete(
            path_template(
                "/iam/service_accounts/{id}/federated_credentials/{credential_id}", id=id, credential_id=credential_id
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountFederatedCredentialResponse,
        )


class FederatedCredentialsResourceWithRawResponse:
    def __init__(self, federated_credentials: FederatedCredentialsResource) -> None:
        self._federated_credentials = federated_credentials

        self.create = to_raw_response_wrapper(
            federated_credentials.create,
        )
        self.list = to_raw_response_wrapper(
            federated_credentials.list,
        )
        self.delete = to_raw_response_wrapper(
            federated_credentials.delete,
        )


class AsyncFederatedCredentialsResourceWithRawResponse:
    def __init__(self, federated_credentials: AsyncFederatedCredentialsResource) -> None:
        self._federated_credentials = federated_credentials

        self.create = async_to_raw_response_wrapper(
            federated_credentials.create,
        )
        self.list = async_to_raw_response_wrapper(
            federated_credentials.list,
        )
        self.delete = async_to_raw_response_wrapper(
            federated_credentials.delete,
        )


class FederatedCredentialsResourceWithStreamingResponse:
    def __init__(self, federated_credentials: FederatedCredentialsResource) -> None:
        self._federated_credentials = federated_credentials

        self.create = to_streamed_response_wrapper(
            federated_credentials.create,
        )
        self.list = to_streamed_response_wrapper(
            federated_credentials.list,
        )
        self.delete = to_streamed_response_wrapper(
            federated_credentials.delete,
        )


class AsyncFederatedCredentialsResourceWithStreamingResponse:
    def __init__(self, federated_credentials: AsyncFederatedCredentialsResource) -> None:
        self._federated_credentials = federated_credentials

        self.create = async_to_streamed_response_wrapper(
            federated_credentials.create,
        )
        self.list = async_to_streamed_response_wrapper(
            federated_credentials.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            federated_credentials.delete,
        )
