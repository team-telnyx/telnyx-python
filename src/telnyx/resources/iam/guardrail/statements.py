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
from ....types.iam.guardrail import (
    statement_list_params,
    statement_create_params,
    statement_update_params,
)
from ....types.iam.guardrail.iam_guardrail_statement import IamGuardrailStatement
from ....types.iam.guardrail.iam_guardrail_statement_response import IamGuardrailStatementResponse
from ....types.iam.guardrail.iam_guardrail_statement_conditions_param import IamGuardrailStatementConditionsParam

__all__ = ["StatementsResource", "AsyncStatementsResource"]


class StatementsResource(SyncAPIResource):
    """
    Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
    """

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
        *,
        actions: SequenceNotStr[str],
        conditions: IamGuardrailStatementConditionsParam | Omit = omit,
        effect: Literal["allow", "deny"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamGuardrailStatementResponse:
        """Adds one statement to the organization's guardrail.

        A statement has an effect,
        `allow` unless it says `deny`, and a list of actions: exact action IDs,
        wildcards such as `number.*`, or `*`. Every entry must match the catalog. Start
        with an allow of `*` and add denies.

        While the organization has enabled IAM, every request in it must pass the
        guardrail, the organization owner's included: a guardrail statement must allow
        the request's action, and none may deny it. The seven actions a signed-in user
        always keeps are exempt, except for the owner. An organization without
        statements has no guardrail. The guardrail only takes away: it never allows more
        than roles and API key scopes allow. A request sent into a managed organization
        with `X-Managed-Account-Id` must pass the managed organization's guardrail
        instead of the sender's own, when the managed organization has enabled IAM,
        whether or not the sender's organization has. The sender's own guardrail still
        decides `managed_account.impersonate`.

        A change that would leave the guardrail not allowing `iam_guardrail.update`
        answers `422`, so the first statement must allow it, for example with an allow
        of `*`.

        Its action is `iam_guardrail.update`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number.*`, which
              covers every action ID that starts with `number.`, or `*`, which covers every
              action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/iam/guardrail/statements",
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
            cast_to=IamGuardrailStatementResponse,
        )

    def update(
        self,
        statement_id: str,
        *,
        actions: SequenceNotStr[str],
        effect: Literal["allow", "deny"],
        conditions: IamGuardrailStatementConditionsParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamGuardrailStatementResponse:
        """Replaces a guardrail statement's effect and actions.

        Both are required.

        A change that would leave the guardrail not allowing `iam_guardrail.update`
        answers `422`, so the first statement must allow it, for example with an allow
        of `*`.

        Its action is `iam_guardrail.update`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number.*`, which
              covers every action ID that starts with `number.`, or `*`, which covers every
              action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions.

          conditions: Omitting conditions or auth_methods on replacement clears the existing
              condition. Null conditions are invalid.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not statement_id:
            raise ValueError(f"Expected a non-empty value for `statement_id` but received {statement_id!r}")
        return self._put(
            path_template("/iam/guardrail/statements/{statement_id}", statement_id=statement_id),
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
            cast_to=IamGuardrailStatementResponse,
        )

    def list(
        self,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[IamGuardrailStatement]:
        """Lists the statements of the organization's guardrail, oldest first.

        An
        organization without statements has no guardrail.

        Its action is `iam_guardrail.read`.

        Args:
          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/iam/guardrail/statements",
            page=SyncDefaultFlatPagination[IamGuardrailStatement],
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
            model=IamGuardrailStatement,
        )

    def delete(
        self,
        statement_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamGuardrailStatementResponse:
        """Deletes one statement from the organization's guardrail.

        A guardrail left
        without statements has no effect.

        A change that would leave the guardrail not allowing `iam_guardrail.update`
        answers `422`, so the first statement must allow it, for example with an allow
        of `*`.

        Its action is `iam_guardrail.update`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not statement_id:
            raise ValueError(f"Expected a non-empty value for `statement_id` but received {statement_id!r}")
        return self._delete(
            path_template("/iam/guardrail/statements/{statement_id}", statement_id=statement_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamGuardrailStatementResponse,
        )


class AsyncStatementsResource(AsyncAPIResource):
    """
    Statements on the whole organization that every request must pass while IAM is enabled, the owner's included.
    """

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
        *,
        actions: SequenceNotStr[str],
        conditions: IamGuardrailStatementConditionsParam | Omit = omit,
        effect: Literal["allow", "deny"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamGuardrailStatementResponse:
        """Adds one statement to the organization's guardrail.

        A statement has an effect,
        `allow` unless it says `deny`, and a list of actions: exact action IDs,
        wildcards such as `number.*`, or `*`. Every entry must match the catalog. Start
        with an allow of `*` and add denies.

        While the organization has enabled IAM, every request in it must pass the
        guardrail, the organization owner's included: a guardrail statement must allow
        the request's action, and none may deny it. The seven actions a signed-in user
        always keeps are exempt, except for the owner. An organization without
        statements has no guardrail. The guardrail only takes away: it never allows more
        than roles and API key scopes allow. A request sent into a managed organization
        with `X-Managed-Account-Id` must pass the managed organization's guardrail
        instead of the sender's own, when the managed organization has enabled IAM,
        whether or not the sender's organization has. The sender's own guardrail still
        decides `managed_account.impersonate`.

        A change that would leave the guardrail not allowing `iam_guardrail.update`
        answers `422`, so the first statement must allow it, for example with an allow
        of `*`.

        Its action is `iam_guardrail.update`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number.*`, which
              covers every action ID that starts with `number.`, or `*`, which covers every
              action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/iam/guardrail/statements",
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
            cast_to=IamGuardrailStatementResponse,
        )

    async def update(
        self,
        statement_id: str,
        *,
        actions: SequenceNotStr[str],
        effect: Literal["allow", "deny"],
        conditions: IamGuardrailStatementConditionsParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamGuardrailStatementResponse:
        """Replaces a guardrail statement's effect and actions.

        Both are required.

        A change that would leave the guardrail not allowing `iam_guardrail.update`
        answers `422`, so the first statement must allow it, for example with an allow
        of `*`.

        Its action is `iam_guardrail.update`.

        Args:
          actions: Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number.*`, which
              covers every action ID that starts with `number.`, or `*`, which covers every
              action. Every entry must match the catalog. Duplicates are removed.

          effect: Whether the statement allows or denies its actions.

          conditions: Omitting conditions or auth_methods on replacement clears the existing
              condition. Null conditions are invalid.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not statement_id:
            raise ValueError(f"Expected a non-empty value for `statement_id` but received {statement_id!r}")
        return await self._put(
            path_template("/iam/guardrail/statements/{statement_id}", statement_id=statement_id),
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
            cast_to=IamGuardrailStatementResponse,
        )

    def list(
        self,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[IamGuardrailStatement, AsyncDefaultFlatPagination[IamGuardrailStatement]]:
        """Lists the statements of the organization's guardrail, oldest first.

        An
        organization without statements has no guardrail.

        Its action is `iam_guardrail.read`.

        Args:
          page_number: The page to return, counting from 1.

          page_size: The number of results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/iam/guardrail/statements",
            page=AsyncDefaultFlatPagination[IamGuardrailStatement],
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
            model=IamGuardrailStatement,
        )

    async def delete(
        self,
        statement_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IamGuardrailStatementResponse:
        """Deletes one statement from the organization's guardrail.

        A guardrail left
        without statements has no effect.

        A change that would leave the guardrail not allowing `iam_guardrail.update`
        answers `422`, so the first statement must allow it, for example with an allow
        of `*`.

        Its action is `iam_guardrail.update`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not statement_id:
            raise ValueError(f"Expected a non-empty value for `statement_id` but received {statement_id!r}")
        return await self._delete(
            path_template("/iam/guardrail/statements/{statement_id}", statement_id=statement_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IamGuardrailStatementResponse,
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
