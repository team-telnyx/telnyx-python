# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["AvailablePhoneNumberListParams", "Filter", "FilterPhoneNumber"]


class AvailablePhoneNumberListParams(TypedDict, total=False):
    filter: Filter
    """Consolidated filter parameter (deepObject style).

    Originally: filter[phone_number], filter[locality], filter[administrative_area],
    filter[country_code], filter[national_destination_code], filter[rate_center],
    filter[phone_number_type], filter[features], filter[limit], filter[best_effort],
    filter[quickship], filter[reservable], filter[exclude_held_numbers]
    """


class FilterPhoneNumber(TypedDict, total=False):
    """Filter phone numbers by pattern matching."""

    contains: str
    """
    Filter numbers containing a pattern (excludes NDC if used with
    `national_destination_code` filter).
    """

    ends_with: str
    """
    Filter numbers ending with a pattern (excludes NDC if used with
    `national_destination_code` filter).
    """

    starts_with: str
    """
    Filter numbers starting with a pattern (excludes NDC if used with
    `national_destination_code` filter).
    """


class Filter(TypedDict, total=False):
    """Consolidated filter parameter (deepObject style).

    Originally: filter[phone_number], filter[locality], filter[administrative_area], filter[country_code], filter[national_destination_code], filter[rate_center], filter[phone_number_type], filter[features], filter[limit], filter[best_effort], filter[quickship], filter[reservable], filter[exclude_held_numbers]
    """

    administrative_area: str
    """Find numbers in a particular US state or CA province."""

    aged_numbers: bool
    """
    When true, filters available warehouse inventory to numbers whose modified_on
    timestamp is at least 120 days old. Reserved or held numbers are not subject to
    this age condition; behavior for other inventory providers may differ.
    """

    best_effort: bool
    """Filter to determine if best effort results should be included.

    Only available in USA/CANADA.
    """

    consecutive: int
    """Return consecutive blocks of available numbers.

    Determines the block size for consecutive number search.
    """

    country_code: str
    """Filter phone numbers by country."""

    exclude_held_numbers: bool
    """
    Filter to exclude phone numbers that are currently on hold/reserved for your
    account.
    """

    exclude_prev_owned_numbers: bool
    """When true, excludes numbers previously owned by the account."""

    features: List[
        Literal[
            "sms",
            "mms",
            "voice",
            "fax",
            "emergency",
            "hd_voice",
            "international_sms",
            "local_calling",
            "sms_in",
            "sms_out",
        ]
    ]
    """Filter phone numbers with specific features."""

    international_sms_capable: bool
    """Filter to numbers that support international SMS."""

    limit: int
    """Limits the number of results.

    Defaults to 50. Values above the normal limit of 500 are clamped;
    account-specific limits may differ.
    """

    locality: str
    """Filter phone numbers by city."""

    national_destination_code: SequenceNotStr[str]
    """Filter by the national destination code (area code) of the number.

    Accepts a single value, a comma-separated list, or repeated parameters.
    """

    only_reserved_numbers: bool
    """When true, returns only numbers currently reserved for the account."""

    phone_number: FilterPhoneNumber
    """Filter phone numbers by pattern matching."""

    phone_number_type: Literal["local", "toll_free", "mobile", "national", "shared_cost"]
    """Filter phone numbers by number type."""

    quickship: bool
    """
    Filter to exclude phone numbers that need additional time after to purchase to
    activate. Only applicable for +1 toll_free numbers.
    """

    rate_center: str
    """Filter phone numbers by rate center.

    This filter is only applicable to USA and Canada numbers.
    """

    reservable: bool
    """Filter to ensure only numbers that can be reserved are included in the results."""

    telnyx_bundle: bool
    """
    When true, filters for numbers eligible for a Telnyx bundle, not numbers already
    assigned to a bundle.
    """
