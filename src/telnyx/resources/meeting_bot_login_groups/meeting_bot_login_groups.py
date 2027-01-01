# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from .logins import (
    LoginsResource,
    AsyncLoginsResource,
    LoginsResourceWithRawResponse,
    AsyncLoginsResourceWithRawResponse,
    LoginsResourceWithStreamingResponse,
    AsyncLoginsResourceWithStreamingResponse,
)
from ...types import meeting_bot_login_group_create_params
from ..._types import Body, Query, Headers, NoneType, NotGiven, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.meeting_bot_login_group_response import MeetingBotLoginGroupResponse
from ...types.meeting_bot_login_group_list_response import MeetingBotLoginGroupListResponse

__all__ = ["MeetingBotLoginGroupsResource", "AsyncMeetingBotLoginGroupsResource"]


class MeetingBotLoginGroupsResource(SyncAPIResource):
    """
    Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
    """

    @cached_property
    def logins(self) -> LoginsResource:
        """
        Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
        """
        return LoginsResource(self._client)

    @cached_property
    def with_raw_response(self) -> MeetingBotLoginGroupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return MeetingBotLoginGroupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MeetingBotLoginGroupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return MeetingBotLoginGroupsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        platform: Literal["google_meet", "teams"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MeetingBotLoginGroupResponse:
        """Create an empty group of bot accounts for one meeting platform.

        Add accounts
        with [Add a login](/api-reference/meeting-bot-login-groups/add-a-login), then
        reference the group in `sign_in.login_group_id` when creating a meeting session.
        An account can hold up to 50 login groups.

        Args:
          name: Letters, digits, spaces, and underscores, with at least one letter or digit.
              Unique per platform within the account.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/meeting_bot_login_groups",
            body=maybe_transform(
                {
                    "name": name,
                    "platform": platform,
                },
                meeting_bot_login_group_create_params.MeetingBotLoginGroupCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MeetingBotLoginGroupResponse,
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
    ) -> MeetingBotLoginGroupResponse:
        """Retrieve a login group with the sign-in status of each login.

        A group owned by
        another account returns `404`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/meeting_bot_login_groups/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MeetingBotLoginGroupResponse,
        )

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MeetingBotLoginGroupListResponse:
        """List the authenticated account's login groups and their logins."""
        return self._get(
            "/meeting_bot_login_groups",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MeetingBotLoginGroupListResponse,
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
    ) -> None:
        """Delete a login group and all of its logins.

        New sessions can no longer reference
        the group.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/meeting_bot_login_groups/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncMeetingBotLoginGroupsResource(AsyncAPIResource):
    """
    Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
    """

    @cached_property
    def logins(self) -> AsyncLoginsResource:
        """
        Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
        """
        return AsyncLoginsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncMeetingBotLoginGroupsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMeetingBotLoginGroupsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMeetingBotLoginGroupsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncMeetingBotLoginGroupsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        platform: Literal["google_meet", "teams"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MeetingBotLoginGroupResponse:
        """Create an empty group of bot accounts for one meeting platform.

        Add accounts
        with [Add a login](/api-reference/meeting-bot-login-groups/add-a-login), then
        reference the group in `sign_in.login_group_id` when creating a meeting session.
        An account can hold up to 50 login groups.

        Args:
          name: Letters, digits, spaces, and underscores, with at least one letter or digit.
              Unique per platform within the account.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/meeting_bot_login_groups",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "platform": platform,
                },
                meeting_bot_login_group_create_params.MeetingBotLoginGroupCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MeetingBotLoginGroupResponse,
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
    ) -> MeetingBotLoginGroupResponse:
        """Retrieve a login group with the sign-in status of each login.

        A group owned by
        another account returns `404`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/meeting_bot_login_groups/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MeetingBotLoginGroupResponse,
        )

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MeetingBotLoginGroupListResponse:
        """List the authenticated account's login groups and their logins."""
        return await self._get(
            "/meeting_bot_login_groups",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MeetingBotLoginGroupListResponse,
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
    ) -> None:
        """Delete a login group and all of its logins.

        New sessions can no longer reference
        the group.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/meeting_bot_login_groups/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class MeetingBotLoginGroupsResourceWithRawResponse:
    def __init__(self, meeting_bot_login_groups: MeetingBotLoginGroupsResource) -> None:
        self._meeting_bot_login_groups = meeting_bot_login_groups

        self.create = to_raw_response_wrapper(
            meeting_bot_login_groups.create,
        )
        self.retrieve = to_raw_response_wrapper(
            meeting_bot_login_groups.retrieve,
        )
        self.list = to_raw_response_wrapper(
            meeting_bot_login_groups.list,
        )
        self.delete = to_raw_response_wrapper(
            meeting_bot_login_groups.delete,
        )

    @cached_property
    def logins(self) -> LoginsResourceWithRawResponse:
        """
        Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
        """
        return LoginsResourceWithRawResponse(self._meeting_bot_login_groups.logins)


class AsyncMeetingBotLoginGroupsResourceWithRawResponse:
    def __init__(self, meeting_bot_login_groups: AsyncMeetingBotLoginGroupsResource) -> None:
        self._meeting_bot_login_groups = meeting_bot_login_groups

        self.create = async_to_raw_response_wrapper(
            meeting_bot_login_groups.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            meeting_bot_login_groups.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            meeting_bot_login_groups.list,
        )
        self.delete = async_to_raw_response_wrapper(
            meeting_bot_login_groups.delete,
        )

    @cached_property
    def logins(self) -> AsyncLoginsResourceWithRawResponse:
        """
        Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
        """
        return AsyncLoginsResourceWithRawResponse(self._meeting_bot_login_groups.logins)


class MeetingBotLoginGroupsResourceWithStreamingResponse:
    def __init__(self, meeting_bot_login_groups: MeetingBotLoginGroupsResource) -> None:
        self._meeting_bot_login_groups = meeting_bot_login_groups

        self.create = to_streamed_response_wrapper(
            meeting_bot_login_groups.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            meeting_bot_login_groups.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            meeting_bot_login_groups.list,
        )
        self.delete = to_streamed_response_wrapper(
            meeting_bot_login_groups.delete,
        )

    @cached_property
    def logins(self) -> LoginsResourceWithStreamingResponse:
        """
        Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
        """
        return LoginsResourceWithStreamingResponse(self._meeting_bot_login_groups.logins)


class AsyncMeetingBotLoginGroupsResourceWithStreamingResponse:
    def __init__(self, meeting_bot_login_groups: AsyncMeetingBotLoginGroupsResource) -> None:
        self._meeting_bot_login_groups = meeting_bot_login_groups

        self.create = async_to_streamed_response_wrapper(
            meeting_bot_login_groups.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            meeting_bot_login_groups.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            meeting_bot_login_groups.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            meeting_bot_login_groups.delete,
        )

    @cached_property
    def logins(self) -> AsyncLoginsResourceWithStreamingResponse:
        """
        Manage the customer-owned Google Meet and Teams accounts that signed-in bots join as.
        """
        return AsyncLoginsResourceWithStreamingResponse(self._meeting_bot_login_groups.logins)
