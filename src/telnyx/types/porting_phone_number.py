# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel
from .porting_order_activation_status import PortingOrderActivationStatus

__all__ = ["PortingPhoneNumber"]


class PortingPhoneNumber(BaseModel):
    activation_status: Optional[PortingOrderActivationStatus] = None
    """Activation status"""

    phone_number: Optional[str] = None
    """E164 formatted phone number"""

    phone_number_type: Optional[
        Literal[
            "landline",
            "local",
            "localcommercial",
            "mobile",
            "multipurpose",
            "national",
            "other",
            "shared_cost",
            "toll_free",
        ]
    ] = None
    """The type of the phone number"""

    portability_status: Optional[Literal["pending", "confirmed", "provisional"]] = None
    """
    Specifies whether Telnyx is able to confirm portability this number in the
    United States & Canada. International phone numbers are provisional by default.
    """

    porting_order_id: Optional[str] = None
    """Identifies the associated port request"""

    porting_order_status: Optional[
        Literal[
            "draft",
            "in-process",
            "submitted",
            "exception",
            "foc-date-confirmed",
            "activation-in-progress",
            "cancel-pending",
            "ported",
            "cancelled",
        ]
    ] = None
    """The current status of the porting order"""

    record_type: Optional[str] = None
    """Identifies the type of the resource."""

    requirements_status: Optional[
        Literal["requirement-info-pending", "requirement-info-under-review", "requirement-info-exception", "approved"]
    ] = None
    """The current status of the requirements in a INTL porting order"""

    support_key: Optional[str] = None
    """A key to reference this porting order when contacting Telnyx customer support"""
