# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo

__all__ = [
    "TexmlApplicationListParams",
    "Filter",
    "FilterFriendlyName",
    "FilterFriendlyNameUnionMember1",
    "FilterOutboundVoiceProfileID",
    "FilterOutboundVoiceProfileIDEq",
]


class TexmlApplicationListParams(TypedDict, total=False):
    filter: Filter
    """Consolidated filter parameter (deepObject style).

    Originally: filter[outbound_voice_profile_id], filter[friendly_name]
    """

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]

    sort: Literal["created_at", "friendly_name", "active"]
    """Specifies the sort order for results.

    By default sorting direction is ascending. To have the results sorted in
    descending order add the <code> -</code> prefix.<br/><br/> That is: <ul>

      <li>
        <code>friendly_name</code>: sorts the result by the
        <code>friendly_name</code> field in ascending order.
      </li>

      <li>
        <code>-friendly_name</code>: sorts the result by the
        <code>friendly_name</code> field in descending order.
      </li>
    </ul> <br/> If not given, results are sorted by <code>created_at</code> in descending order.
    """


class FilterFriendlyNameUnionMember1(TypedDict, total=False):
    contains: str
    """
    If present, applications with <code>friendly_name</code> containing the given
    value will be returned. Matching is not case-sensitive.
    """

    eq: str
    """Exact match for friendly_name. Matching is case-sensitive."""


FilterFriendlyName: TypeAlias = Union[str, FilterFriendlyNameUnionMember1]


class FilterOutboundVoiceProfileIDEq(TypedDict, total=False):
    eq: str
    """Exact match for the associated outbound voice profile."""


FilterOutboundVoiceProfileID: TypeAlias = Union[str, FilterOutboundVoiceProfileIDEq]


class Filter(TypedDict, total=False):
    """Consolidated filter parameter (deepObject style).

    Originally: filter[outbound_voice_profile_id], filter[friendly_name]
    """

    friendly_name: FilterFriendlyName
    """
    If present, applications with <code>friendly_name</code> exactly matching the
    given value will be returned. Matching is case-sensitive.
    """

    outbound_voice_profile_id: FilterOutboundVoiceProfileID
    """
    If present, only applications associated with the given outbound voice profile
    will be returned. Matching is exact.
    """
