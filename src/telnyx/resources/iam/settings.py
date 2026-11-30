# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.iam import setting_patch_all_params
from ..._base_client import make_request_options
from ...types.iam.iam_settings_response import IamSettingsResponse

__all__ = ["SettingsResource", "AsyncSettingsResource"]


class SettingsResource(SyncAPIResource):
    """Whether the organization has enabled IAM."""

    @cached_property
    def with_raw_response(self) -> SettingsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return SettingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SettingsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return SettingsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamSettingsResponse:
        """Returns whether the organization has enabled IAM.

        An organization starts with
        IAM disabled, and `updated_at` is `null` until its settings are first changed.

        Only the organization owner can call this endpoint. Its action is
        `iam_settings.read`. Other users and service account tokens get `403`.
        """
        return self._get(
            "/iam/settings",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamSettingsResponse,
        )

    def patch_all(
        self,
        *,
        enabled: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamSettingsResponse:
        """
        Enables or disables IAM for the organization.

        Once IAM is enabled, the roles granted to each user and service account decide
        what it may do, and a user or a service account without a grant is refused every
        action. A user signed in with a session or an OAuth token always keeps seven
        actions that no role can remove: `account_levels.read`,
        `in_app_notification.read`, `organization.read`, `self.read`, `self.update`,
        `whoami.read`, and `workspace.read`. The organization owner holds no roles and
        is never refused for a missing grant. Once IAM is on, a scope on one of the
        owner's own API keys still narrows that key.

        While IAM is disabled, grants and API key scopes change nothing, and users and
        service accounts keep their existing permissions. Roles, grants, and scopes stay
        as they are, so IAM can be enabled again without rewriting them. A change
        applies to new requests within five seconds.

        Only the organization owner can call this endpoint. Its action is
        `iam_settings.update`. Other users and service account tokens get `403`.

        Args:
          enabled: `true` enables IAM for the organization, and `false` disables it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._patch(
            "/iam/settings",
            body=maybe_transform({"enabled": enabled}, setting_patch_all_params.SettingPatchAllParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamSettingsResponse,
        )


class AsyncSettingsResource(AsyncAPIResource):
    """Whether the organization has enabled IAM."""

    @cached_property
    def with_raw_response(self) -> AsyncSettingsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSettingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSettingsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncSettingsResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamSettingsResponse:
        """Returns whether the organization has enabled IAM.

        An organization starts with
        IAM disabled, and `updated_at` is `null` until its settings are first changed.

        Only the organization owner can call this endpoint. Its action is
        `iam_settings.read`. Other users and service account tokens get `403`.
        """
        return await self._get(
            "/iam/settings",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamSettingsResponse,
        )

    async def patch_all(
        self,
        *,
        enabled: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamSettingsResponse:
        """
        Enables or disables IAM for the organization.

        Once IAM is enabled, the roles granted to each user and service account decide
        what it may do, and a user or a service account without a grant is refused every
        action. A user signed in with a session or an OAuth token always keeps seven
        actions that no role can remove: `account_levels.read`,
        `in_app_notification.read`, `organization.read`, `self.read`, `self.update`,
        `whoami.read`, and `workspace.read`. The organization owner holds no roles and
        is never refused for a missing grant. Once IAM is on, a scope on one of the
        owner's own API keys still narrows that key.

        While IAM is disabled, grants and API key scopes change nothing, and users and
        service accounts keep their existing permissions. Roles, grants, and scopes stay
        as they are, so IAM can be enabled again without rewriting them. A change
        applies to new requests within five seconds.

        Only the organization owner can call this endpoint. Its action is
        `iam_settings.update`. Other users and service account tokens get `403`.

        Args:
          enabled: `true` enables IAM for the organization, and `false` disables it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._patch(
            "/iam/settings",
            body=await async_maybe_transform({"enabled": enabled}, setting_patch_all_params.SettingPatchAllParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamSettingsResponse,
        )


class SettingsResourceWithRawResponse:
    def __init__(self, settings: SettingsResource) -> None:
        self._settings = settings

        self.list = to_raw_response_wrapper(
            settings.list,
        )
        self.patch_all = to_raw_response_wrapper(
            settings.patch_all,
        )


class AsyncSettingsResourceWithRawResponse:
    def __init__(self, settings: AsyncSettingsResource) -> None:
        self._settings = settings

        self.list = async_to_raw_response_wrapper(
            settings.list,
        )
        self.patch_all = async_to_raw_response_wrapper(
            settings.patch_all,
        )


class SettingsResourceWithStreamingResponse:
    def __init__(self, settings: SettingsResource) -> None:
        self._settings = settings

        self.list = to_streamed_response_wrapper(
            settings.list,
        )
        self.patch_all = to_streamed_response_wrapper(
            settings.patch_all,
        )


class AsyncSettingsResourceWithStreamingResponse:
    def __init__(self, settings: AsyncSettingsResource) -> None:
        self._settings = settings

        self.list = async_to_streamed_response_wrapper(
            settings.list,
        )
        self.patch_all = async_to_streamed_response_wrapper(
            settings.patch_all,
        )
