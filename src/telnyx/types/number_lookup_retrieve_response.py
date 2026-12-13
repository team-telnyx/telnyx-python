# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = [
    "NumberLookupRetrieveResponse",
    "Data",
    "DataCallerIdentity",
    "DataCallerIdentityAddress",
    "DataCallerIdentityDemographics",
    "DataCallerName",
    "DataCarrier",
    "DataEnhancedCallerName",
    "DataNnidOverride",
    "DataPortability",
]


class DataCallerIdentityAddress(BaseModel):
    """Postal address associated with the phone number's owner."""

    city: Optional[str] = None
    """City."""

    country_code: Optional[str] = None
    """Two-letter ISO 3166-1 country code."""

    delivery_point: Optional[str] = None
    """
    Delivery-point classification of the address, for example `SingleUnit`,
    `MultiUnit`, `POBox`, or `PartialAddress`. Null when not available.
    """

    entity_linked_since: Optional[str] = None
    """Approximate date the owner was first associated with this address, if available.

    Null when not available.
    """

    is_active: Optional[bool] = None
    """Whether the address is currently active for the owner. Null when not available."""

    location_type: Optional[str] = None
    """Classification of the address, for example `Address` or `ZipPlus4`.

    Null when not available.
    """

    postal_code: Optional[str] = None
    """Postal or ZIP code."""

    state_code: Optional[str] = None
    """Two-letter state or province code."""

    street_line_1: Optional[str] = None
    """First line of the street address."""

    street_line_2: Optional[str] = None
    """Second line of the street address, if any."""

    zip4: Optional[str] = None
    """ZIP+4 extension, if available."""


class DataCallerIdentityDemographics(BaseModel):
    """Demographic detail for a person owner.

    Present on a successful lookup; its fields are null for a business.
    """

    age_range: Optional[str] = None
    """Owner's approximate age range. Null for a business or when not available."""

    gender: Optional[str] = None
    """Owner's gender as provided by the identity data source.

    Null for a business or when not available.
    """


class DataCallerIdentity(BaseModel):
    """
    Identity information for the phone number's owner — name and postal address plus additional identity, line, and demographic detail. Populated when `type=caller-identity` is requested. Person-only fields (name parts, demographics) are null for a business.
    """

    address: Optional[DataCallerIdentityAddress] = None
    """Postal address associated with the phone number's owner."""

    alternate_names: Optional[List[str]] = None
    """Other names associated with the owner, de-duplicated. Null when not available."""

    carrier: Optional[str] = None
    """The identity data source's view of the carrier.

    May differ from the LRN-derived carrier data. Null when not available.
    """

    confidence_score: Optional[float] = None
    """
    How strongly the phone number is linked to the returned name, on a scale of 50
    to 90 (higher means more supporting signals). Reflects signal strength, not
    probability: 70 indicates stronger, more consistent evidence than 60, not a 70%
    chance of being correct. As a guide, 70+ is high confidence, 60 moderate, and 50
    limited. Below 50 no name is returned, so scores under 50 are never present.
    """

    country_calling_code: Optional[str] = None
    """The number's country calling (dial) code. Null when not available."""

    demographics: Optional[DataCallerIdentityDemographics] = None
    """Demographic detail for a person owner.

    Present on a successful lookup; its fields are null for a business.
    """

    entity_linked_since: Optional[str] = None
    """
    Approximate date the owner was first associated with this phone number, if
    available. Null when not available.
    """

    entity_type: Optional[Literal["person", "business"]] = None
    """Whether the number's owner is a `person` or a `business`.

    Null when not available.
    """

    error_code: Optional[str] = None
    """
    A lookup-specific error code if the identity could not be resolved; otherwise
    null.
    """

    first_name: Optional[str] = None
    """Owner's first name. Returned for a person; null for a business."""

    industry: Optional[List[str]] = None
    """Industries associated with a business owner.

    Empty array when none; null on a failed lookup.
    """

    is_commercial: Optional[bool] = None
    """Whether the line is commercial (a business indicator). Null when not available."""

    is_prepaid: Optional[bool] = None
    """Whether the line is prepaid. Null when not available."""

    is_valid: Optional[bool] = None
    """The identity data source's view of whether the number is valid.

    May differ from the top-level `valid_number`, which comes from LRN data. Null
    when not available.
    """

    last_name: Optional[str] = None
    """Owner's last name. Returned for a person; null for a business."""

    line_type: Optional[
        Literal["landline", "mobile", "fixed_voip", "non_fixed_voip", "premium", "toll_free", "voicemail", "other"]
    ] = None
    """
    The identity data source's view of the line type, at finer granularity than
    `portability.line_type`. May disagree with `portability.*`, which comes from LRN
    data. Null when not available.
    """

    middle_name: Optional[str] = None
    """Owner's middle name. Returned for a person; null for a business."""

    name: Optional[str] = None
    """The name associated with the phone number."""

    phone_number: Optional[str] = None
    """The looked-up phone number, echoed back for request/response verification."""

    warnings: Optional[
        List[Literal["invalid_input", "missing_input", "international_not_authorized", "not_available"]]
    ] = None
    """Warnings about the request, as Telnyx-owned codes.

    Null or empty when there are none.
    """


class DataCallerName(BaseModel):
    caller_name: Optional[str] = None
    """The name of the requested phone number's owner as per the CNAM database"""

    error_code: Optional[str] = None
    """
    A caller-name lookup specific error code, expressed as a stringified 5-digit
    integer
    """


class DataCarrier(BaseModel):
    error_code: Optional[str] = None
    """Unused"""

    mobile_country_code: Optional[str] = None
    """
    Region code that matches the specific country calling code if the requested
    phone number type is mobile
    """

    mobile_network_code: Optional[str] = None
    """
    National destination code (NDC), with a 0 prefix, if an NDC is found and the
    requested phone number type is mobile
    """

    name: Optional[str] = None
    """
    SPID (Service Provider ID) name, if the requested phone number has been ported;
    otherwise, the name of carrier who owns the phone number block
    """

    normalized_carrier: Optional[str] = None
    """If known to Telnyx and applicable, the primary network carrier."""

    type: Optional[
        Literal[
            "fixed line",
            "mobile",
            "voip",
            "fixed line or mobile",
            "toll free",
            "premium rate",
            "shared cost",
            "personal number",
            "pager",
            "uan",
            "voicemail",
            "unknown",
        ]
    ] = None
    """
    A phone number type that identifies the type of service associated with the
    requested phone number
    """


class DataEnhancedCallerName(BaseModel):
    """Enhanced caller name for the phone number's owner.

    Populated when `type=enhanced-caller-name` is requested.
    """

    caller_name: Optional[str] = None
    """The name associated with the phone number."""

    entity_type: Optional[str] = None
    """
    The entity type of the phone number's owner, from the enhanced caller name data
    source — `Person` or `Business`. Null when not available.
    """

    error_code: Optional[str] = None
    """
    A lookup-specific error code if the enhanced caller name could not be resolved;
    otherwise null.
    """


class DataNnidOverride(BaseModel):
    """
    Network number ID (NNID) override for the phone number, when one applies (available only to accounts enabled for NNID); otherwise null.
    """

    name: Optional[str] = None
    """Name associated with the NNID."""

    nnid: Optional[str] = None
    """The network number ID."""

    type: Optional[str] = None
    """The NNID type."""


class DataPortability(BaseModel):
    """Number portability data for North American (NANP) numbers.

    Full portability data (the complete LRN, ported status and date, and SPID and alternate SPID details) comes from NPAC and is licensed. It is returned only to accounts approved as Permitted NPAC Users, such as verified PTRS providers. For other accounts, `lrn` is masked after the first six digits (for example, `224570XXXX`), `ported_status`, `ported_date`, `spid`, `spid_carrier_type`, and the `altspid` fields are empty strings, and `line_type` and `spid_carrier_name` are derived from LERG data for the number block rather than from NPAC. Contact support to request Permitted NPAC User access.
    """

    altspid: Optional[str] = None
    """Alternative SPID (Service Provider ID).

    Often used when a carrier is using a number from another carrier. Empty string
    unless the account is a Permitted NPAC User.
    """

    altspid_carrier_name: Optional[str] = None
    """Alternative service provider name.

    Empty string unless the account is a Permitted NPAC User.
    """

    altspid_carrier_type: Optional[str] = None
    """Alternative service provider type.

    Empty string unless the account is a Permitted NPAC User.
    """

    city: Optional[str] = None
    """
    City name extracted from the locality in the Local Exchange Routing Guide (LERG)
    database
    """

    line_type: Optional[
        Literal[
            "fixed line",
            "mobile",
            "voip",
            "fixed line or mobile",
            "toll free",
            "premium rate",
            "shared cost",
            "personal number",
            "pager",
            "uan",
            "voicemail",
            "unknown",
        ]
    ] = None
    """The line type of the phone number.

    Uses the same value set as carrier.type; see the API reference for the full
    list. For Permitted NPAC Users this reflects the number's current service type
    in NPAC, including ports between wireless and wireline; for other accounts it is
    derived from the LERG type of the number block and does not reflect ports.
    """

    lrn: Optional[str] = None
    """Local Routing Number, if assigned to the requested phone number.

    The full 10-digit LRN is returned only to Permitted NPAC Users; for other
    accounts it is masked after the first six digits (for example, `224570XXXX`).
    """

    ocn: Optional[str] = None
    """
    Operating Company Name (OCN) as per the Local Exchange Routing Guide (LERG)
    database
    """

    ported_date: Optional[str] = None
    """ISO-formatted date when the requested phone number has been ported.

    Empty string unless the account is a Permitted NPAC User.
    """

    ported_status: Optional[Literal["Y", "N", ""]] = None
    """Indicates whether or not the requested phone number has been ported.

    Empty string unless the account is a Permitted NPAC User.
    """

    spid: Optional[str] = None
    """SPID (Service Provider ID).

    Empty string unless the account is a Permitted NPAC User.
    """

    spid_carrier_name: Optional[str] = None
    """Service provider name.

    For Permitted NPAC Users this is the current service provider from NPAC; for
    other accounts it is derived from LERG data.
    """

    spid_carrier_type: Optional[str] = None
    """Service provider type.

    Empty string unless the account is a Permitted NPAC User.
    """

    state: Optional[str] = None


class Data(BaseModel):
    caller_identity: Optional[DataCallerIdentity] = None
    """
    Identity information for the phone number's owner — name and postal address plus
    additional identity, line, and demographic detail. Populated when
    `type=caller-identity` is requested. Person-only fields (name parts,
    demographics) are null for a business.
    """

    caller_name: Optional[DataCallerName] = None

    carrier: Optional[DataCarrier] = None

    country_code: Optional[str] = None
    """Region code that matches the specific country calling code"""

    enhanced_caller_name: Optional[DataEnhancedCallerName] = None
    """Enhanced caller name for the phone number's owner.

    Populated when `type=enhanced-caller-name` is requested.
    """

    fraud: Optional[str] = None
    """Unused"""

    national_format: Optional[str] = None
    """
    Hyphen-separated national number, preceded by the national destination code
    (NDC), with a 0 prefix, if an NDC is found
    """

    nnid_override: Optional[DataNnidOverride] = None
    """
    Network number ID (NNID) override for the phone number, when one applies
    (available only to accounts enabled for NNID); otherwise null.
    """

    phone_number: Optional[str] = None
    """E164-formatted phone number"""

    portability: Optional[DataPortability] = None
    """Number portability data for North American (NANP) numbers.

    Full portability data (the complete LRN, ported status and date, and SPID and
    alternate SPID details) comes from NPAC and is licensed. It is returned only to
    accounts approved as Permitted NPAC Users, such as verified PTRS providers. For
    other accounts, `lrn` is masked after the first six digits (for example,
    `224570XXXX`), `ported_status`, `ported_date`, `spid`, `spid_carrier_type`, and
    the `altspid` fields are empty strings, and `line_type` and `spid_carrier_name`
    are derived from LERG data for the number block rather than from NPAC. Contact
    support to request Permitted NPAC User access.
    """

    record_type: Optional[str] = None
    """Identifies the type of record"""

    valid_number: Optional[bool] = None
    """Indicates whether the phone number is valid."""


class NumberLookupRetrieveResponse(BaseModel):
    data: Optional[Data] = None
