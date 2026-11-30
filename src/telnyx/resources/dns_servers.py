# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable

import httpx

from ..types import dns_server_list_params, dns_server_create_params, dns_server_update_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from .._base_client import AsyncPaginator, make_request_options
from ..types.dns_server import DNSServer
from ..types.dns_forward_zone_param import DNSForwardZoneParam
from ..types.dns_server_create_response import DNSServerCreateResponse
from ..types.dns_server_delete_response import DNSServerDeleteResponse
from ..types.dns_server_update_response import DNSServerUpdateResponse
from ..types.dns_server_retrieve_response import DNSServerRetrieveResponse

__all__ = ["DNSServersResource", "AsyncDNSServersResource"]


class DNSServersResource(SyncAPIResource):
    """DNS servers resolve private names and forward queries through a Network."""

    @cached_property
    def with_raw_response(self) -> DNSServersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return DNSServersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DNSServersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return DNSServersResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        network_id: str,
        region_code: str,
        forward_zones: Iterable[DNSForwardZoneParam] | Omit = omit,
        forwarders: SequenceNotStr[str] | Omit = omit,
        zones: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DNSServerCreateResponse:
        """Creates a DNS server on a Network and queues deployment.

        Every server serves
        `private.telnyxcompute.com` plus its additional zones. Names outside served and
        forwarded zones go to the configured forwarders, or to public resolvers when
        forwarders are empty. Poll the server until its status is `provisioned` before
        use.

        Args:
          name: A name for the DNS server. The name cannot contain only whitespace.

          network_id: The ID of the Network that owns the DNS server.

          region_code: The region in which to create the DNS server. The region must support DNS
              servers and be available to the account.

          forward_zones: Zones whose queries go to resolvers on the Network. These zones cannot overlap
              each other, served zones, or `private.telnyxcompute.com`. Zones and forward
              zones together can contain at most 19 names. Forward-zone resolvers must accept
              DNS over TCP port 53.

          forwarders: Up to three IPv4 resolvers reachable through the Network for names outside the
              served and forwarded zones. An omitted or empty list uses public upstream
              resolvers instead. Loopback, unspecified, multicast, link-local, and DNS server
              addresses in `172.27.240.0/21` are not allowed.

          zones: Additional zones besides `private.telnyxcompute.com`, which every server serves.
              Names are lowercased without a trailing dot. Zones cannot repeat, nest, or
              overlap the built-in zone or a forward zone. Zones and forward zones together
              can contain at most 19 names.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/dns_servers",
            body=maybe_transform(
                {
                    "name": name,
                    "network_id": network_id,
                    "region_code": region_code,
                    "forward_zones": forward_zones,
                    "forwarders": forwarders,
                    "zones": zones,
                },
                dns_server_create_params.DNSServerCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DNSServerCreateResponse,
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
    ) -> DNSServerRetrieveResponse:
        """Returns the DNS server configuration, address, and deployment status.

        A server
        outside the account returns HTTP 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/dns_servers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DNSServerRetrieveResponse,
        )

    def update(
        self,
        id: str,
        *,
        forward_zones: Iterable[DNSForwardZoneParam] | Omit = omit,
        forwarders: SequenceNotStr[str] | Omit = omit,
        name: str | Omit = omit,
        zones: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DNSServerUpdateResponse:
        """
        Updates the name, zones, forwarders, or forward zones and queues deployment.
        Each supplied list replaces the stored list. Send an empty object `{}` to retry
        a failed deployment with the stored configuration. Updates require status
        `provisioned` or `failed`. The Network and region cannot change.

        Args:
          forward_zones: Zones whose queries go to resolvers on the Network. These zones cannot overlap
              each other, served zones, or `private.telnyxcompute.com`. Zones and forward
              zones together can contain at most 19 names. Forward-zone resolvers must accept
              DNS over TCP port 53.

          forwarders: Up to three IPv4 resolvers reachable through the Network for names outside the
              served and forwarded zones. An omitted or empty list uses public upstream
              resolvers instead. Loopback, unspecified, multicast, link-local, and DNS server
              addresses in `172.27.240.0/21` are not allowed.

          name: A name for the DNS server. The name cannot contain only whitespace.

          zones: Additional zones besides `private.telnyxcompute.com`, which every server serves.
              Names are lowercased without a trailing dot. Zones cannot repeat, nest, or
              overlap the built-in zone or a forward zone. Zones and forward zones together
              can contain at most 19 names.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/dns_servers/{id}", id=id),
            body=maybe_transform(
                {
                    "forward_zones": forward_zones,
                    "forwarders": forwarders,
                    "name": name,
                    "zones": zones,
                },
                dns_server_update_params.DNSServerUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DNSServerUpdateResponse,
        )

    def list(
        self,
        *,
        filter: dns_server_list_params.Filter | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[DNSServer]:
        """Returns a paginated list of DNS servers on the account.

        Filter by Network to
        find its resolvers.

        Args:
          filter: Consolidated filter parameter (deepObject style). Originally: filter[network_id]

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/dns_servers",
            page=SyncDefaultFlatPagination[DNSServer],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter": filter,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    dns_server_list_params.DNSServerListParams,
                ),
            ),
            model=DNSServer,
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
    ) -> DNSServerDeleteResponse:
        """Queues removal and returns the server with status `deleting`.

        The record
        disappears after removal completes. Deletion returns HTTP 409 if the server
        address is a Tailscale router's only advertised route. Add another route or
        delete that router first.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/dns_servers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DNSServerDeleteResponse,
        )


class AsyncDNSServersResource(AsyncAPIResource):
    """DNS servers resolve private names and forward queries through a Network."""

    @cached_property
    def with_raw_response(self) -> AsyncDNSServersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDNSServersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDNSServersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncDNSServersResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        network_id: str,
        region_code: str,
        forward_zones: Iterable[DNSForwardZoneParam] | Omit = omit,
        forwarders: SequenceNotStr[str] | Omit = omit,
        zones: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DNSServerCreateResponse:
        """Creates a DNS server on a Network and queues deployment.

        Every server serves
        `private.telnyxcompute.com` plus its additional zones. Names outside served and
        forwarded zones go to the configured forwarders, or to public resolvers when
        forwarders are empty. Poll the server until its status is `provisioned` before
        use.

        Args:
          name: A name for the DNS server. The name cannot contain only whitespace.

          network_id: The ID of the Network that owns the DNS server.

          region_code: The region in which to create the DNS server. The region must support DNS
              servers and be available to the account.

          forward_zones: Zones whose queries go to resolvers on the Network. These zones cannot overlap
              each other, served zones, or `private.telnyxcompute.com`. Zones and forward
              zones together can contain at most 19 names. Forward-zone resolvers must accept
              DNS over TCP port 53.

          forwarders: Up to three IPv4 resolvers reachable through the Network for names outside the
              served and forwarded zones. An omitted or empty list uses public upstream
              resolvers instead. Loopback, unspecified, multicast, link-local, and DNS server
              addresses in `172.27.240.0/21` are not allowed.

          zones: Additional zones besides `private.telnyxcompute.com`, which every server serves.
              Names are lowercased without a trailing dot. Zones cannot repeat, nest, or
              overlap the built-in zone or a forward zone. Zones and forward zones together
              can contain at most 19 names.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/dns_servers",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "network_id": network_id,
                    "region_code": region_code,
                    "forward_zones": forward_zones,
                    "forwarders": forwarders,
                    "zones": zones,
                },
                dns_server_create_params.DNSServerCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DNSServerCreateResponse,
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
    ) -> DNSServerRetrieveResponse:
        """Returns the DNS server configuration, address, and deployment status.

        A server
        outside the account returns HTTP 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/dns_servers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DNSServerRetrieveResponse,
        )

    async def update(
        self,
        id: str,
        *,
        forward_zones: Iterable[DNSForwardZoneParam] | Omit = omit,
        forwarders: SequenceNotStr[str] | Omit = omit,
        name: str | Omit = omit,
        zones: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DNSServerUpdateResponse:
        """
        Updates the name, zones, forwarders, or forward zones and queues deployment.
        Each supplied list replaces the stored list. Send an empty object `{}` to retry
        a failed deployment with the stored configuration. Updates require status
        `provisioned` or `failed`. The Network and region cannot change.

        Args:
          forward_zones: Zones whose queries go to resolvers on the Network. These zones cannot overlap
              each other, served zones, or `private.telnyxcompute.com`. Zones and forward
              zones together can contain at most 19 names. Forward-zone resolvers must accept
              DNS over TCP port 53.

          forwarders: Up to three IPv4 resolvers reachable through the Network for names outside the
              served and forwarded zones. An omitted or empty list uses public upstream
              resolvers instead. Loopback, unspecified, multicast, link-local, and DNS server
              addresses in `172.27.240.0/21` are not allowed.

          name: A name for the DNS server. The name cannot contain only whitespace.

          zones: Additional zones besides `private.telnyxcompute.com`, which every server serves.
              Names are lowercased without a trailing dot. Zones cannot repeat, nest, or
              overlap the built-in zone or a forward zone. Zones and forward zones together
              can contain at most 19 names.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/dns_servers/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "forward_zones": forward_zones,
                    "forwarders": forwarders,
                    "name": name,
                    "zones": zones,
                },
                dns_server_update_params.DNSServerUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DNSServerUpdateResponse,
        )

    def list(
        self,
        *,
        filter: dns_server_list_params.Filter | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[DNSServer, AsyncDefaultFlatPagination[DNSServer]]:
        """Returns a paginated list of DNS servers on the account.

        Filter by Network to
        find its resolvers.

        Args:
          filter: Consolidated filter parameter (deepObject style). Originally: filter[network_id]

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/dns_servers",
            page=AsyncDefaultFlatPagination[DNSServer],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter": filter,
                        "page_number": page_number,
                        "page_size": page_size,
                    },
                    dns_server_list_params.DNSServerListParams,
                ),
            ),
            model=DNSServer,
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
    ) -> DNSServerDeleteResponse:
        """Queues removal and returns the server with status `deleting`.

        The record
        disappears after removal completes. Deletion returns HTTP 409 if the server
        address is a Tailscale router's only advertised route. Add another route or
        delete that router first.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/dns_servers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DNSServerDeleteResponse,
        )


class DNSServersResourceWithRawResponse:
    def __init__(self, dns_servers: DNSServersResource) -> None:
        self._dns_servers = dns_servers

        self.create = to_raw_response_wrapper(
            dns_servers.create,
        )
        self.retrieve = to_raw_response_wrapper(
            dns_servers.retrieve,
        )
        self.update = to_raw_response_wrapper(
            dns_servers.update,
        )
        self.list = to_raw_response_wrapper(
            dns_servers.list,
        )
        self.delete = to_raw_response_wrapper(
            dns_servers.delete,
        )


class AsyncDNSServersResourceWithRawResponse:
    def __init__(self, dns_servers: AsyncDNSServersResource) -> None:
        self._dns_servers = dns_servers

        self.create = async_to_raw_response_wrapper(
            dns_servers.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            dns_servers.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            dns_servers.update,
        )
        self.list = async_to_raw_response_wrapper(
            dns_servers.list,
        )
        self.delete = async_to_raw_response_wrapper(
            dns_servers.delete,
        )


class DNSServersResourceWithStreamingResponse:
    def __init__(self, dns_servers: DNSServersResource) -> None:
        self._dns_servers = dns_servers

        self.create = to_streamed_response_wrapper(
            dns_servers.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            dns_servers.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            dns_servers.update,
        )
        self.list = to_streamed_response_wrapper(
            dns_servers.list,
        )
        self.delete = to_streamed_response_wrapper(
            dns_servers.delete,
        )


class AsyncDNSServersResourceWithStreamingResponse:
    def __init__(self, dns_servers: AsyncDNSServersResource) -> None:
        self._dns_servers = dns_servers

        self.create = async_to_streamed_response_wrapper(
            dns_servers.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            dns_servers.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            dns_servers.update,
        )
        self.list = async_to_streamed_response_wrapper(
            dns_servers.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            dns_servers.delete,
        )
