# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from ..._base_client import AsyncPaginator, make_request_options
from ...types.agent_gateways import ca_certificate_list_params, ca_certificate_create_params
from ...types.agent_gateways.agent_gateway_ca_certificate import AgentGatewayCaCertificate
from ...types.agent_gateways.agent_gateway_ca_certificate_response import AgentGatewayCaCertificateResponse

__all__ = ["CaCertificatesResource", "AsyncCaCertificatesResource"]


class CaCertificatesResource(SyncAPIResource):
    """Custom CA certificates an instance trusts for outbound HTTPS calls."""

    @cached_property
    def with_raw_response(self) -> CaCertificatesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return CaCertificatesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CaCertificatesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return CaCertificatesResourceWithStreamingResponse(self)

    def create(
        self,
        instance_id: str,
        *,
        certificate: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGatewayCaCertificateResponse:
        """Adds a PEM-encoded CA certificate to the instance's trust store.

        One CA list
        applies to the whole instance (up to 10 certificates) and is trusted for every
        outbound HTTPS call the gateway makes. Adding a certificate restarts the gateway
        once and takes effect within about two minutes. Instances on a chart before
        `0.3.21` need an upgrade first.

        Args:
          certificate: A single PEM-encoded X.509 CA certificate (`-----BEGIN CERTIFICATE-----` ...
              `-----END CERTIFICATE-----`).

          name: A human-readable label for the CA certificate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not instance_id:
            raise ValueError(f"Expected a non-empty value for `instance_id` but received {instance_id!r}")
        return self._post(
            path_template("/agent_gateways/{instance_id}/ca_certificates", instance_id=instance_id),
            body=maybe_transform(
                {
                    "certificate": certificate,
                    "name": name,
                },
                ca_certificate_create_params.CaCertificateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGatewayCaCertificateResponse,
        )

    def retrieve(
        self,
        certificate_id: str,
        *,
        instance_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGatewayCaCertificateResponse:
        """
        Returns one CA certificate trusted by the instance.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not instance_id:
            raise ValueError(f"Expected a non-empty value for `instance_id` but received {instance_id!r}")
        if not certificate_id:
            raise ValueError(f"Expected a non-empty value for `certificate_id` but received {certificate_id!r}")
        return self._get(
            path_template(
                "/agent_gateways/{instance_id}/ca_certificates/{certificate_id}",
                instance_id=instance_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGatewayCaCertificateResponse,
        )

    def list(
        self,
        instance_id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[AgentGatewayCaCertificate]:
        """
        Lists the custom CA certificates the instance trusts for outbound HTTPS calls,
        oldest first, one page at a time.

        Args:
          page_number: The page to return, counting from 1.

          page_size: Results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not instance_id:
            raise ValueError(f"Expected a non-empty value for `instance_id` but received {instance_id!r}")
        return self._get_api_list(
            path_template("/agent_gateways/{instance_id}/ca_certificates", instance_id=instance_id),
            page=SyncDefaultFlatPagination[AgentGatewayCaCertificate],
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
                    ca_certificate_list_params.CaCertificateListParams,
                ),
            ),
            model=AgentGatewayCaCertificate,
        )

    def delete(
        self,
        certificate_id: str,
        *,
        instance_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGatewayCaCertificateResponse:
        """Removes a CA certificate from the instance and returns it as it was.

        The gateway
        restarts once and stops trusting it within about two minutes.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not instance_id:
            raise ValueError(f"Expected a non-empty value for `instance_id` but received {instance_id!r}")
        if not certificate_id:
            raise ValueError(f"Expected a non-empty value for `certificate_id` but received {certificate_id!r}")
        return self._delete(
            path_template(
                "/agent_gateways/{instance_id}/ca_certificates/{certificate_id}",
                instance_id=instance_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGatewayCaCertificateResponse,
        )


class AsyncCaCertificatesResource(AsyncAPIResource):
    """Custom CA certificates an instance trusts for outbound HTTPS calls."""

    @cached_property
    def with_raw_response(self) -> AsyncCaCertificatesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCaCertificatesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCaCertificatesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncCaCertificatesResourceWithStreamingResponse(self)

    async def create(
        self,
        instance_id: str,
        *,
        certificate: str,
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGatewayCaCertificateResponse:
        """Adds a PEM-encoded CA certificate to the instance's trust store.

        One CA list
        applies to the whole instance (up to 10 certificates) and is trusted for every
        outbound HTTPS call the gateway makes. Adding a certificate restarts the gateway
        once and takes effect within about two minutes. Instances on a chart before
        `0.3.21` need an upgrade first.

        Args:
          certificate: A single PEM-encoded X.509 CA certificate (`-----BEGIN CERTIFICATE-----` ...
              `-----END CERTIFICATE-----`).

          name: A human-readable label for the CA certificate.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not instance_id:
            raise ValueError(f"Expected a non-empty value for `instance_id` but received {instance_id!r}")
        return await self._post(
            path_template("/agent_gateways/{instance_id}/ca_certificates", instance_id=instance_id),
            body=await async_maybe_transform(
                {
                    "certificate": certificate,
                    "name": name,
                },
                ca_certificate_create_params.CaCertificateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGatewayCaCertificateResponse,
        )

    async def retrieve(
        self,
        certificate_id: str,
        *,
        instance_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGatewayCaCertificateResponse:
        """
        Returns one CA certificate trusted by the instance.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not instance_id:
            raise ValueError(f"Expected a non-empty value for `instance_id` but received {instance_id!r}")
        if not certificate_id:
            raise ValueError(f"Expected a non-empty value for `certificate_id` but received {certificate_id!r}")
        return await self._get(
            path_template(
                "/agent_gateways/{instance_id}/ca_certificates/{certificate_id}",
                instance_id=instance_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGatewayCaCertificateResponse,
        )

    def list(
        self,
        instance_id: str,
        *,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AgentGatewayCaCertificate, AsyncDefaultFlatPagination[AgentGatewayCaCertificate]]:
        """
        Lists the custom CA certificates the instance trusts for outbound HTTPS calls,
        oldest first, one page at a time.

        Args:
          page_number: The page to return, counting from 1.

          page_size: Results per page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not instance_id:
            raise ValueError(f"Expected a non-empty value for `instance_id` but received {instance_id!r}")
        return self._get_api_list(
            path_template("/agent_gateways/{instance_id}/ca_certificates", instance_id=instance_id),
            page=AsyncDefaultFlatPagination[AgentGatewayCaCertificate],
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
                    ca_certificate_list_params.CaCertificateListParams,
                ),
            ),
            model=AgentGatewayCaCertificate,
        )

    async def delete(
        self,
        certificate_id: str,
        *,
        instance_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGatewayCaCertificateResponse:
        """Removes a CA certificate from the instance and returns it as it was.

        The gateway
        restarts once and stops trusting it within about two minutes.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not instance_id:
            raise ValueError(f"Expected a non-empty value for `instance_id` but received {instance_id!r}")
        if not certificate_id:
            raise ValueError(f"Expected a non-empty value for `certificate_id` but received {certificate_id!r}")
        return await self._delete(
            path_template(
                "/agent_gateways/{instance_id}/ca_certificates/{certificate_id}",
                instance_id=instance_id,
                certificate_id=certificate_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGatewayCaCertificateResponse,
        )


class CaCertificatesResourceWithRawResponse:
    def __init__(self, ca_certificates: CaCertificatesResource) -> None:
        self._ca_certificates = ca_certificates

        self.create = to_raw_response_wrapper(
            ca_certificates.create,
        )
        self.retrieve = to_raw_response_wrapper(
            ca_certificates.retrieve,
        )
        self.list = to_raw_response_wrapper(
            ca_certificates.list,
        )
        self.delete = to_raw_response_wrapper(
            ca_certificates.delete,
        )


class AsyncCaCertificatesResourceWithRawResponse:
    def __init__(self, ca_certificates: AsyncCaCertificatesResource) -> None:
        self._ca_certificates = ca_certificates

        self.create = async_to_raw_response_wrapper(
            ca_certificates.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            ca_certificates.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            ca_certificates.list,
        )
        self.delete = async_to_raw_response_wrapper(
            ca_certificates.delete,
        )


class CaCertificatesResourceWithStreamingResponse:
    def __init__(self, ca_certificates: CaCertificatesResource) -> None:
        self._ca_certificates = ca_certificates

        self.create = to_streamed_response_wrapper(
            ca_certificates.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            ca_certificates.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            ca_certificates.list,
        )
        self.delete = to_streamed_response_wrapper(
            ca_certificates.delete,
        )


class AsyncCaCertificatesResourceWithStreamingResponse:
    def __init__(self, ca_certificates: AsyncCaCertificatesResource) -> None:
        self._ca_certificates = ca_certificates

        self.create = async_to_streamed_response_wrapper(
            ca_certificates.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            ca_certificates.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            ca_certificates.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            ca_certificates.delete,
        )
