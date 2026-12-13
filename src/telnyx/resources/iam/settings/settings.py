# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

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
from ...._utils import maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....types.iam import setting_patch_all_params
from ...._base_client import make_request_options
from ....types.iam.iam_settings_response import IamSettingsResponse
from ....types.iam.iam_v2_api_key_rules_param import IamV2APIKeyRulesParam
from ....types.iam.iam_service_account_token_rules_param import IamServiceAccountTokenRulesParam

__all__ = ["SettingsResource", "AsyncSettingsResource"]


class SettingsResource(SyncAPIResource):
    """Whether the organization has enabled IAM."""

    @cached_property
    def actions(self) -> ActionsResource:
        """Whether the organization has enabled IAM."""
        return ActionsResource(self._client)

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
        """
        Returns IAM enablement and the organization's API-key and service account token
        rules. An organization starts with IAM disabled, and `updated_at` is `null`
        until its settings are first changed.

        Rules apply when IAM is enabled and enforcement is active. API-key lifetime caps
        apply on creation and user updates; service account token lifetime caps apply on
        creation only. Existing credentials are not rewritten.

        Its action is `iam_settings.read`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.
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
        service_account_token_rules: IamServiceAccountTokenRulesParam | Omit = omit,
        v2_api_key_rules: IamV2APIKeyRulesParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamSettingsResponse:
        """
        Updates IAM enablement and the organization's API-key and service account token
        rules.

        Once IAM is enabled, the roles granted to each user, group, and service account
        decide what it may do, and a user or a service account without a grant is
        refused every action. A user signed in with a session or an OAuth token always
        keeps seven actions that no role can remove: `account_levels.read`,
        `in_app_notification.read`, `organization.read`, `self.read`, `self.update`,
        `whoami.read`, and `workspace.read`. The organization owner holds no roles and
        is never refused for a missing grant. Once IAM is on, a scope on one of the
        owner's own API keys still narrows that key.

        While IAM is disabled, grants, API key scopes, and credential rules change
        nothing, and users and service accounts keep their existing permissions. Roles,
        grants, scopes, and rules stay as they are, so IAM can be enabled again without
        rewriting them. Omitted fields keep their current values; setting a lifetime cap
        to `null` clears it. Existing credentials are not rewritten. A change applies to
        new requests within five seconds.

        Its action is `iam_settings.update`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          enabled: `true` enables IAM for the organization, and `false` disables it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._patch(
            "/iam/settings",
            body=maybe_transform(
                {
                    "enabled": enabled,
                    "service_account_token_rules": service_account_token_rules,
                    "v2_api_key_rules": v2_api_key_rules,
                },
                setting_patch_all_params.SettingPatchAllParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamSettingsResponse,
        )


class AsyncSettingsResource(AsyncAPIResource):
    """Whether the organization has enabled IAM."""

    @cached_property
    def actions(self) -> AsyncActionsResource:
        """Whether the organization has enabled IAM."""
        return AsyncActionsResource(self._client)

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
        """
        Returns IAM enablement and the organization's API-key and service account token
        rules. An organization starts with IAM disabled, and `updated_at` is `null`
        until its settings are first changed.

        Rules apply when IAM is enabled and enforcement is active. API-key lifetime caps
        apply on creation and user updates; service account token lifetime caps apply on
        creation only. Existing credentials are not rewritten.

        Its action is `iam_settings.read`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.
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
        service_account_token_rules: IamServiceAccountTokenRulesParam | Omit = omit,
        v2_api_key_rules: IamV2APIKeyRulesParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamSettingsResponse:
        """
        Updates IAM enablement and the organization's API-key and service account token
        rules.

        Once IAM is enabled, the roles granted to each user, group, and service account
        decide what it may do, and a user or a service account without a grant is
        refused every action. A user signed in with a session or an OAuth token always
        keeps seven actions that no role can remove: `account_levels.read`,
        `in_app_notification.read`, `organization.read`, `self.read`, `self.update`,
        `whoami.read`, and `workspace.read`. The organization owner holds no roles and
        is never refused for a missing grant. Once IAM is on, a scope on one of the
        owner's own API keys still narrows that key.

        While IAM is disabled, grants, API key scopes, and credential rules change
        nothing, and users and service accounts keep their existing permissions. Roles,
        grants, scopes, and rules stay as they are, so IAM can be enabled again without
        rewriting them. Omitted fields keep their current values; setting a lifetime cap
        to `null` clears it. Existing credentials are not rewritten. A change applies to
        new requests within five seconds.

        Its action is `iam_settings.update`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          enabled: `true` enables IAM for the organization, and `false` disables it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._patch(
            "/iam/settings",
            body=await async_maybe_transform(
                {
                    "enabled": enabled,
                    "service_account_token_rules": service_account_token_rules,
                    "v2_api_key_rules": v2_api_key_rules,
                },
                setting_patch_all_params.SettingPatchAllParams,
            ),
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

    @cached_property
    def actions(self) -> ActionsResourceWithRawResponse:
        """Whether the organization has enabled IAM."""
        return ActionsResourceWithRawResponse(self._settings.actions)


class AsyncSettingsResourceWithRawResponse:
    def __init__(self, settings: AsyncSettingsResource) -> None:
        self._settings = settings

        self.list = async_to_raw_response_wrapper(
            settings.list,
        )
        self.patch_all = async_to_raw_response_wrapper(
            settings.patch_all,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithRawResponse:
        """Whether the organization has enabled IAM."""
        return AsyncActionsResourceWithRawResponse(self._settings.actions)


class SettingsResourceWithStreamingResponse:
    def __init__(self, settings: SettingsResource) -> None:
        self._settings = settings

        self.list = to_streamed_response_wrapper(
            settings.list,
        )
        self.patch_all = to_streamed_response_wrapper(
            settings.patch_all,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithStreamingResponse:
        """Whether the organization has enabled IAM."""
        return ActionsResourceWithStreamingResponse(self._settings.actions)


class AsyncSettingsResourceWithStreamingResponse:
    def __init__(self, settings: AsyncSettingsResource) -> None:
        self._settings = settings

        self.list = async_to_streamed_response_wrapper(
            settings.list,
        )
        self.patch_all = async_to_streamed_response_wrapper(
            settings.patch_all,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithStreamingResponse:
        """Whether the organization has enabled IAM."""
        return AsyncActionsResourceWithStreamingResponse(self._settings.actions)
