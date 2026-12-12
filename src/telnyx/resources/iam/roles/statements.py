# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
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
from ....types.iam.roles import (
    statement_list_params,
    statement_create_params,
    statement_update_params,
)
from ....types.iam.roles.iam_role_statement import IamRoleStatement
from ....types.iam.roles.iam_role_statement_response import IamRoleStatementResponse
from ....types.iam.roles.iam_role_statement_conditions_param import IamRoleStatementConditionsParam

__all__ = ["StatementsResource", "AsyncStatementsResource"]


class StatementsResource(SyncAPIResource):
    """The statements of a role, each allowing or denying a list of actions."""

    @cached_property
    def with_raw_response(self) -> StatementsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return StatementsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> StatementsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return StatementsResourceWithStreamingResponse(self)

    def create(
        self,
        role_id: str,
        *,
        actions: SequenceNotStr[str],
        conditions: IamRoleStatementConditionsParam | Omit = omit,
        effect: Literal["allow", "deny"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamRoleStatementResponse:
        """Adds one statement to a role.

        A statement has an effect, `allow` unless it says
        `deny`, and a list of actions: exact action IDs, wildcards such as
        `number_order.*`, or `*`. Every entry must match the catalog, and there is no
        upper limit on the number of entries. A role can hold both an allow and a deny,
        such as an allow of `number.*` and a deny of `number.delete`. A statement can
        also carry `conditions.ip`, a list of IPv4 or IPv6 addresses or CIDR ranges, and
        then applies only to requests from those addresses. A change applies to new
        requests within five seconds.

        Its action is `iam_roles.update`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
              which covers every action ID that starts with `number_order.`, or `*`, which
              covers every action. Every entry must match the catalog. Duplicates are removed.

          conditions: Optional conditions. Without them, the statement applies to every request.

          effect: Whether the statement allows or denies its actions.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not role_id:
            raise ValueError(f"Expected a non-empty value for `role_id` but received {role_id!r}")
        return self._post(
            path_template("/iam/roles/{role_id}/statements", role_id=role_id),
            body=maybe_transform(
                {
                    "actions": actions,
                    "conditions": conditions,
                    "effect": effect,
                },
                statement_create_params.StatementCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamRoleStatementResponse,
        )

    def update(
        self,
        statement_id: str,
        *,
        role_id: str,
        actions: SequenceNotStr[str],
        effect: Literal["allow", "deny"],
        conditions: IamRoleStatementConditionsParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamRoleStatementResponse:
        """Replaces a statement's effect, actions, and conditions.

        `effect` and `actions`
        are required, and leaving out `conditions` clears them. A change applies to new
        requests within five seconds.

        Its action is `iam_roles.update`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
              which covers every action ID that starts with `number_order.`, or `*`, which
              covers every action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions.

          conditions: Optional conditions. Leaving them out clears the statement's conditions.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not role_id:
            raise ValueError(f"Expected a non-empty value for `role_id` but received {role_id!r}")
        if not statement_id:
            raise ValueError(f"Expected a non-empty value for `statement_id` but received {statement_id!r}")
        return self._put(
            path_template("/iam/roles/{role_id}/statements/{statement_id}", role_id=role_id, statement_id=statement_id),
            body=maybe_transform(
                {
                    "actions": actions,
                    "effect": effect,
                    "conditions": conditions,
                },
                statement_update_params.StatementUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamRoleStatementResponse,
        )

    def list(
        self,
        role_id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[IamRoleStatement]:
        """Lists a role's statements, oldest first.

        Its action is `iam_roles.read`.

        The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not role_id:
            raise ValueError(f"Expected a non-empty value for `role_id` but received {role_id!r}")
        return self._get_api_list(
            path_template("/iam/roles/{role_id}/statements", role_id=role_id),
            page=SyncDefaultFlatPagination[IamRoleStatement],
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
                    statement_list_params.StatementListParams,
                ),
            ),
            model=IamRoleStatement,
        )

    def delete(
        self,
        statement_id: str,
        *,
        role_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamRoleStatementResponse:
        """Deletes one statement from a role.

        A role without statements allows nothing.

        Its action is `iam_roles.update`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not role_id:
            raise ValueError(f"Expected a non-empty value for `role_id` but received {role_id!r}")
        if not statement_id:
            raise ValueError(f"Expected a non-empty value for `statement_id` but received {statement_id!r}")
        return self._delete(
            path_template("/iam/roles/{role_id}/statements/{statement_id}", role_id=role_id, statement_id=statement_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamRoleStatementResponse,
        )


class AsyncStatementsResource(AsyncAPIResource):
    """The statements of a role, each allowing or denying a list of actions."""

    @cached_property
    def with_raw_response(self) -> AsyncStatementsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncStatementsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncStatementsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncStatementsResourceWithStreamingResponse(self)

    async def create(
        self,
        role_id: str,
        *,
        actions: SequenceNotStr[str],
        conditions: IamRoleStatementConditionsParam | Omit = omit,
        effect: Literal["allow", "deny"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamRoleStatementResponse:
        """Adds one statement to a role.

        A statement has an effect, `allow` unless it says
        `deny`, and a list of actions: exact action IDs, wildcards such as
        `number_order.*`, or `*`. Every entry must match the catalog, and there is no
        upper limit on the number of entries. A role can hold both an allow and a deny,
        such as an allow of `number.*` and a deny of `number.delete`. A statement can
        also carry `conditions.ip`, a list of IPv4 or IPv6 addresses or CIDR ranges, and
        then applies only to requests from those addresses. A change applies to new
        requests within five seconds.

        Its action is `iam_roles.update`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
              which covers every action ID that starts with `number_order.`, or `*`, which
              covers every action. Every entry must match the catalog. Duplicates are removed.

          conditions: Optional conditions. Without them, the statement applies to every request.

          effect: Whether the statement allows or denies its actions.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not role_id:
            raise ValueError(f"Expected a non-empty value for `role_id` but received {role_id!r}")
        return await self._post(
            path_template("/iam/roles/{role_id}/statements", role_id=role_id),
            body=await async_maybe_transform(
                {
                    "actions": actions,
                    "conditions": conditions,
                    "effect": effect,
                },
                statement_create_params.StatementCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamRoleStatementResponse,
        )

    async def update(
        self,
        statement_id: str,
        *,
        role_id: str,
        actions: SequenceNotStr[str],
        effect: Literal["allow", "deny"],
        conditions: IamRoleStatementConditionsParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamRoleStatementResponse:
        """Replaces a statement's effect, actions, and conditions.

        `effect` and `actions`
        are required, and leaving out `conditions` clears them. A change applies to new
        requests within five seconds.

        Its action is `iam_roles.update`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
              which covers every action ID that starts with `number_order.`, or `*`, which
              covers every action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions.

          conditions: Optional conditions. Leaving them out clears the statement's conditions.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not role_id:
            raise ValueError(f"Expected a non-empty value for `role_id` but received {role_id!r}")
        if not statement_id:
            raise ValueError(f"Expected a non-empty value for `statement_id` but received {statement_id!r}")
        return await self._put(
            path_template("/iam/roles/{role_id}/statements/{statement_id}", role_id=role_id, statement_id=statement_id),
            body=await async_maybe_transform(
                {
                    "actions": actions,
                    "effect": effect,
                    "conditions": conditions,
                },
                statement_update_params.StatementUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamRoleStatementResponse,
        )

    def list(
        self,
        role_id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[IamRoleStatement, AsyncDefaultFlatPagination[IamRoleStatement]]:
        """Lists a role's statements, oldest first.

        Its action is `iam_roles.read`.

        The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not role_id:
            raise ValueError(f"Expected a non-empty value for `role_id` but received {role_id!r}")
        return self._get_api_list(
            path_template("/iam/roles/{role_id}/statements", role_id=role_id),
            page=AsyncDefaultFlatPagination[IamRoleStatement],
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
                    statement_list_params.StatementListParams,
                ),
            ),
            model=IamRoleStatement,
        )

    async def delete(
        self,
        statement_id: str,
        *,
        role_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamRoleStatementResponse:
        """Deletes one statement from a role.

        A role without statements allows nothing.

        Its action is `iam_roles.update`. The organization owner can always call this
        endpoint. Once the organization has enabled IAM, so can a user whose roles allow
        the action. Service account tokens get `403`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not role_id:
            raise ValueError(f"Expected a non-empty value for `role_id` but received {role_id!r}")
        if not statement_id:
            raise ValueError(f"Expected a non-empty value for `statement_id` but received {statement_id!r}")
        return await self._delete(
            path_template("/iam/roles/{role_id}/statements/{statement_id}", role_id=role_id, statement_id=statement_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamRoleStatementResponse,
        )


class StatementsResourceWithRawResponse:
    def __init__(self, statements: StatementsResource) -> None:
        self._statements = statements

        self.create = to_raw_response_wrapper(
            statements.create,
        )
        self.update = to_raw_response_wrapper(
            statements.update,
        )
        self.list = to_raw_response_wrapper(
            statements.list,
        )
        self.delete = to_raw_response_wrapper(
            statements.delete,
        )


class AsyncStatementsResourceWithRawResponse:
    def __init__(self, statements: AsyncStatementsResource) -> None:
        self._statements = statements

        self.create = async_to_raw_response_wrapper(
            statements.create,
        )
        self.update = async_to_raw_response_wrapper(
            statements.update,
        )
        self.list = async_to_raw_response_wrapper(
            statements.list,
        )
        self.delete = async_to_raw_response_wrapper(
            statements.delete,
        )


class StatementsResourceWithStreamingResponse:
    def __init__(self, statements: StatementsResource) -> None:
        self._statements = statements

        self.create = to_streamed_response_wrapper(
            statements.create,
        )
        self.update = to_streamed_response_wrapper(
            statements.update,
        )
        self.list = to_streamed_response_wrapper(
            statements.list,
        )
        self.delete = to_streamed_response_wrapper(
            statements.delete,
        )


class AsyncStatementsResourceWithStreamingResponse:
    def __init__(self, statements: AsyncStatementsResource) -> None:
        self._statements = statements

        self.create = async_to_streamed_response_wrapper(
            statements.create,
        )
        self.update = async_to_streamed_response_wrapper(
            statements.update,
        )
        self.list = async_to_streamed_response_wrapper(
            statements.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            statements.delete,
        )
