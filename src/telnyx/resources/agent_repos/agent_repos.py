# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from .usage import (
    UsageResource,
    AsyncUsageResource,
    UsageResourceWithRawResponse,
    AsyncUsageResourceWithRawResponse,
    UsageResourceWithStreamingResponse,
    AsyncUsageResourceWithStreamingResponse,
)
from ...types import agent_repo_retrieve_events_params
from .storage import (
    StorageResource,
    AsyncStorageResource,
    StorageResourceWithRawResponse,
    AsyncStorageResourceWithRawResponse,
    StorageResourceWithStreamingResponse,
    AsyncStorageResourceWithStreamingResponse,
)
from .webhook import (
    WebhookResource,
    AsyncWebhookResource,
    WebhookResourceWithRawResponse,
    AsyncWebhookResourceWithRawResponse,
    WebhookResourceWithStreamingResponse,
    AsyncWebhookResourceWithStreamingResponse,
)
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
from .maintenance import (
    MaintenanceResource,
    AsyncMaintenanceResource,
    MaintenanceResourceWithRawResponse,
    AsyncMaintenanceResourceWithRawResponse,
    MaintenanceResourceWithStreamingResponse,
    AsyncMaintenanceResourceWithStreamingResponse,
)
from ..._base_client import make_request_options
from .namespaces.namespaces import (
    NamespacesResource,
    AsyncNamespacesResource,
    NamespacesResourceWithRawResponse,
    AsyncNamespacesResourceWithRawResponse,
    NamespacesResourceWithStreamingResponse,
    AsyncNamespacesResourceWithStreamingResponse,
)
from ...types.agent_repo_retrieve_events_response import AgentRepoRetrieveEventsResponse

__all__ = ["AgentReposResource", "AsyncAgentReposResource"]


class AgentReposResource(SyncAPIResource):
    """Push and import events, and their signed webhook delivery."""

    @cached_property
    def maintenance(self) -> MaintenanceResource:
        """Where the organization's data lives, usage counts and maintenance."""
        return MaintenanceResource(self._client)

    @cached_property
    def namespaces(self) -> NamespacesResource:
        """Groups of repositories in an organization."""
        return NamespacesResource(self._client)

    @cached_property
    def storage(self) -> StorageResource:
        """Where the organization's data lives, usage counts and maintenance."""
        return StorageResource(self._client)

    @cached_property
    def usage(self) -> UsageResource:
        """Where the organization's data lives, usage counts and maintenance."""
        return UsageResource(self._client)

    @cached_property
    def webhook(self) -> WebhookResource:
        """Push and import events, and their signed webhook delivery."""
        return WebhookResource(self._client)

    @cached_property
    def with_raw_response(self) -> AgentReposResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AgentReposResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentReposResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AgentReposResourceWithStreamingResponse(self)

    def retrieve_events(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentRepoRetrieveEventsResponse:
        """Returns the organization's events oldest first, paged with a cursor.

        limit is 1
        to 200 and defaults to 50.

        Args:
          cursor: The next_cursor of the previous answer, to read the next page.

          limit: How many events to return, from 1 to 200. Defaults to 50.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/agent_repos/events",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                    },
                    agent_repo_retrieve_events_params.AgentRepoRetrieveEventsParams,
                ),
            ),
            cast_to=AgentRepoRetrieveEventsResponse,
        )


class AsyncAgentReposResource(AsyncAPIResource):
    """Push and import events, and their signed webhook delivery."""

    @cached_property
    def maintenance(self) -> AsyncMaintenanceResource:
        """Where the organization's data lives, usage counts and maintenance."""
        return AsyncMaintenanceResource(self._client)

    @cached_property
    def namespaces(self) -> AsyncNamespacesResource:
        """Groups of repositories in an organization."""
        return AsyncNamespacesResource(self._client)

    @cached_property
    def storage(self) -> AsyncStorageResource:
        """Where the organization's data lives, usage counts and maintenance."""
        return AsyncStorageResource(self._client)

    @cached_property
    def usage(self) -> AsyncUsageResource:
        """Where the organization's data lives, usage counts and maintenance."""
        return AsyncUsageResource(self._client)

    @cached_property
    def webhook(self) -> AsyncWebhookResource:
        """Push and import events, and their signed webhook delivery."""
        return AsyncWebhookResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncAgentReposResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentReposResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentReposResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncAgentReposResourceWithStreamingResponse(self)

    async def retrieve_events(
        self,
        *,
        cursor: str | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentRepoRetrieveEventsResponse:
        """Returns the organization's events oldest first, paged with a cursor.

        limit is 1
        to 200 and defaults to 50.

        Args:
          cursor: The next_cursor of the previous answer, to read the next page.

          limit: How many events to return, from 1 to 200. Defaults to 50.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/agent_repos/events",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cursor": cursor,
                        "limit": limit,
                    },
                    agent_repo_retrieve_events_params.AgentRepoRetrieveEventsParams,
                ),
            ),
            cast_to=AgentRepoRetrieveEventsResponse,
        )


class AgentReposResourceWithRawResponse:
    def __init__(self, agent_repos: AgentReposResource) -> None:
        self._agent_repos = agent_repos

        self.retrieve_events = to_raw_response_wrapper(
            agent_repos.retrieve_events,
        )

    @cached_property
    def maintenance(self) -> MaintenanceResourceWithRawResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return MaintenanceResourceWithRawResponse(self._agent_repos.maintenance)

    @cached_property
    def namespaces(self) -> NamespacesResourceWithRawResponse:
        """Groups of repositories in an organization."""
        return NamespacesResourceWithRawResponse(self._agent_repos.namespaces)

    @cached_property
    def storage(self) -> StorageResourceWithRawResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return StorageResourceWithRawResponse(self._agent_repos.storage)

    @cached_property
    def usage(self) -> UsageResourceWithRawResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return UsageResourceWithRawResponse(self._agent_repos.usage)

    @cached_property
    def webhook(self) -> WebhookResourceWithRawResponse:
        """Push and import events, and their signed webhook delivery."""
        return WebhookResourceWithRawResponse(self._agent_repos.webhook)


class AsyncAgentReposResourceWithRawResponse:
    def __init__(self, agent_repos: AsyncAgentReposResource) -> None:
        self._agent_repos = agent_repos

        self.retrieve_events = async_to_raw_response_wrapper(
            agent_repos.retrieve_events,
        )

    @cached_property
    def maintenance(self) -> AsyncMaintenanceResourceWithRawResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return AsyncMaintenanceResourceWithRawResponse(self._agent_repos.maintenance)

    @cached_property
    def namespaces(self) -> AsyncNamespacesResourceWithRawResponse:
        """Groups of repositories in an organization."""
        return AsyncNamespacesResourceWithRawResponse(self._agent_repos.namespaces)

    @cached_property
    def storage(self) -> AsyncStorageResourceWithRawResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return AsyncStorageResourceWithRawResponse(self._agent_repos.storage)

    @cached_property
    def usage(self) -> AsyncUsageResourceWithRawResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return AsyncUsageResourceWithRawResponse(self._agent_repos.usage)

    @cached_property
    def webhook(self) -> AsyncWebhookResourceWithRawResponse:
        """Push and import events, and their signed webhook delivery."""
        return AsyncWebhookResourceWithRawResponse(self._agent_repos.webhook)


class AgentReposResourceWithStreamingResponse:
    def __init__(self, agent_repos: AgentReposResource) -> None:
        self._agent_repos = agent_repos

        self.retrieve_events = to_streamed_response_wrapper(
            agent_repos.retrieve_events,
        )

    @cached_property
    def maintenance(self) -> MaintenanceResourceWithStreamingResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return MaintenanceResourceWithStreamingResponse(self._agent_repos.maintenance)

    @cached_property
    def namespaces(self) -> NamespacesResourceWithStreamingResponse:
        """Groups of repositories in an organization."""
        return NamespacesResourceWithStreamingResponse(self._agent_repos.namespaces)

    @cached_property
    def storage(self) -> StorageResourceWithStreamingResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return StorageResourceWithStreamingResponse(self._agent_repos.storage)

    @cached_property
    def usage(self) -> UsageResourceWithStreamingResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return UsageResourceWithStreamingResponse(self._agent_repos.usage)

    @cached_property
    def webhook(self) -> WebhookResourceWithStreamingResponse:
        """Push and import events, and their signed webhook delivery."""
        return WebhookResourceWithStreamingResponse(self._agent_repos.webhook)


class AsyncAgentReposResourceWithStreamingResponse:
    def __init__(self, agent_repos: AsyncAgentReposResource) -> None:
        self._agent_repos = agent_repos

        self.retrieve_events = async_to_streamed_response_wrapper(
            agent_repos.retrieve_events,
        )

    @cached_property
    def maintenance(self) -> AsyncMaintenanceResourceWithStreamingResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return AsyncMaintenanceResourceWithStreamingResponse(self._agent_repos.maintenance)

    @cached_property
    def namespaces(self) -> AsyncNamespacesResourceWithStreamingResponse:
        """Groups of repositories in an organization."""
        return AsyncNamespacesResourceWithStreamingResponse(self._agent_repos.namespaces)

    @cached_property
    def storage(self) -> AsyncStorageResourceWithStreamingResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return AsyncStorageResourceWithStreamingResponse(self._agent_repos.storage)

    @cached_property
    def usage(self) -> AsyncUsageResourceWithStreamingResponse:
        """Where the organization's data lives, usage counts and maintenance."""
        return AsyncUsageResourceWithStreamingResponse(self._agent_repos.usage)

    @cached_property
    def webhook(self) -> AsyncWebhookResourceWithStreamingResponse:
        """Push and import events, and their signed webhook delivery."""
        return AsyncWebhookResourceWithStreamingResponse(self._agent_repos.webhook)
