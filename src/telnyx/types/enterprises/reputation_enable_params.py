# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["ReputationEnableParams"]


class ReputationEnableParams(TypedDict, total=False):
    loa_document_id: Required[str]
    """
    Id of the signed Letter of Authorization document, returned by the Telnyx
    Documents API after upload (upload via `POST /v2/documents`; see
    https://developers.telnyx.com/api/documents).
    """

    check_frequency: "ReputationCheckFrequency"
    """
    How often Telnyx refreshes the stored reputation data for this enterprise's
    registered numbers.
    """

    loa_template_version: str
    """
    Name of the Telnyx LOA form the document was generated from, as returned in
    `template_version` by `GET .../reputation/loa` at the time you rendered it. Copy
    that value; do not hard-code a form name. Recorded with the document so Telnyx
    knows which form was signed. Omit when uploading a letter that was not generated
    by Telnyx. `400` (error code `10015`) when the value is not a known Telnyx
    reputation LOA template name.
    """


from .reputation_check_frequency import ReputationCheckFrequency
