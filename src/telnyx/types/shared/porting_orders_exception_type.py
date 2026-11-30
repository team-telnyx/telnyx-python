# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["PortingOrdersExceptionType", "Remediation"]


class Remediation(BaseModel):
    """
    Structured remediation steps so an agent can map the exception to a fix via the API alone
    """

    action: Literal[
        "update_order_fields",
        "upload_document",
        "create_orders",
        "assign_foc_datetime",
        "wait",
        "external_action",
        "contact_support",
    ]
    """The type of remediation action to take"""

    fields: List[str]
    """Patchable field paths to correct, empty when no field update applies"""

    required_document: Optional[Literal["loa", "invoice", "null"]] = None
    """The document to (re)upload, when applicable"""

    retryable: bool
    """Whether resubmission or polling alone can unblock the order"""


class PortingOrdersExceptionType(BaseModel):
    code: Literal[
        "ACCOUNT_NUMBER_MISMATCH",
        "ACCOUNT_NUMBER_MISMATCH_OR_MISSING",
        "ACCOUNT_NUMBER_REQUIRED",
        "ALL_DATA_MISMATCH",
        "AUTH_PERSON_MISMATCH",
        "BTN_ATN_MISMATCH",
        "DOCUMENT_BLOCKED",
        "ENTITY_NAME_MISMATCH",
        "FOC_EXPIRED",
        "FOC_REJECTED",
        "INCORRECT_LOA_TEMPLATE",
        "INCORRECT_LOSING_COMMUNICATION_PROVIDER",
        "INCORRECT_PORT_TYPE",
        "INVALID_OR_MISSING_INVOICE",
        "INVALID_OR_MISSING_LOA",
        "INVALID_SIGNATURE_ON_THE_LOA",
        "J2_PASSCODE_PIN_INVALID",
        "LOCATION_MISMATCH",
        "LSR_PENDING",
        "MAIN_BTN_PORTING",
        "MISSING_MANDATORY_REQUIREMENT",
        "MISSING_NUMBER_DETAILS",
        "NUMBER_HAS_ASSOCIATED_SERVICES",
        "ORDER_REFLOW",
        "OSP_IRRESPONSIVE",
        "OTHER",
        "PASSCODE_PIN_INVALID",
        "PHONE_NUMBER_MISMATCH",
        "PHONE_NUMBER_NOT_PORTABLE",
        "POSTAL_CODE_MISMATCH",
        "RATE_CENTER_NOT_PORTABLE",
        "RESELLER_INVALID",
        "STRANDED_SERVICES_NEED_NEW_BTN",
        "SV_CONFLICT",
        "SV_UNKNOWN_FAILURE",
        "TNS_ON_MULTIPLE_ACCOUNTS",
        "TN_BUILD_CONFLICT",
        "TN_DISCONNECTED",
        "UNAUTHORIZED_PERSON_SIGNATURE",
    ]
    """Identifier of an exception type"""

    description: str
    """Description of an exception type"""

    remediation: Remediation
    """
    Structured remediation steps so an agent can map the exception to a fix via the
    API alone
    """
