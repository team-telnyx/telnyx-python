# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Literal, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["IamRetrieveAccessLogsParams"]


class IamRetrieveAccessLogsParams(TypedDict, total=False):
    end_time: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The end of the time range, in ISO 8601. Defaults to now."""

    filter_action: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[action]")]
    """Keeps the entries for these actions. One value, or several separated by commas."""

    filter_cred_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[cred_id]")]
    """Keeps the requests made with these credentials, such as an API key ID.

    One value, or several separated by commas.
    """

    filter_decision_reason: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[decision_reason]")]
    """Keeps the entries with these reasons.

    One value, or several separated by commas.
    """

    filter_decision: Annotated[Literal["allow", "deny"], PropertyInfo(alias="filter[decision]")]
    """Keeps the allowed or the refused requests."""

    filter_request_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[request_id]")]
    """Keeps the entries of these requests. One value, or several separated by commas."""

    filter_role_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[role_id]")]
    """Keeps the entries where these roles allowed or denied the request.

    One value, or several separated by commas.
    """

    filter_service_account_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[service_account_id]")]
    """Keeps the requests of these service accounts.

    One value, or several separated by commas.
    """

    filter_user_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[user_id]")]
    """Keeps the requests of these users. One value, or several separated by commas."""

    page_after: Annotated[str, PropertyInfo(alias="page[after]")]
    """The cursor of the next page, from `metadata.cursors.after`."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """The number of entries per page."""

    start_time: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The start of the time range, in ISO 8601.

    Defaults to 14 days before `end_time`.
    """
