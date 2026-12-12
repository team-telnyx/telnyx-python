# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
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
from ....._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ....._utils import path_template, maybe_transform, async_maybe_transform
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
from .....types.iam.service_accounts import token_list_params, token_create_params, token_update_params
from .....types.iam.service_accounts.token_create_response import TokenCreateResponse
from .....types.iam.service_accounts.iam_service_account_token import IamServiceAccountToken
from .....types.iam.service_accounts.iam_service_account_token_response import IamServiceAccountTokenResponse

__all__ = ["TokensResource", "AsyncTokensResource"]


class TokensResource(SyncAPIResource):
    """The credentials a service account authenticates with."""

    @cached_property
    def actions(self) -> ActionsResource:
        """The credentials a service account authenticates with."""
        return ActionsResource(self._client)

    @cached_property
    def with_raw_response(self) -> TokensResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return TokensResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TokensResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return TokensResourceWithStreamingResponse(self)

    def create(
        self,
        id: str,
        *,
        name: str,
        expires_at: Union[str, datetime, None] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TokenCreateResponse:
        """
        Creates a token for an active service account and returns its value in `token`.
        The value is shown only in this response, so store it when it is created. The
        workload sends it as `Authorization: Bearer <token>`. Once the organization has
        enabled IAM, the service account's roles decide each request it sends. A token
        without `expires_at` never expires.

        This endpoint takes an API key or a Mission Control Portal session, not an OAuth
        access token.

        Its action is `service_account_tokens.create`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          name: The token's name, unique among the service account's tokens.

          expires_at: When the token expires, in the future. Leave it out for a token that never
              expires. When IAM lifetime enforcement applies, creation requires an explicit
              expiry within service_account_token_rules.max_lifetime_days from creation.
              Existing tokens are not rewritten.

          tags: Up to 10 labels for grouping and filtering tokens, each up to 150 characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/iam/service_accounts/{id}/tokens", id=id),
            body=maybe_transform(
                {
                    "name": name,
                    "expires_at": expires_at,
                    "tags": tags,
                },
                token_create_params.TokenCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TokenCreateResponse,
        )

    def retrieve(
        self,
        token_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountTokenResponse:
        """
        Returns one token of a service account, without its value.

        Its action is `service_account_tokens.read`. The organization owner can always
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
        if not token_id:
            raise ValueError(f"Expected a non-empty value for `token_id` but received {token_id!r}")
        return self._get(
            path_template("/iam/service_accounts/{id}/tokens/{token_id}", id=id, token_id=token_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountTokenResponse,
        )

    def update(
        self,
        token_id: str,
        *,
        id: str,
        name: str | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountTokenResponse:
        """Changes a token's name, its tags, or both.

        A field left out keeps its value. The
        service account must be active.

        Its action is `service_account_tokens.update`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          name: The token's name, unique among the service account's tokens.

          tags: Up to 10 labels for grouping and filtering tokens, each up to 150 characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not token_id:
            raise ValueError(f"Expected a non-empty value for `token_id` but received {token_id!r}")
        return self._patch(
            path_template("/iam/service_accounts/{id}/tokens/{token_id}", id=id, token_id=token_id),
            body=maybe_transform(
                {
                    "name": name,
                    "tags": tags,
                },
                token_update_params.TokenUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountTokenResponse,
        )

    def list(
        self,
        id: str,
        *,
        filter_name_contains: str | Omit = omit,
        filter_status: List[Literal["active", "inactive", "expired"]] | Omit = omit,
        filter_tags_overlaps: SequenceNotStr[str] | Omit = omit,
        filter_used: bool | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[IamServiceAccountToken]:
        """Lists a service account's tokens, newest first, without their values.

        Deleted
        tokens are not listed.

        Its action is `service_account_tokens.read`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          filter_name_contains: Keeps the tokens whose name contains this text, without regard to case.

          filter_status: Keeps the tokens with these statuses. One value, or several separated by commas.

          filter_tags_overlaps: Keeps the tokens with at least one of these tags. Repeat the parameter for each
              tag.

          filter_used: `true` keeps the tokens that have authenticated a request, and `false` the
              tokens never used.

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
            path_template("/iam/service_accounts/{id}/tokens", id=id),
            page=SyncDefaultFlatPagination[IamServiceAccountToken],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_name_contains": filter_name_contains,
                        "filter_status": filter_status,
                        "filter_tags_overlaps": filter_tags_overlaps,
                        "filter_used": filter_used,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    token_list_params.TokenListParams,
                ),
            ),
            model=IamServiceAccountToken,
        )

    def delete(
        self,
        token_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountTokenResponse:
        """Deletes a token.

        A deleted token no longer authenticates and cannot be activated
        again.

        Its action is `service_account_tokens.delete`. The organization owner can always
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
        if not token_id:
            raise ValueError(f"Expected a non-empty value for `token_id` but received {token_id!r}")
        return self._delete(
            path_template("/iam/service_accounts/{id}/tokens/{token_id}", id=id, token_id=token_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountTokenResponse,
        )


class AsyncTokensResource(AsyncAPIResource):
    """The credentials a service account authenticates with."""

    @cached_property
    def actions(self) -> AsyncActionsResource:
        """The credentials a service account authenticates with."""
        return AsyncActionsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncTokensResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTokensResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTokensResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncTokensResourceWithStreamingResponse(self)

    async def create(
        self,
        id: str,
        *,
        name: str,
        expires_at: Union[str, datetime, None] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TokenCreateResponse:
        """
        Creates a token for an active service account and returns its value in `token`.
        The value is shown only in this response, so store it when it is created. The
        workload sends it as `Authorization: Bearer <token>`. Once the organization has
        enabled IAM, the service account's roles decide each request it sends. A token
        without `expires_at` never expires.

        This endpoint takes an API key or a Mission Control Portal session, not an OAuth
        access token.

        Its action is `service_account_tokens.create`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          name: The token's name, unique among the service account's tokens.

          expires_at: When the token expires, in the future. Leave it out for a token that never
              expires. When IAM lifetime enforcement applies, creation requires an explicit
              expiry within service_account_token_rules.max_lifetime_days from creation.
              Existing tokens are not rewritten.

          tags: Up to 10 labels for grouping and filtering tokens, each up to 150 characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/iam/service_accounts/{id}/tokens", id=id),
            body=await async_maybe_transform(
                {
                    "name": name,
                    "expires_at": expires_at,
                    "tags": tags,
                },
                token_create_params.TokenCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TokenCreateResponse,
        )

    async def retrieve(
        self,
        token_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountTokenResponse:
        """
        Returns one token of a service account, without its value.

        Its action is `service_account_tokens.read`. The organization owner can always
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
        if not token_id:
            raise ValueError(f"Expected a non-empty value for `token_id` but received {token_id!r}")
        return await self._get(
            path_template("/iam/service_accounts/{id}/tokens/{token_id}", id=id, token_id=token_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountTokenResponse,
        )

    async def update(
        self,
        token_id: str,
        *,
        id: str,
        name: str | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountTokenResponse:
        """Changes a token's name, its tags, or both.

        A field left out keeps its value. The
        service account must be active.

        Its action is `service_account_tokens.update`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          name: The token's name, unique among the service account's tokens.

          tags: Up to 10 labels for grouping and filtering tokens, each up to 150 characters.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not token_id:
            raise ValueError(f"Expected a non-empty value for `token_id` but received {token_id!r}")
        return await self._patch(
            path_template("/iam/service_accounts/{id}/tokens/{token_id}", id=id, token_id=token_id),
            body=await async_maybe_transform(
                {
                    "name": name,
                    "tags": tags,
                },
                token_update_params.TokenUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountTokenResponse,
        )

    def list(
        self,
        id: str,
        *,
        filter_name_contains: str | Omit = omit,
        filter_status: List[Literal["active", "inactive", "expired"]] | Omit = omit,
        filter_tags_overlaps: SequenceNotStr[str] | Omit = omit,
        filter_used: bool | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[IamServiceAccountToken, AsyncDefaultFlatPagination[IamServiceAccountToken]]:
        """Lists a service account's tokens, newest first, without their values.

        Deleted
        tokens are not listed.

        Its action is `service_account_tokens.read`. The organization owner can always
        call this endpoint. Once the organization has enabled IAM, so can a user whose
        roles allow the action. Service account tokens get `403`.

        Args:
          filter_name_contains: Keeps the tokens whose name contains this text, without regard to case.

          filter_status: Keeps the tokens with these statuses. One value, or several separated by commas.

          filter_tags_overlaps: Keeps the tokens with at least one of these tags. Repeat the parameter for each
              tag.

          filter_used: `true` keeps the tokens that have authenticated a request, and `false` the
              tokens never used.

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
            path_template("/iam/service_accounts/{id}/tokens", id=id),
            page=AsyncDefaultFlatPagination[IamServiceAccountToken],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter_name_contains": filter_name_contains,
                        "filter_status": filter_status,
                        "filter_tags_overlaps": filter_tags_overlaps,
                        "filter_used": filter_used,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    token_list_params.TokenListParams,
                ),
            ),
            model=IamServiceAccountToken,
        )

    async def delete(
        self,
        token_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamServiceAccountTokenResponse:
        """Deletes a token.

        A deleted token no longer authenticates and cannot be activated
        again.

        Its action is `service_account_tokens.delete`. The organization owner can always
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
        if not token_id:
            raise ValueError(f"Expected a non-empty value for `token_id` but received {token_id!r}")
        return await self._delete(
            path_template("/iam/service_accounts/{id}/tokens/{token_id}", id=id, token_id=token_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamServiceAccountTokenResponse,
        )


class TokensResourceWithRawResponse:
    def __init__(self, tokens: TokensResource) -> None:
        self._tokens = tokens

        self.create = to_raw_response_wrapper(
            tokens.create,
        )
        self.retrieve = to_raw_response_wrapper(
            tokens.retrieve,
        )
        self.update = to_raw_response_wrapper(
            tokens.update,
        )
        self.list = to_raw_response_wrapper(
            tokens.list,
        )
        self.delete = to_raw_response_wrapper(
            tokens.delete,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithRawResponse:
        """The credentials a service account authenticates with."""
        return ActionsResourceWithRawResponse(self._tokens.actions)


class AsyncTokensResourceWithRawResponse:
    def __init__(self, tokens: AsyncTokensResource) -> None:
        self._tokens = tokens

        self.create = async_to_raw_response_wrapper(
            tokens.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            tokens.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            tokens.update,
        )
        self.list = async_to_raw_response_wrapper(
            tokens.list,
        )
        self.delete = async_to_raw_response_wrapper(
            tokens.delete,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithRawResponse:
        """The credentials a service account authenticates with."""
        return AsyncActionsResourceWithRawResponse(self._tokens.actions)


class TokensResourceWithStreamingResponse:
    def __init__(self, tokens: TokensResource) -> None:
        self._tokens = tokens

        self.create = to_streamed_response_wrapper(
            tokens.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            tokens.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            tokens.update,
        )
        self.list = to_streamed_response_wrapper(
            tokens.list,
        )
        self.delete = to_streamed_response_wrapper(
            tokens.delete,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithStreamingResponse:
        """The credentials a service account authenticates with."""
        return ActionsResourceWithStreamingResponse(self._tokens.actions)


class AsyncTokensResourceWithStreamingResponse:
    def __init__(self, tokens: AsyncTokensResource) -> None:
        self._tokens = tokens

        self.create = async_to_streamed_response_wrapper(
            tokens.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            tokens.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            tokens.update,
        )
        self.list = async_to_streamed_response_wrapper(
            tokens.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            tokens.delete,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithStreamingResponse:
        """The credentials a service account authenticates with."""
        return AsyncActionsResourceWithStreamingResponse(self._tokens.actions)
