# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["UsageReportRetrieveSummaryParams"]


class UsageReportRetrieveSummaryParams(TypedDict, total=False):
    date_range: str
    """
    A date literal that sets the time range, used instead of `start_date` and
    `end_date`. The range it resolves to can span at most 31 days.
    """

    end_date: str
    """The end of the time range (exclusive).

    Usage is counted by the hour, so an hour that starts before the end is included
    in full. The maximum time range is 31 days. Format: YYYY-MM-DDTHH:mm:ssZ
    """

    start_date: str
    """The start of the time range.

    Usage is counted by the hour, so the start is rounded down to the hour. The
    maximum time range is 31 days. Format: YYYY-MM-DDTHH:mm:ssZ
    """

    authorization_bearer: str
    """Authenticates the request with your Telnyx API V2 KEY"""
