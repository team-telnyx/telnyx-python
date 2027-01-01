# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import overload

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, required_args, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.meeting_bot_login_groups import login_create_params
from ...types.meeting_bot_login_groups.login_create_response import LoginCreateResponse

__all__ = ["LoginsResource", "AsyncLoginsResource"]


class LoginsResource(SyncAPIResource):
    """
    Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
    """

    @cached_property
    def with_raw_response(self) -> LoginsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return LoginsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> LoginsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return LoginsResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        id: str,
        *,
        email: str,
        password: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LoginCreateResponse:
        """
        Add a bot account to a login group, or replace the secret of an address already
        in the group. Teams logins take `email` and `password`; Google Meet logins take
        `email`, `certificate`, and `private_key`. Secrets are stored encrypted and
        never returned. A group holds up to 100 logins.

        Args:
          email: Microsoft 365 work account address.

          password: The account's password, on a single line. The account must not require
              multi-factor authentication.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        id: str,
        *,
        certificate: str,
        email: str,
        private_key: str,
        workspace_domain: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LoginCreateResponse:
        """
        Add a bot account to a login group, or replace the secret of an address already
        in the group. Teams logins take `email` and `password`; Google Meet logins take
        `email`, `certificate`, and `private_key`. Secrets are stored encrypted and
        never returned. A group holds up to 100 logins.

        Args:
          certificate: PEM X.509 certificate uploaded as the verification certificate of the Workspace
              single sign-on profile.

          email: Google Workspace user address.

          private_key: PEM RSA private key matching `certificate`, used to sign the SAML response for
              this user.

          workspace_domain: Workspace domain used as the SAML issuer. Defaults to the domain of `email`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["email", "password"], ["certificate", "email", "private_key"])
    def create(
        self,
        id: str,
        *,
        email: str,
        password: str | Omit = omit,
        certificate: str | Omit = omit,
        private_key: str | Omit = omit,
        workspace_domain: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LoginCreateResponse:
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/meeting_bot_login_groups/{id}/logins", id=id),
            body=maybe_transform(
                {
                    "email": email,
                    "password": password,
                    "certificate": certificate,
                    "private_key": private_key,
                    "workspace_domain": workspace_domain,
                },
                login_create_params.LoginCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LoginCreateResponse,
        )

    def delete(
        self,
        login_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Remove one bot account from a login group.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not login_id:
            raise ValueError(f"Expected a non-empty value for `login_id` but received {login_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/meeting_bot_login_groups/{id}/logins/{login_id}", id=id, login_id=login_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncLoginsResource(AsyncAPIResource):
    """
    Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
    """

    @cached_property
    def with_raw_response(self) -> AsyncLoginsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncLoginsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncLoginsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncLoginsResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        id: str,
        *,
        email: str,
        password: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LoginCreateResponse:
        """
        Add a bot account to a login group, or replace the secret of an address already
        in the group. Teams logins take `email` and `password`; Google Meet logins take
        `email`, `certificate`, and `private_key`. Secrets are stored encrypted and
        never returned. A group holds up to 100 logins.

        Args:
          email: Microsoft 365 work account address.

          password: The account's password, on a single line. The account must not require
              multi-factor authentication.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        id: str,
        *,
        certificate: str,
        email: str,
        private_key: str,
        workspace_domain: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LoginCreateResponse:
        """
        Add a bot account to a login group, or replace the secret of an address already
        in the group. Teams logins take `email` and `password`; Google Meet logins take
        `email`, `certificate`, and `private_key`. Secrets are stored encrypted and
        never returned. A group holds up to 100 logins.

        Args:
          certificate: PEM X.509 certificate uploaded as the verification certificate of the Workspace
              single sign-on profile.

          email: Google Workspace user address.

          private_key: PEM RSA private key matching `certificate`, used to sign the SAML response for
              this user.

          workspace_domain: Workspace domain used as the SAML issuer. Defaults to the domain of `email`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["email", "password"], ["certificate", "email", "private_key"])
    async def create(
        self,
        id: str,
        *,
        email: str,
        password: str | Omit = omit,
        certificate: str | Omit = omit,
        private_key: str | Omit = omit,
        workspace_domain: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LoginCreateResponse:
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/meeting_bot_login_groups/{id}/logins", id=id),
            body=await async_maybe_transform(
                {
                    "email": email,
                    "password": password,
                    "certificate": certificate,
                    "private_key": private_key,
                    "workspace_domain": workspace_domain,
                },
                login_create_params.LoginCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LoginCreateResponse,
        )

    async def delete(
        self,
        login_id: str,
        *,
        id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Remove one bot account from a login group.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        if not login_id:
            raise ValueError(f"Expected a non-empty value for `login_id` but received {login_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/meeting_bot_login_groups/{id}/logins/{login_id}", id=id, login_id=login_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class LoginsResourceWithRawResponse:
    def __init__(self, logins: LoginsResource) -> None:
        self._logins = logins

        self.create = to_raw_response_wrapper(
            logins.create,
        )
        self.delete = to_raw_response_wrapper(
            logins.delete,
        )


class AsyncLoginsResourceWithRawResponse:
    def __init__(self, logins: AsyncLoginsResource) -> None:
        self._logins = logins

        self.create = async_to_raw_response_wrapper(
            logins.create,
        )
        self.delete = async_to_raw_response_wrapper(
            logins.delete,
        )


class LoginsResourceWithStreamingResponse:
    def __init__(self, logins: LoginsResource) -> None:
        self._logins = logins

        self.create = to_streamed_response_wrapper(
            logins.create,
        )
        self.delete = to_streamed_response_wrapper(
            logins.delete,
        )


class AsyncLoginsResourceWithStreamingResponse:
    def __init__(self, logins: AsyncLoginsResource) -> None:
        self._logins = logins

        self.create = async_to_streamed_response_wrapper(
            logins.create,
        )
        self.delete = async_to_streamed_response_wrapper(
            logins.delete,
        )
