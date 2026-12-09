# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..types import usage_report_list_params, usage_report_get_options_params, usage_report_retrieve_summary_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import maybe_transform, strip_not_given, async_maybe_transform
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
from ..types.usage_report_list_response import UsageReportListResponse
from ..types.usage_report_get_options_response import UsageReportGetOptionsResponse
from ..types.usage_report_retrieve_summary_response import UsageReportRetrieveSummaryResponse

__all__ = ["UsageReportsResource", "AsyncUsageReportsResource"]


class UsageReportsResource(SyncAPIResource):
    """Usage data reporting across Telnyx products"""

    @cached_property
    def with_raw_response(self) -> UsageReportsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return UsageReportsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UsageReportsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return UsageReportsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        dimensions: SequenceNotStr[str],
        metrics: SequenceNotStr[str],
        product: str,
        date_range: str | Omit = omit,
        end_date: str | Omit = omit,
        filter: str | Omit = omit,
        format: Literal["csv", "json"] | Omit = omit,
        managed_accounts: bool | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        sort: SequenceNotStr[str] | Omit = omit,
        start_date: str | Omit = omit,
        authorization_bearer: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDefaultFlatPagination[UsageReportListResponse]:
        """
        Get Telnyx usage data by product, broken out by the specified dimensions

        Args:
          dimensions: Breakout by specified product dimensions

          metrics: Specified product usage values

          product: Product to report on, for example `sip-trunking` or `messaging`. The valid
              values are the `product` values returned by `GET /usage_reports/options`;
              `GET /usage_reports/summary` returns the products with usage in a time range.

          date_range: A more user-friendly way to specify the timespan you want to filter by. More
              options can be found in the Telnyx API Reference docs.

          end_date: The end date for the time range you are interested in. The maximum time range is
              31 days. Format: YYYY-MM-DDTHH:mm:ssZ

          filter: Filter records on dimensions

          format: Specify the response format (csv or json). JSON is returned by default, even if
              not specified.

          managed_accounts: Return the aggregations for all Managed Accounts under the user making the
              request.

          sort: Specifies the sort order for results

          start_date: The start date for the time range you are interested in. The maximum time range
              is 31 days. Format: YYYY-MM-DDTHH:mm:ssZ

          authorization_bearer: Authenticates the request with your Telnyx API V2 KEY

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"authorization_bearer": authorization_bearer}), **(extra_headers or {})}
        return self._get_api_list(
            "/usage_reports",
            page=SyncDefaultFlatPagination[UsageReportListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "dimensions": dimensions,
                        "metrics": metrics,
                        "product": product,
                        "date_range": date_range,
                        "end_date": end_date,
                        "filter": filter,
                        "format": format,
                        "managed_accounts": managed_accounts,
                        "page_number": page_number,
                        "page_size": page_size,
                        "sort": sort,
                        "start_date": start_date,
                    },
                    usage_report_list_params.UsageReportListParams,
                ),
            ),
            model=UsageReportListResponse,
        )

    def get_options(
        self,
        *,
        product: str | Omit = omit,
        authorization_bearer: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UsageReportGetOptionsResponse:
        """
        Get the Usage Reports options for querying usage, including the products
        available and their respective metrics and dimensions

        Args:
          product: Product to return options (dimensions and metrics) for, for example
              `sip-trunking` or `messaging`. Omit it to return every product, which is the
              full list of valid `product` values.

          authorization_bearer: Authenticates the request with your Telnyx API V2 KEY

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"authorization_bearer": authorization_bearer}), **(extra_headers or {})}
        return self._get(
            "/usage_reports/options",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"product": product}, usage_report_get_options_params.UsageReportGetOptionsParams
                ),
            ),
            cast_to=UsageReportGetOptionsResponse,
        )

    def retrieve_summary(
        self,
        *,
        date_range: str | Omit = omit,
        end_date: str | Omit = omit,
        start_date: str | Omit = omit,
        authorization_bearer: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UsageReportRetrieveSummaryResponse:
        """
        List the products the account has usage on in the time range, with the record
        count and the total cost in each currency. Products with no usage are omitted.
        Use it to find which products to request from the usage reports endpoint.

        Provide either `date_range` or both `start_date` and `end_date`. The time range
        can span at most 31 days. Usage is counted by the hour, so the range is widened
        to whole UTC hours, and `meta` returns the range that was counted.

        Args:
          date_range: A date literal that sets the time range, used instead of `start_date` and
              `end_date`. The range it resolves to can span at most 31 days.

          end_date: The end of the time range (exclusive). Usage is counted by the hour, so an hour
              that starts before the end is included in full. The maximum time range is 31
              days. Format: YYYY-MM-DDTHH:mm:ssZ

          start_date: The start of the time range. Usage is counted by the hour, so the start is
              rounded down to the hour. The maximum time range is 31 days. Format:
              YYYY-MM-DDTHH:mm:ssZ

          authorization_bearer: Authenticates the request with your Telnyx API V2 KEY

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"authorization_bearer": authorization_bearer}), **(extra_headers or {})}
        return self._get(
            "/usage_reports/summary",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "date_range": date_range,
                        "end_date": end_date,
                        "start_date": start_date,
                    },
                    usage_report_retrieve_summary_params.UsageReportRetrieveSummaryParams,
                ),
            ),
            cast_to=UsageReportRetrieveSummaryResponse,
        )


class AsyncUsageReportsResource(AsyncAPIResource):
    """Usage data reporting across Telnyx products"""

    @cached_property
    def with_raw_response(self) -> AsyncUsageReportsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncUsageReportsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUsageReportsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncUsageReportsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        dimensions: SequenceNotStr[str],
        metrics: SequenceNotStr[str],
        product: str,
        date_range: str | Omit = omit,
        end_date: str | Omit = omit,
        filter: str | Omit = omit,
        format: Literal["csv", "json"] | Omit = omit,
        managed_accounts: bool | Omit = omit,
        page_number: int | Omit = omit,
        page_size: int | Omit = omit,
        sort: SequenceNotStr[str] | Omit = omit,
        start_date: str | Omit = omit,
        authorization_bearer: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[UsageReportListResponse, AsyncDefaultFlatPagination[UsageReportListResponse]]:
        """
        Get Telnyx usage data by product, broken out by the specified dimensions

        Args:
          dimensions: Breakout by specified product dimensions

          metrics: Specified product usage values

          product: Product to report on, for example `sip-trunking` or `messaging`. The valid
              values are the `product` values returned by `GET /usage_reports/options`;
              `GET /usage_reports/summary` returns the products with usage in a time range.

          date_range: A more user-friendly way to specify the timespan you want to filter by. More
              options can be found in the Telnyx API Reference docs.

          end_date: The end date for the time range you are interested in. The maximum time range is
              31 days. Format: YYYY-MM-DDTHH:mm:ssZ

          filter: Filter records on dimensions

          format: Specify the response format (csv or json). JSON is returned by default, even if
              not specified.

          managed_accounts: Return the aggregations for all Managed Accounts under the user making the
              request.

          sort: Specifies the sort order for results

          start_date: The start date for the time range you are interested in. The maximum time range
              is 31 days. Format: YYYY-MM-DDTHH:mm:ssZ

          authorization_bearer: Authenticates the request with your Telnyx API V2 KEY

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"authorization_bearer": authorization_bearer}), **(extra_headers or {})}
        return self._get_api_list(
            "/usage_reports",
            page=AsyncDefaultFlatPagination[UsageReportListResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "dimensions": dimensions,
                        "metrics": metrics,
                        "product": product,
                        "date_range": date_range,
                        "end_date": end_date,
                        "filter": filter,
                        "format": format,
                        "managed_accounts": managed_accounts,
                        "page_number": page_number,
                        "page_size": page_size,
                        "sort": sort,
                        "start_date": start_date,
                    },
                    usage_report_list_params.UsageReportListParams,
                ),
            ),
            model=UsageReportListResponse,
        )

    async def get_options(
        self,
        *,
        product: str | Omit = omit,
        authorization_bearer: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UsageReportGetOptionsResponse:
        """
        Get the Usage Reports options for querying usage, including the products
        available and their respective metrics and dimensions

        Args:
          product: Product to return options (dimensions and metrics) for, for example
              `sip-trunking` or `messaging`. Omit it to return every product, which is the
              full list of valid `product` values.

          authorization_bearer: Authenticates the request with your Telnyx API V2 KEY

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"authorization_bearer": authorization_bearer}), **(extra_headers or {})}
        return await self._get(
            "/usage_reports/options",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"product": product}, usage_report_get_options_params.UsageReportGetOptionsParams
                ),
            ),
            cast_to=UsageReportGetOptionsResponse,
        )

    async def retrieve_summary(
        self,
        *,
        date_range: str | Omit = omit,
        end_date: str | Omit = omit,
        start_date: str | Omit = omit,
        authorization_bearer: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UsageReportRetrieveSummaryResponse:
        """
        List the products the account has usage on in the time range, with the record
        count and the total cost in each currency. Products with no usage are omitted.
        Use it to find which products to request from the usage reports endpoint.

        Provide either `date_range` or both `start_date` and `end_date`. The time range
        can span at most 31 days. Usage is counted by the hour, so the range is widened
        to whole UTC hours, and `meta` returns the range that was counted.

        Args:
          date_range: A date literal that sets the time range, used instead of `start_date` and
              `end_date`. The range it resolves to can span at most 31 days.

          end_date: The end of the time range (exclusive). Usage is counted by the hour, so an hour
              that starts before the end is included in full. The maximum time range is 31
              days. Format: YYYY-MM-DDTHH:mm:ssZ

          start_date: The start of the time range. Usage is counted by the hour, so the start is
              rounded down to the hour. The maximum time range is 31 days. Format:
              YYYY-MM-DDTHH:mm:ssZ

          authorization_bearer: Authenticates the request with your Telnyx API V2 KEY

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"authorization_bearer": authorization_bearer}), **(extra_headers or {})}
        return await self._get(
            "/usage_reports/summary",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "date_range": date_range,
                        "end_date": end_date,
                        "start_date": start_date,
                    },
                    usage_report_retrieve_summary_params.UsageReportRetrieveSummaryParams,
                ),
            ),
            cast_to=UsageReportRetrieveSummaryResponse,
        )


class UsageReportsResourceWithRawResponse:
    def __init__(self, usage_reports: UsageReportsResource) -> None:
        self._usage_reports = usage_reports

        self.list = to_raw_response_wrapper(
            usage_reports.list,
        )
        self.get_options = to_raw_response_wrapper(
            usage_reports.get_options,
        )
        self.retrieve_summary = to_raw_response_wrapper(
            usage_reports.retrieve_summary,
        )


class AsyncUsageReportsResourceWithRawResponse:
    def __init__(self, usage_reports: AsyncUsageReportsResource) -> None:
        self._usage_reports = usage_reports

        self.list = async_to_raw_response_wrapper(
            usage_reports.list,
        )
        self.get_options = async_to_raw_response_wrapper(
            usage_reports.get_options,
        )
        self.retrieve_summary = async_to_raw_response_wrapper(
            usage_reports.retrieve_summary,
        )


class UsageReportsResourceWithStreamingResponse:
    def __init__(self, usage_reports: UsageReportsResource) -> None:
        self._usage_reports = usage_reports

        self.list = to_streamed_response_wrapper(
            usage_reports.list,
        )
        self.get_options = to_streamed_response_wrapper(
            usage_reports.get_options,
        )
        self.retrieve_summary = to_streamed_response_wrapper(
            usage_reports.retrieve_summary,
        )


class AsyncUsageReportsResourceWithStreamingResponse:
    def __init__(self, usage_reports: AsyncUsageReportsResource) -> None:
        self._usage_reports = usage_reports

        self.list = async_to_streamed_response_wrapper(
            usage_reports.list,
        )
        self.get_options = async_to_streamed_response_wrapper(
            usage_reports.get_options,
        )
        self.retrieve_summary = async_to_streamed_response_wrapper(
            usage_reports.retrieve_summary,
        )
