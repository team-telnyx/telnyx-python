# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.agent_repos.maintenance_sweep_response import MaintenanceSweepResponse

__all__ = ["MaintenanceResource", "AsyncMaintenanceResource"]


class MaintenanceResource(SyncAPIResource):
    """Where the organization's data lives, usage counts and maintenance."""

    @cached_property
    def with_raw_response(self) -> MaintenanceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return MaintenanceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MaintenanceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return MaintenanceResourceWithStreamingResponse(self)

    def sweep(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MaintenanceSweepResponse:
        """
        Removes pack files that no repository manifest of the organization names and
        that are older than a 24-hour grace period. Deleted repositories leave their
        pack files in the organization's bucket until a sweep removes them. Reads no
        request body.
        """
        return self._post(
            "/agent_repos/maintenance/sweep",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MaintenanceSweepResponse,
        )


class AsyncMaintenanceResource(AsyncAPIResource):
    """Where the organization's data lives, usage counts and maintenance."""

    @cached_property
    def with_raw_response(self) -> AsyncMaintenanceResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMaintenanceResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMaintenanceResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncMaintenanceResourceWithStreamingResponse(self)

    async def sweep(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MaintenanceSweepResponse:
        """
        Removes pack files that no repository manifest of the organization names and
        that are older than a 24-hour grace period. Deleted repositories leave their
        pack files in the organization's bucket until a sweep removes them. Reads no
        request body.
        """
        return await self._post(
            "/agent_repos/maintenance/sweep",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MaintenanceSweepResponse,
        )


class MaintenanceResourceWithRawResponse:
    def __init__(self, maintenance: MaintenanceResource) -> None:
        self._maintenance = maintenance

        self.sweep = to_raw_response_wrapper(
            maintenance.sweep,
        )


class AsyncMaintenanceResourceWithRawResponse:
    def __init__(self, maintenance: AsyncMaintenanceResource) -> None:
        self._maintenance = maintenance

        self.sweep = async_to_raw_response_wrapper(
            maintenance.sweep,
        )


class MaintenanceResourceWithStreamingResponse:
    def __init__(self, maintenance: MaintenanceResource) -> None:
        self._maintenance = maintenance

        self.sweep = to_streamed_response_wrapper(
            maintenance.sweep,
        )


class AsyncMaintenanceResourceWithStreamingResponse:
    def __init__(self, maintenance: AsyncMaintenanceResource) -> None:
        self._maintenance = maintenance

        self.sweep = async_to_streamed_response_wrapper(
            maintenance.sweep,
        )
