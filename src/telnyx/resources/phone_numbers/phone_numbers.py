# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from .jobs import (
    JobsResource,
    AsyncJobsResource,
    JobsResourceWithRawResponse,
    AsyncJobsResourceWithRawResponse,
    JobsResourceWithStreamingResponse,
    AsyncJobsResourceWithStreamingResponse,
)
from .voice import (
    VoiceResource,
    AsyncVoiceResource,
    VoiceResourceWithRawResponse,
    AsyncVoiceResourceWithRawResponse,
    VoiceResourceWithStreamingResponse,
    AsyncVoiceResourceWithStreamingResponse,
)
from ...types import phone_number_list_params, phone_number_update_params, phone_number_slim_list_params
from .actions import (
    ActionsResource,
    AsyncActionsResource,
    ActionsResourceWithRawResponse,
    AsyncActionsResourceWithRawResponse,
    ActionsResourceWithStreamingResponse,
    AsyncActionsResourceWithStreamingResponse,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from .messaging import (
    MessagingResource,
    AsyncMessagingResource,
    MessagingResourceWithRawResponse,
    AsyncMessagingResourceWithRawResponse,
    MessagingResourceWithStreamingResponse,
    AsyncMessagingResourceWithStreamingResponse,
)
from .voicemail import (
    VoicemailResource,
    AsyncVoicemailResource,
    VoicemailResourceWithRawResponse,
    AsyncVoicemailResourceWithRawResponse,
    VoicemailResourceWithStreamingResponse,
    AsyncVoicemailResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination
from .csv_downloads import (
    CsvDownloadsResource,
    AsyncCsvDownloadsResource,
    CsvDownloadsResourceWithRawResponse,
    AsyncCsvDownloadsResourceWithRawResponse,
    CsvDownloadsResourceWithStreamingResponse,
    AsyncCsvDownloadsResourceWithStreamingResponse,
)
from ..._base_client import AsyncPaginator, make_request_options
from ...types.phone_number_delete_response import PhoneNumberDeleteResponse
from ...types.phone_number_update_response import PhoneNumberUpdateResponse
from ...types.numbers_phone_number_detailed import NumbersPhoneNumberDetailed
from ...types.phone_number_retrieve_response import PhoneNumberRetrieveResponse
from ...types.phone_number_slim_list_response import PhoneNumberSlimListResponse

__all__ = ["PhoneNumbersResource", "AsyncPhoneNumbersResource"]


class PhoneNumbersResource(SyncAPIResource):
    """Configure your phone numbers"""

    @cached_property
    def actions(self) -> ActionsResource:
        """Configure your phone numbers"""
        return ActionsResource(self._client)

    @cached_property
    def csv_downloads(self) -> CsvDownloadsResource:
        return CsvDownloadsResource(self._client)

    @cached_property
    def jobs(self) -> JobsResource:
        """Background jobs performed over a batch of phone numbers"""
        return JobsResource(self._client)

    @cached_property
    def messaging(self) -> MessagingResource:
        """Configure your phone numbers"""
        return MessagingResource(self._client)

    @cached_property
    def voice(self) -> VoiceResource:
        """Configure your phone numbers"""
        return VoiceResource(self._client)

    @cached_property
    def voicemail(self) -> VoicemailResource:
        """Voicemail API"""
        return VoicemailResource(self._client)

    @cached_property
    def with_raw_response(self) -> PhoneNumbersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return PhoneNumbersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PhoneNumbersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return PhoneNumbersResourceWithStreamingResponse(self)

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
    ) -> PhoneNumberRetrieveResponse:
        """
        Returns the detailed configuration and current state of the phone number
        identified by `id`.

        ### Get this number's emergency address

        If `emergency_address_id` is set, use it with
        `GET /v2/addresses/{emergency_address_id}` to retrieve the address. The response
        also includes `emergency_enabled` and `emergency_status`.

        See
        [Retrieve an address](https://developers.telnyx.com/api-reference/addresses/retrieve-an-address).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/phone_numbers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberRetrieveResponse,
        )

    def update(
        self,
        phone_number_id: str,
        *,
        billing_group_id: str | Omit = omit,
        connection_id: str | Omit = omit,
        customer_reference: str | Omit = omit,
        deletion_lock_enabled: bool | Omit = omit,
        external_pin: str | Omit = omit,
        hd_voice_enabled: bool | Omit = omit,
        noise_suppression: Literal["inbound", "outbound", "both", "disabled"] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PhoneNumberUpdateResponse:
        """Updates the configurable settings of the specified phone number.

        The response
        contains the complete updated phone-number representation.

        Args:
          billing_group_id: Identifies the billing group associated with the phone number.

          connection_id: Identifies the connection associated with the phone number.

          customer_reference: A customer reference string for customer look ups.

          deletion_lock_enabled: Enables deletion lock for the phone number. The lock can be disabled by setting
              this field to false through PATCH /phone_numbers/{id}.

          external_pin: If someone attempts to port your phone number away from Telnyx and your phone
              number has an external PIN set, we will attempt to verify that you provided the
              correct external PIN to the winning carrier. Note that not all carriers
              cooperate with this security mechanism.

          hd_voice_enabled: Indicates whether HD voice is enabled for this number.

          noise_suppression: Direction in which noise suppression is applied, or disabled.

          tags: A list of user-assigned tags to help organize phone numbers.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number_id:
            raise ValueError(f"Expected a non-empty value for `phone_number_id` but received {phone_number_id!r}")
        return self._patch(
            path_template("/phone_numbers/{phone_number_id}", phone_number_id=phone_number_id),
            body=maybe_transform(
                {
                    "billing_group_id": billing_group_id,
                    "connection_id": connection_id,
                    "customer_reference": customer_reference,
                    "deletion_lock_enabled": deletion_lock_enabled,
                    "external_pin": external_pin,
                    "hd_voice_enabled": hd_voice_enabled,
                    "noise_suppression": noise_suppression,
                    "tags": tags,
                },
                phone_number_update_params.PhoneNumberUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberUpdateResponse,
        )

    def list(
        self,
        *,
        filter: phone_number_list_params.Filter | Omit = omit,
        handle_messaging_profile_error: Literal["true", "false"] | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        sort: Literal["purchased_at", "phone_number", "connection_name", "usage_payment_method", "tags", "-tags"]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[NumbersPhoneNumberDetailed]:
        """Returns phone numbers associated with the account.

        Results support pagination,
        sorting, and filters for number attributes, status, source, connections, billing
        groups, emergency addresses, tags, and customer references.

        Args:
          filter: Consolidated filter parameter (deepObject style). Originally: filter[tag],
              filter[phone_number], filter[status], filter[country_iso_alpha2],
              filter[connection_id], filter[voice.connection_name],
              filter[voice.usage_payment_method], filter[billing_group_id],
              filter[emergency_address_id], filter[customer_reference], filter[number_type],
              filter[source]

          handle_messaging_profile_error: Although it is an infrequent occurrence, due to the highly distributed nature of
              the Telnyx platform, it is possible that there will be an issue when loading in
              Messaging Profile information. As such, when this parameter is set to `true` and
              an error in fetching this information occurs, messaging profile related fields
              will be omitted in the response and an error message will be included instead of
              returning a 503 error.

          sort: Specifies the sort order for results. If not given, results are sorted by
              created_at in descending order.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/phone_numbers",
            page=SyncDefaultFlatPagination[NumbersPhoneNumberDetailed],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter": filter,
                        "handle_messaging_profile_error": handle_messaging_profile_error,
                        "page_number": page_number,
                        "page_size": page_size,
                        "sort": sort,
                    },
                    phone_number_list_params.PhoneNumberListParams,
                ),
            ),
            model=NumbersPhoneNumberDetailed,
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
    ) -> PhoneNumberDeleteResponse:
        """Deletes the specified phone number from the account.

        The response contains the
        phone number's final deleted representation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/phone_numbers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberDeleteResponse,
        )

    def slim_list(
        self,
        *,
        filter: phone_number_slim_list_params.Filter | Omit = omit,
        include_connection: bool | Omit = omit,
        include_tags: bool | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        sort: Literal["purchased_at", "phone_number", "connection_name", "usage_payment_method", "tags", "-tags"]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[PhoneNumberSlimListResponse]:
        """
        List phone numbers, This endpoint is a lighter version of the /phone_numbers
        endpoint having higher performance and rate limit.

        Args:
          filter: Consolidated filter parameter (deepObject style). Originally: filter[tag],
              filter[phone_number], filter[status], filter[country_iso_alpha2],
              filter[connection_id], filter[voice.connection_name],
              filter[voice.usage_payment_method], filter[billing_group_id],
              filter[emergency_address_id], filter[customer_reference], filter[number_type],
              filter[source]

          include_connection: Include the connection associated with the phone number.

          include_tags: Include the tags associated with the phone number.

          sort: Specifies the sort order for results. If not given, results are sorted by
              created_at in descending order.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/phone_numbers/slim",
            page=SyncDefaultFlatPagination[PhoneNumberSlimListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter": filter,
                        "include_connection": include_connection,
                        "include_tags": include_tags,
                        "page_number": page_number,
                        "page_size": page_size,
                        "sort": sort,
                    },
                    phone_number_slim_list_params.PhoneNumberSlimListParams,
                ),
            ),
            model=PhoneNumberSlimListResponse,
        )


class AsyncPhoneNumbersResource(AsyncAPIResource):
    """Configure your phone numbers"""

    @cached_property
    def actions(self) -> AsyncActionsResource:
        """Configure your phone numbers"""
        return AsyncActionsResource(self._client)

    @cached_property
    def csv_downloads(self) -> AsyncCsvDownloadsResource:
        return AsyncCsvDownloadsResource(self._client)

    @cached_property
    def jobs(self) -> AsyncJobsResource:
        """Background jobs performed over a batch of phone numbers"""
        return AsyncJobsResource(self._client)

    @cached_property
    def messaging(self) -> AsyncMessagingResource:
        """Configure your phone numbers"""
        return AsyncMessagingResource(self._client)

    @cached_property
    def voice(self) -> AsyncVoiceResource:
        """Configure your phone numbers"""
        return AsyncVoiceResource(self._client)

    @cached_property
    def voicemail(self) -> AsyncVoicemailResource:
        """Voicemail API"""
        return AsyncVoicemailResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncPhoneNumbersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPhoneNumbersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPhoneNumbersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncPhoneNumbersResourceWithStreamingResponse(self)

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
    ) -> PhoneNumberRetrieveResponse:
        """
        Returns the detailed configuration and current state of the phone number
        identified by `id`.

        ### Get this number's emergency address

        If `emergency_address_id` is set, use it with
        `GET /v2/addresses/{emergency_address_id}` to retrieve the address. The response
        also includes `emergency_enabled` and `emergency_status`.

        See
        [Retrieve an address](https://developers.telnyx.com/api-reference/addresses/retrieve-an-address).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/phone_numbers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberRetrieveResponse,
        )

    async def update(
        self,
        phone_number_id: str,
        *,
        billing_group_id: str | Omit = omit,
        connection_id: str | Omit = omit,
        customer_reference: str | Omit = omit,
        deletion_lock_enabled: bool | Omit = omit,
        external_pin: str | Omit = omit,
        hd_voice_enabled: bool | Omit = omit,
        noise_suppression: Literal["inbound", "outbound", "both", "disabled"] | Omit = omit,
        tags: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PhoneNumberUpdateResponse:
        """Updates the configurable settings of the specified phone number.

        The response
        contains the complete updated phone-number representation.

        Args:
          billing_group_id: Identifies the billing group associated with the phone number.

          connection_id: Identifies the connection associated with the phone number.

          customer_reference: A customer reference string for customer look ups.

          deletion_lock_enabled: Enables deletion lock for the phone number. The lock can be disabled by setting
              this field to false through PATCH /phone_numbers/{id}.

          external_pin: If someone attempts to port your phone number away from Telnyx and your phone
              number has an external PIN set, we will attempt to verify that you provided the
              correct external PIN to the winning carrier. Note that not all carriers
              cooperate with this security mechanism.

          hd_voice_enabled: Indicates whether HD voice is enabled for this number.

          noise_suppression: Direction in which noise suppression is applied, or disabled.

          tags: A list of user-assigned tags to help organize phone numbers.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number_id:
            raise ValueError(f"Expected a non-empty value for `phone_number_id` but received {phone_number_id!r}")
        return await self._patch(
            path_template("/phone_numbers/{phone_number_id}", phone_number_id=phone_number_id),
            body=await async_maybe_transform(
                {
                    "billing_group_id": billing_group_id,
                    "connection_id": connection_id,
                    "customer_reference": customer_reference,
                    "deletion_lock_enabled": deletion_lock_enabled,
                    "external_pin": external_pin,
                    "hd_voice_enabled": hd_voice_enabled,
                    "noise_suppression": noise_suppression,
                    "tags": tags,
                },
                phone_number_update_params.PhoneNumberUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberUpdateResponse,
        )

    def list(
        self,
        *,
        filter: phone_number_list_params.Filter | Omit = omit,
        handle_messaging_profile_error: Literal["true", "false"] | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        sort: Literal["purchased_at", "phone_number", "connection_name", "usage_payment_method", "tags", "-tags"]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[NumbersPhoneNumberDetailed, AsyncDefaultFlatPagination[NumbersPhoneNumberDetailed]]:
        """Returns phone numbers associated with the account.

        Results support pagination,
        sorting, and filters for number attributes, status, source, connections, billing
        groups, emergency addresses, tags, and customer references.

        Args:
          filter: Consolidated filter parameter (deepObject style). Originally: filter[tag],
              filter[phone_number], filter[status], filter[country_iso_alpha2],
              filter[connection_id], filter[voice.connection_name],
              filter[voice.usage_payment_method], filter[billing_group_id],
              filter[emergency_address_id], filter[customer_reference], filter[number_type],
              filter[source]

          handle_messaging_profile_error: Although it is an infrequent occurrence, due to the highly distributed nature of
              the Telnyx platform, it is possible that there will be an issue when loading in
              Messaging Profile information. As such, when this parameter is set to `true` and
              an error in fetching this information occurs, messaging profile related fields
              will be omitted in the response and an error message will be included instead of
              returning a 503 error.

          sort: Specifies the sort order for results. If not given, results are sorted by
              created_at in descending order.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/phone_numbers",
            page=AsyncDefaultFlatPagination[NumbersPhoneNumberDetailed],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter": filter,
                        "handle_messaging_profile_error": handle_messaging_profile_error,
                        "page_number": page_number,
                        "page_size": page_size,
                        "sort": sort,
                    },
                    phone_number_list_params.PhoneNumberListParams,
                ),
            ),
            model=NumbersPhoneNumberDetailed,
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
    ) -> PhoneNumberDeleteResponse:
        """Deletes the specified phone number from the account.

        The response contains the
        phone number's final deleted representation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/phone_numbers/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PhoneNumberDeleteResponse,
        )

    def slim_list(
        self,
        *,
        filter: phone_number_slim_list_params.Filter | Omit = omit,
        include_connection: bool | Omit = omit,
        include_tags: bool | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        sort: Literal["purchased_at", "phone_number", "connection_name", "usage_payment_method", "tags", "-tags"]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[PhoneNumberSlimListResponse, AsyncDefaultFlatPagination[PhoneNumberSlimListResponse]]:
        """
        List phone numbers, This endpoint is a lighter version of the /phone_numbers
        endpoint having higher performance and rate limit.

        Args:
          filter: Consolidated filter parameter (deepObject style). Originally: filter[tag],
              filter[phone_number], filter[status], filter[country_iso_alpha2],
              filter[connection_id], filter[voice.connection_name],
              filter[voice.usage_payment_method], filter[billing_group_id],
              filter[emergency_address_id], filter[customer_reference], filter[number_type],
              filter[source]

          include_connection: Include the connection associated with the phone number.

          include_tags: Include the tags associated with the phone number.

          sort: Specifies the sort order for results. If not given, results are sorted by
              created_at in descending order.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/phone_numbers/slim",
            page=AsyncDefaultFlatPagination[PhoneNumberSlimListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "filter": filter,
                        "include_connection": include_connection,
                        "include_tags": include_tags,
                        "page_number": page_number,
                        "page_size": page_size,
                        "sort": sort,
                    },
                    phone_number_slim_list_params.PhoneNumberSlimListParams,
                ),
            ),
            model=PhoneNumberSlimListResponse,
        )


class PhoneNumbersResourceWithRawResponse:
    def __init__(self, phone_numbers: PhoneNumbersResource) -> None:
        self._phone_numbers = phone_numbers

        self.retrieve = to_raw_response_wrapper(
            phone_numbers.retrieve,
        )
        self.update = to_raw_response_wrapper(
            phone_numbers.update,
        )
        self.list = to_raw_response_wrapper(
            phone_numbers.list,
        )
        self.delete = to_raw_response_wrapper(
            phone_numbers.delete,
        )
        self.slim_list = to_raw_response_wrapper(
            phone_numbers.slim_list,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithRawResponse:
        """Configure your phone numbers"""
        return ActionsResourceWithRawResponse(self._phone_numbers.actions)

    @cached_property
    def csv_downloads(self) -> CsvDownloadsResourceWithRawResponse:
        return CsvDownloadsResourceWithRawResponse(self._phone_numbers.csv_downloads)

    @cached_property
    def jobs(self) -> JobsResourceWithRawResponse:
        """Background jobs performed over a batch of phone numbers"""
        return JobsResourceWithRawResponse(self._phone_numbers.jobs)

    @cached_property
    def messaging(self) -> MessagingResourceWithRawResponse:
        """Configure your phone numbers"""
        return MessagingResourceWithRawResponse(self._phone_numbers.messaging)

    @cached_property
    def voice(self) -> VoiceResourceWithRawResponse:
        """Configure your phone numbers"""
        return VoiceResourceWithRawResponse(self._phone_numbers.voice)

    @cached_property
    def voicemail(self) -> VoicemailResourceWithRawResponse:
        """Voicemail API"""
        return VoicemailResourceWithRawResponse(self._phone_numbers.voicemail)


class AsyncPhoneNumbersResourceWithRawResponse:
    def __init__(self, phone_numbers: AsyncPhoneNumbersResource) -> None:
        self._phone_numbers = phone_numbers

        self.retrieve = async_to_raw_response_wrapper(
            phone_numbers.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            phone_numbers.update,
        )
        self.list = async_to_raw_response_wrapper(
            phone_numbers.list,
        )
        self.delete = async_to_raw_response_wrapper(
            phone_numbers.delete,
        )
        self.slim_list = async_to_raw_response_wrapper(
            phone_numbers.slim_list,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithRawResponse:
        """Configure your phone numbers"""
        return AsyncActionsResourceWithRawResponse(self._phone_numbers.actions)

    @cached_property
    def csv_downloads(self) -> AsyncCsvDownloadsResourceWithRawResponse:
        return AsyncCsvDownloadsResourceWithRawResponse(self._phone_numbers.csv_downloads)

    @cached_property
    def jobs(self) -> AsyncJobsResourceWithRawResponse:
        """Background jobs performed over a batch of phone numbers"""
        return AsyncJobsResourceWithRawResponse(self._phone_numbers.jobs)

    @cached_property
    def messaging(self) -> AsyncMessagingResourceWithRawResponse:
        """Configure your phone numbers"""
        return AsyncMessagingResourceWithRawResponse(self._phone_numbers.messaging)

    @cached_property
    def voice(self) -> AsyncVoiceResourceWithRawResponse:
        """Configure your phone numbers"""
        return AsyncVoiceResourceWithRawResponse(self._phone_numbers.voice)

    @cached_property
    def voicemail(self) -> AsyncVoicemailResourceWithRawResponse:
        """Voicemail API"""
        return AsyncVoicemailResourceWithRawResponse(self._phone_numbers.voicemail)


class PhoneNumbersResourceWithStreamingResponse:
    def __init__(self, phone_numbers: PhoneNumbersResource) -> None:
        self._phone_numbers = phone_numbers

        self.retrieve = to_streamed_response_wrapper(
            phone_numbers.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            phone_numbers.update,
        )
        self.list = to_streamed_response_wrapper(
            phone_numbers.list,
        )
        self.delete = to_streamed_response_wrapper(
            phone_numbers.delete,
        )
        self.slim_list = to_streamed_response_wrapper(
            phone_numbers.slim_list,
        )

    @cached_property
    def actions(self) -> ActionsResourceWithStreamingResponse:
        """Configure your phone numbers"""
        return ActionsResourceWithStreamingResponse(self._phone_numbers.actions)

    @cached_property
    def csv_downloads(self) -> CsvDownloadsResourceWithStreamingResponse:
        return CsvDownloadsResourceWithStreamingResponse(self._phone_numbers.csv_downloads)

    @cached_property
    def jobs(self) -> JobsResourceWithStreamingResponse:
        """Background jobs performed over a batch of phone numbers"""
        return JobsResourceWithStreamingResponse(self._phone_numbers.jobs)

    @cached_property
    def messaging(self) -> MessagingResourceWithStreamingResponse:
        """Configure your phone numbers"""
        return MessagingResourceWithStreamingResponse(self._phone_numbers.messaging)

    @cached_property
    def voice(self) -> VoiceResourceWithStreamingResponse:
        """Configure your phone numbers"""
        return VoiceResourceWithStreamingResponse(self._phone_numbers.voice)

    @cached_property
    def voicemail(self) -> VoicemailResourceWithStreamingResponse:
        """Voicemail API"""
        return VoicemailResourceWithStreamingResponse(self._phone_numbers.voicemail)


class AsyncPhoneNumbersResourceWithStreamingResponse:
    def __init__(self, phone_numbers: AsyncPhoneNumbersResource) -> None:
        self._phone_numbers = phone_numbers

        self.retrieve = async_to_streamed_response_wrapper(
            phone_numbers.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            phone_numbers.update,
        )
        self.list = async_to_streamed_response_wrapper(
            phone_numbers.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            phone_numbers.delete,
        )
        self.slim_list = async_to_streamed_response_wrapper(
            phone_numbers.slim_list,
        )

    @cached_property
    def actions(self) -> AsyncActionsResourceWithStreamingResponse:
        """Configure your phone numbers"""
        return AsyncActionsResourceWithStreamingResponse(self._phone_numbers.actions)

    @cached_property
    def csv_downloads(self) -> AsyncCsvDownloadsResourceWithStreamingResponse:
        return AsyncCsvDownloadsResourceWithStreamingResponse(self._phone_numbers.csv_downloads)

    @cached_property
    def jobs(self) -> AsyncJobsResourceWithStreamingResponse:
        """Background jobs performed over a batch of phone numbers"""
        return AsyncJobsResourceWithStreamingResponse(self._phone_numbers.jobs)

    @cached_property
    def messaging(self) -> AsyncMessagingResourceWithStreamingResponse:
        """Configure your phone numbers"""
        return AsyncMessagingResourceWithStreamingResponse(self._phone_numbers.messaging)

    @cached_property
    def voice(self) -> AsyncVoiceResourceWithStreamingResponse:
        """Configure your phone numbers"""
        return AsyncVoiceResourceWithStreamingResponse(self._phone_numbers.voice)

    @cached_property
    def voicemail(self) -> AsyncVoicemailResourceWithStreamingResponse:
        """Voicemail API"""
        return AsyncVoicemailResourceWithStreamingResponse(self._phone_numbers.voicemail)
