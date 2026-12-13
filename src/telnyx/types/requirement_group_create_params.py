# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

__all__ = ["RequirementGroupCreateParams", "RegulatoryRequirement"]


class RequirementGroupCreateParams(TypedDict, total=False):
    action: Required[Literal["ordering", "porting"]]

    country_code: Required[str]
    """ISO alpha 2 country code"""

    phone_number_type: Required[Literal["local", "toll_free", "mobile", "national", "shared_cost"]]

    customer_reference: str

    end_user_type: Literal["company", "individual"]
    """
    Who will hold the phone numbers ordered with this requirement group: a business
    (`company`) or a person (`individual`). Accepted for any country. Required where
    the regulatory requirements that apply differ for a company and for an
    individual, which is currently India (`IN`); omitting it there returns `422`.
    Optional elsewhere. This value is accepted on create, cannot be changed
    afterwards, and is not returned in the requirement group response.
    """

    regulatory_requirements: Iterable[RegulatoryRequirement]


class RegulatoryRequirement(TypedDict, total=False):
    field_value: str

    requirement_id: str
