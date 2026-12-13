# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from .grants import (
    GrantsResource,
    AsyncGrantsResource,
    GrantsResourceWithRawResponse,
    AsyncGrantsResourceWithRawResponse,
    GrantsResourceWithStreamingResponse,
    AsyncGrantsResourceWithStreamingResponse,
)
from ...types import iam_explain_params, iam_simulate_params, iam_retrieve_access_logs_params
from .actions import (
    ActionsResource,
    AsyncActionsResource,
    ActionsResourceWithRawResponse,
    AsyncActionsResourceWithRawResponse,
    ActionsResourceWithStreamingResponse,
    AsyncActionsResourceWithStreamingResponse,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .roles.roles import (
    RolesResource,
    AsyncRolesResource,
    RolesResourceWithRawResponse,
    AsyncRolesResourceWithRawResponse,
    RolesResourceWithStreamingResponse,
    AsyncRolesResourceWithStreamingResponse,
)
from ..._base_client import make_request_options
from .api_keys.api_keys import (
    APIKeysResource,
    AsyncAPIKeysResource,
    APIKeysResourceWithRawResponse,
    AsyncAPIKeysResourceWithRawResponse,
    APIKeysResourceWithStreamingResponse,
    AsyncAPIKeysResourceWithStreamingResponse,
)
from .settings.settings import (
    SettingsResource,
    AsyncSettingsResource,
    SettingsResourceWithRawResponse,
    AsyncSettingsResourceWithRawResponse,
    SettingsResourceWithStreamingResponse,
    AsyncSettingsResourceWithStreamingResponse,
)
from .guardrail.guardrail import (
    GuardrailResource,
    AsyncGuardrailResource,
    GuardrailResourceWithRawResponse,
    AsyncGuardrailResourceWithRawResponse,
    GuardrailResourceWithStreamingResponse,
    AsyncGuardrailResourceWithStreamingResponse,
)
from ...types.iam_explain_response import IamExplainResponse
from ...types.iam_simulate_response import IamSimulateResponse
from .service_accounts.service_accounts import (
    ServiceAccountsResource,
    AsyncServiceAccountsResource,
    ServiceAccountsResourceWithRawResponse,
    AsyncServiceAccountsResourceWithRawResponse,
    ServiceAccountsResourceWithStreamingResponse,
    AsyncServiceAccountsResourceWithStreamingResponse,
)
from ...types.iam_retrieve_access_logs_response import IamRetrieveAccessLogsResponse

__all__ = ["IamResource", "AsyncIamResource"]


class IamResource(SyncAPIResource):
    @cached_property
    def actions(self) -> ActionsResource:
        """The catalog of actions that routes declare and statements allow or deny."""
        return ActionsResource(self._client)

    @cached_property
    def api_keys(self) -> APIKeysResource:
        """The API keys of every user of the organization, the owner's included."""
        return APIKeysResource(self._client)

    @cached_property
    def grants(self) -> GrantsResource:
        """Which users and service accounts hold which roles."""
        return GrantsResource(self._client)

    @cached_property
    def roles(self) -> RolesResource:
        """
        Named sets of statements that the organization gives to users and service accounts with grants.
        """
        return RolesResource(self._client)

    @cached_property
    def service_accounts(self) -> ServiceAccountsResource:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return ServiceAccountsResource(self._client)

    @cached_property
    def settings(self) -> SettingsResource:
        """Whether the organization has enabled IAM."""
        return SettingsResource(self._client)

    @cached_property
    def guardrail(self) -> GuardrailResource:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return GuardrailResource(self._client)

    @cached_property
    def with_raw_response(self) -> IamResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return IamResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IamResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return IamResourceWithStreamingResponse(self)

    def explain(
        self,
        *,
        action: str,
        auth_method: Literal["v2_api_key", "oauth2", "service_account_token", "workload_identity_token"],
        principal_id: str,
        principal_type: Literal["user", "service_account"],
        ip: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamExplainResponse:
        """
        Returns what IAM decides for one action and one user or service account of the
        organization, from the principal's current grants, with the roles behind the
        decision. Nothing is changed.

        The action is an exact action ID, and a wildcard or an unknown action answers
        `422`. Explain decides for the principal, not for a credential, so it does not
        apply an API key's scope. While the organization has enabled IAM, explain
        applies the organization's guardrail, to the owner too. For a user other than
        the owner and one of the seven actions a signed-in user always keeps, it answers
        `allow` whether or not IAM is enabled. Explain does not check that the principal
        exists, so an unknown ID is decided like a principal without grants.

        Its action is `iam.explain`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          action: An exact action ID from the catalog. A wildcard is refused.

          auth_method: Authentication method of the hypothetical request. Actual API-key scopes are not
              evaluated.

          principal_id: The ID of the user or service account to decide for.

          principal_type: Whether the principal is a user or a service account.

          ip: The client IPv4 or IPv6 address to decide for, without a CIDR prefix. Without
              it, a matching statement with an IP condition counts as a deny.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/iam/explain",
            body=maybe_transform(
                {
                    "action": action,
                    "auth_method": auth_method,
                    "principal_id": principal_id,
                    "principal_type": principal_type,
                    "ip": ip,
                },
                iam_explain_params.IamExplainParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamExplainResponse,
        )

    def retrieve_access_logs(
        self,
        *,
        end_time: Union[str, datetime] | Omit = omit,
        filter_action: SequenceNotStr[str] | Omit = omit,
        filter_cred_id: SequenceNotStr[str] | Omit = omit,
        filter_decision_reason: SequenceNotStr[str] | Omit = omit,
        filter_decision: Literal["allow", "deny"] | Omit = omit,
        filter_request_id: SequenceNotStr[str] | Omit = omit,
        filter_role_id: SequenceNotStr[str] | Omit = omit,
        filter_service_account_id: SequenceNotStr[str] | Omit = omit,
        filter_user_id: SequenceNotStr[str] | Omit = omit,
        page_after: str | Omit = omit,
        page_size: int | Omit = omit,
        start_time: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamRetrieveAccessLogsResponse:
        """
        Lists the organization's requests that IAM allowed or denied, oldest first, with
        the action each needed, the decision, the reason, and the roles behind it.
        Requests IAM does not decide are not listed. The organization owner's requests
        appear only when IAM refuses them, and an organization that has not enabled IAM
        has entries only for the seven actions a signed-in user always keeps, apart from
        requests sent into it from a manager organization.

        A request sent into a managed organization with `X-Managed-Account-Id` is
        decided for its sender but listed in the managed organization's access logs,
        with the managed organization's ID as `user_id`. For such a request, the
        sender's organization lists only a refused `managed_account.impersonate`.

        The time range runs from `start_time` to `end_time` and spans at most 14 days.
        `end_time` defaults to now, and `start_time` to 14 days before `end_time`. Pages
        hold up to 500 entries, 249 by default. Pass `metadata.cursors.after` as
        `page[after]` to get the next page.

        Its action is `iam_access_logs.read`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          end_time: The end of the time range, in ISO 8601. Defaults to now.

          filter_action: Keeps the entries for these actions. One value, or several separated by commas.

          filter_cred_id: Keeps the requests made with these credentials, such as an API key ID. One
              value, or several separated by commas.

          filter_decision_reason: Keeps the entries with these reasons. One value, or several separated by commas.

          filter_decision: Keeps the allowed or the refused requests.

          filter_request_id: Keeps the entries of these requests. One value, or several separated by commas.

          filter_role_id: Keeps the entries where these roles allowed or denied the request. One value, or
              several separated by commas.

          filter_service_account_id: Keeps the requests of these service accounts. One value, or several separated by
              commas.

          filter_user_id: Keeps the requests of these users. One value, or several separated by commas.

          page_after: The cursor of the next page, from `metadata.cursors.after`.

          page_size: The number of entries per page.

          start_time: The start of the time range, in ISO 8601. Defaults to 14 days before `end_time`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/iam/access_logs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "end_time": end_time,
                        "filter_action": filter_action,
                        "filter_cred_id": filter_cred_id,
                        "filter_decision_reason": filter_decision_reason,
                        "filter_decision": filter_decision,
                        "filter_request_id": filter_request_id,
                        "filter_role_id": filter_role_id,
                        "filter_service_account_id": filter_service_account_id,
                        "filter_user_id": filter_user_id,
                        "page_after": page_after,
                        "page_size": page_size,
                        "start_time": start_time,
                    },
                    iam_retrieve_access_logs_params.IamRetrieveAccessLogsParams,
                ),
            ),
            cast_to=IamRetrieveAccessLogsResponse,
        )

    def simulate(
        self,
        *,
        principal_id: str,
        principal_type: Literal["user", "service_account"],
        requests: Iterable[iam_simulate_params.Request],
        with_role_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamSimulateResponse:
        """
        Decides a list of requests for a user or a service account as if it held exactly
        the given roles instead of its current grants, whether or not the organization
        has enabled IAM. Nothing is changed, so this is how a role is tested before it
        is granted. One decision comes back per request, in the same order.

        A simulate names 1 to 10 roles of the organization and 1 to 50 requests, each an
        exact action ID. A role of another organization, a wildcard, or an unknown
        action answers `422`. Simulate decides from the given roles only, so it applies
        neither an API key's scope nor the actions a signed-in user always keeps. It
        applies the organization's guardrail whether or not IAM is enabled, to the owner
        too. The organization owner holds no roles, so the given roles do not change the
        owner's decisions.

        Its action is `iam.simulate`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          principal_id: The ID of the user or service account to decide for.

          principal_type: Whether the principal is a user or a service account.

          requests: The requests to decide.

          with_role_ids: The roles of the organization to decide with, in place of the principal's
              grants. Duplicates are removed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/iam/simulate",
            body=maybe_transform(
                {
                    "principal_id": principal_id,
                    "principal_type": principal_type,
                    "requests": requests,
                    "with_role_ids": with_role_ids,
                },
                iam_simulate_params.IamSimulateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamSimulateResponse,
        )


class AsyncIamResource(AsyncAPIResource):
    @cached_property
    def actions(self) -> AsyncActionsResource:
        """The catalog of actions that routes declare and statements allow or deny."""
        return AsyncActionsResource(self._client)

    @cached_property
    def api_keys(self) -> AsyncAPIKeysResource:
        """The API keys of every user of the organization, the owner's included."""
        return AsyncAPIKeysResource(self._client)

    @cached_property
    def grants(self) -> AsyncGrantsResource:
        """Which users and service accounts hold which roles."""
        return AsyncGrantsResource(self._client)

    @cached_property
    def roles(self) -> AsyncRolesResource:
        """
        Named sets of statements that the organization gives to users and service accounts with grants.
        """
        return AsyncRolesResource(self._client)

    @cached_property
    def service_accounts(self) -> AsyncServiceAccountsResource:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return AsyncServiceAccountsResource(self._client)

    @cached_property
    def settings(self) -> AsyncSettingsResource:
        """Whether the organization has enabled IAM."""
        return AsyncSettingsResource(self._client)

    @cached_property
    def guardrail(self) -> AsyncGuardrailResource:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return AsyncGuardrailResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncIamResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncIamResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIamResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncIamResourceWithStreamingResponse(self)

    async def explain(
        self,
        *,
        action: str,
        auth_method: Literal["v2_api_key", "oauth2", "service_account_token", "workload_identity_token"],
        principal_id: str,
        principal_type: Literal["user", "service_account"],
        ip: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamExplainResponse:
        """
        Returns what IAM decides for one action and one user or service account of the
        organization, from the principal's current grants, with the roles behind the
        decision. Nothing is changed.

        The action is an exact action ID, and a wildcard or an unknown action answers
        `422`. Explain decides for the principal, not for a credential, so it does not
        apply an API key's scope. While the organization has enabled IAM, explain
        applies the organization's guardrail, to the owner too. For a user other than
        the owner and one of the seven actions a signed-in user always keeps, it answers
        `allow` whether or not IAM is enabled. Explain does not check that the principal
        exists, so an unknown ID is decided like a principal without grants.

        Its action is `iam.explain`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          action: An exact action ID from the catalog. A wildcard is refused.

          auth_method: Authentication method of the hypothetical request. Actual API-key scopes are not
              evaluated.

          principal_id: The ID of the user or service account to decide for.

          principal_type: Whether the principal is a user or a service account.

          ip: The client IPv4 or IPv6 address to decide for, without a CIDR prefix. Without
              it, a matching statement with an IP condition counts as a deny.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/iam/explain",
            body=await async_maybe_transform(
                {
                    "action": action,
                    "auth_method": auth_method,
                    "principal_id": principal_id,
                    "principal_type": principal_type,
                    "ip": ip,
                },
                iam_explain_params.IamExplainParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamExplainResponse,
        )

    async def retrieve_access_logs(
        self,
        *,
        end_time: Union[str, datetime] | Omit = omit,
        filter_action: SequenceNotStr[str] | Omit = omit,
        filter_cred_id: SequenceNotStr[str] | Omit = omit,
        filter_decision_reason: SequenceNotStr[str] | Omit = omit,
        filter_decision: Literal["allow", "deny"] | Omit = omit,
        filter_request_id: SequenceNotStr[str] | Omit = omit,
        filter_role_id: SequenceNotStr[str] | Omit = omit,
        filter_service_account_id: SequenceNotStr[str] | Omit = omit,
        filter_user_id: SequenceNotStr[str] | Omit = omit,
        page_after: str | Omit = omit,
        page_size: int | Omit = omit,
        start_time: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamRetrieveAccessLogsResponse:
        """
        Lists the organization's requests that IAM allowed or denied, oldest first, with
        the action each needed, the decision, the reason, and the roles behind it.
        Requests IAM does not decide are not listed. The organization owner's requests
        appear only when IAM refuses them, and an organization that has not enabled IAM
        has entries only for the seven actions a signed-in user always keeps, apart from
        requests sent into it from a manager organization.

        A request sent into a managed organization with `X-Managed-Account-Id` is
        decided for its sender but listed in the managed organization's access logs,
        with the managed organization's ID as `user_id`. For such a request, the
        sender's organization lists only a refused `managed_account.impersonate`.

        The time range runs from `start_time` to `end_time` and spans at most 14 days.
        `end_time` defaults to now, and `start_time` to 14 days before `end_time`. Pages
        hold up to 500 entries, 249 by default. Pass `metadata.cursors.after` as
        `page[after]` to get the next page.

        Its action is `iam_access_logs.read`. The organization owner can always call
        this endpoint. Once the organization has enabled IAM, so can a user whose roles
        allow the action. Service account tokens get `403`.

        Args:
          end_time: The end of the time range, in ISO 8601. Defaults to now.

          filter_action: Keeps the entries for these actions. One value, or several separated by commas.

          filter_cred_id: Keeps the requests made with these credentials, such as an API key ID. One
              value, or several separated by commas.

          filter_decision_reason: Keeps the entries with these reasons. One value, or several separated by commas.

          filter_decision: Keeps the allowed or the refused requests.

          filter_request_id: Keeps the entries of these requests. One value, or several separated by commas.

          filter_role_id: Keeps the entries where these roles allowed or denied the request. One value, or
              several separated by commas.

          filter_service_account_id: Keeps the requests of these service accounts. One value, or several separated by
              commas.

          filter_user_id: Keeps the requests of these users. One value, or several separated by commas.

          page_after: The cursor of the next page, from `metadata.cursors.after`.

          page_size: The number of entries per page.

          start_time: The start of the time range, in ISO 8601. Defaults to 14 days before `end_time`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/iam/access_logs",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "end_time": end_time,
                        "filter_action": filter_action,
                        "filter_cred_id": filter_cred_id,
                        "filter_decision_reason": filter_decision_reason,
                        "filter_decision": filter_decision,
                        "filter_request_id": filter_request_id,
                        "filter_role_id": filter_role_id,
                        "filter_service_account_id": filter_service_account_id,
                        "filter_user_id": filter_user_id,
                        "page_after": page_after,
                        "page_size": page_size,
                        "start_time": start_time,
                    },
                    iam_retrieve_access_logs_params.IamRetrieveAccessLogsParams,
                ),
            ),
            cast_to=IamRetrieveAccessLogsResponse,
        )

    async def simulate(
        self,
        *,
        principal_id: str,
        principal_type: Literal["user", "service_account"],
        requests: Iterable[iam_simulate_params.Request],
        with_role_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamSimulateResponse:
        """
        Decides a list of requests for a user or a service account as if it held exactly
        the given roles instead of its current grants, whether or not the organization
        has enabled IAM. Nothing is changed, so this is how a role is tested before it
        is granted. One decision comes back per request, in the same order.

        A simulate names 1 to 10 roles of the organization and 1 to 50 requests, each an
        exact action ID. A role of another organization, a wildcard, or an unknown
        action answers `422`. Simulate decides from the given roles only, so it applies
        neither an API key's scope nor the actions a signed-in user always keeps. It
        applies the organization's guardrail whether or not IAM is enabled, to the owner
        too. The organization owner holds no roles, so the given roles do not change the
        owner's decisions.

        Its action is `iam.simulate`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          principal_id: The ID of the user or service account to decide for.

          principal_type: Whether the principal is a user or a service account.

          requests: The requests to decide.

          with_role_ids: The roles of the organization to decide with, in place of the principal's
              grants. Duplicates are removed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/iam/simulate",
            body=await async_maybe_transform(
                {
                    "principal_id": principal_id,
                    "principal_type": principal_type,
                    "requests": requests,
                    "with_role_ids": with_role_ids,
                },
                iam_simulate_params.IamSimulateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamSimulateResponse,
        )


class IamResourceWithRawResponse:
    def __init__(self, iam: IamResource) -> None:
        self._iam = iam

        self.explain = to_raw_response_wrapper(
            iam.explain,
        )
        self.retrieve_access_logs = to_raw_response_wrapper(
            iam.retrieve_access_logs,
        )
        self.simulate = to_raw_response_wrapper(
            iam.simulate,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithRawResponse:
        """The catalog of actions that routes declare and statements allow or deny."""
        return ActionsResourceWithRawResponse(self._iam.actions)

    @cached_property
    def api_keys(self) -> APIKeysResourceWithRawResponse:
        """The API keys of every user of the organization, the owner's included."""
        return APIKeysResourceWithRawResponse(self._iam.api_keys)

    @cached_property
    def grants(self) -> GrantsResourceWithRawResponse:
        """Which users and service accounts hold which roles."""
        return GrantsResourceWithRawResponse(self._iam.grants)

    @cached_property
    def roles(self) -> RolesResourceWithRawResponse:
        """
        Named sets of statements that the organization gives to users and service accounts with grants.
        """
        return RolesResourceWithRawResponse(self._iam.roles)

    @cached_property
    def service_accounts(self) -> ServiceAccountsResourceWithRawResponse:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return ServiceAccountsResourceWithRawResponse(self._iam.service_accounts)

    @cached_property
    def settings(self) -> SettingsResourceWithRawResponse:
        """Whether the organization has enabled IAM."""
        return SettingsResourceWithRawResponse(self._iam.settings)

    @cached_property
    def guardrail(self) -> GuardrailResourceWithRawResponse:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return GuardrailResourceWithRawResponse(self._iam.guardrail)


class AsyncIamResourceWithRawResponse:
    def __init__(self, iam: AsyncIamResource) -> None:
        self._iam = iam

        self.explain = async_to_raw_response_wrapper(
            iam.explain,
        )
        self.retrieve_access_logs = async_to_raw_response_wrapper(
            iam.retrieve_access_logs,
        )
        self.simulate = async_to_raw_response_wrapper(
            iam.simulate,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithRawResponse:
        """The catalog of actions that routes declare and statements allow or deny."""
        return AsyncActionsResourceWithRawResponse(self._iam.actions)

    @cached_property
    def api_keys(self) -> AsyncAPIKeysResourceWithRawResponse:
        """The API keys of every user of the organization, the owner's included."""
        return AsyncAPIKeysResourceWithRawResponse(self._iam.api_keys)

    @cached_property
    def grants(self) -> AsyncGrantsResourceWithRawResponse:
        """Which users and service accounts hold which roles."""
        return AsyncGrantsResourceWithRawResponse(self._iam.grants)

    @cached_property
    def roles(self) -> AsyncRolesResourceWithRawResponse:
        """
        Named sets of statements that the organization gives to users and service accounts with grants.
        """
        return AsyncRolesResourceWithRawResponse(self._iam.roles)

    @cached_property
    def service_accounts(self) -> AsyncServiceAccountsResourceWithRawResponse:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return AsyncServiceAccountsResourceWithRawResponse(self._iam.service_accounts)

    @cached_property
    def settings(self) -> AsyncSettingsResourceWithRawResponse:
        """Whether the organization has enabled IAM."""
        return AsyncSettingsResourceWithRawResponse(self._iam.settings)

    @cached_property
    def guardrail(self) -> AsyncGuardrailResourceWithRawResponse:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return AsyncGuardrailResourceWithRawResponse(self._iam.guardrail)


class IamResourceWithStreamingResponse:
    def __init__(self, iam: IamResource) -> None:
        self._iam = iam

        self.explain = to_streamed_response_wrapper(
            iam.explain,
        )
        self.retrieve_access_logs = to_streamed_response_wrapper(
            iam.retrieve_access_logs,
        )
        self.simulate = to_streamed_response_wrapper(
            iam.simulate,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithStreamingResponse:
        """The catalog of actions that routes declare and statements allow or deny."""
        return ActionsResourceWithStreamingResponse(self._iam.actions)

    @cached_property
    def api_keys(self) -> APIKeysResourceWithStreamingResponse:
        """The API keys of every user of the organization, the owner's included."""
        return APIKeysResourceWithStreamingResponse(self._iam.api_keys)

    @cached_property
    def grants(self) -> GrantsResourceWithStreamingResponse:
        """Which users and service accounts hold which roles."""
        return GrantsResourceWithStreamingResponse(self._iam.grants)

    @cached_property
    def roles(self) -> RolesResourceWithStreamingResponse:
        """
        Named sets of statements that the organization gives to users and service accounts with grants.
        """
        return RolesResourceWithStreamingResponse(self._iam.roles)

    @cached_property
    def service_accounts(self) -> ServiceAccountsResourceWithStreamingResponse:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return ServiceAccountsResourceWithStreamingResponse(self._iam.service_accounts)

    @cached_property
    def settings(self) -> SettingsResourceWithStreamingResponse:
        """Whether the organization has enabled IAM."""
        return SettingsResourceWithStreamingResponse(self._iam.settings)

    @cached_property
    def guardrail(self) -> GuardrailResourceWithStreamingResponse:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return GuardrailResourceWithStreamingResponse(self._iam.guardrail)


class AsyncIamResourceWithStreamingResponse:
    def __init__(self, iam: AsyncIamResource) -> None:
        self._iam = iam

        self.explain = async_to_streamed_response_wrapper(
            iam.explain,
        )
        self.retrieve_access_logs = async_to_streamed_response_wrapper(
            iam.retrieve_access_logs,
        )
        self.simulate = async_to_streamed_response_wrapper(
            iam.simulate,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithStreamingResponse:
        """The catalog of actions that routes declare and statements allow or deny."""
        return AsyncActionsResourceWithStreamingResponse(self._iam.actions)

    @cached_property
    def api_keys(self) -> AsyncAPIKeysResourceWithStreamingResponse:
        """The API keys of every user of the organization, the owner's included."""
        return AsyncAPIKeysResourceWithStreamingResponse(self._iam.api_keys)

    @cached_property
    def grants(self) -> AsyncGrantsResourceWithStreamingResponse:
        """Which users and service accounts hold which roles."""
        return AsyncGrantsResourceWithStreamingResponse(self._iam.grants)

    @cached_property
    def roles(self) -> AsyncRolesResourceWithStreamingResponse:
        """
        Named sets of statements that the organization gives to users and service accounts with grants.
        """
        return AsyncRolesResourceWithStreamingResponse(self._iam.roles)

    @cached_property
    def service_accounts(self) -> AsyncServiceAccountsResourceWithStreamingResponse:
        """Principals for workloads, such as servers, pipelines, and integrations."""
        return AsyncServiceAccountsResourceWithStreamingResponse(self._iam.service_accounts)

    @cached_property
    def settings(self) -> AsyncSettingsResourceWithStreamingResponse:
        """Whether the organization has enabled IAM."""
        return AsyncSettingsResourceWithStreamingResponse(self._iam.settings)

    @cached_property
    def guardrail(self) -> AsyncGuardrailResourceWithStreamingResponse:
        """
        Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
        """
        return AsyncGuardrailResourceWithStreamingResponse(self._iam.guardrail)
