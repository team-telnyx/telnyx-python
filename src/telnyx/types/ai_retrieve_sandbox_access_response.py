# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .._models import BaseModel

__all__ = ["AIRetrieveSandboxAccessResponse", "Data"]


class Data(BaseModel):
    """Whether Sandboxes is enabled for your organization."""

    whitelisted: bool
    """`true` when Sandboxes is enabled for your organization.

    Account verification, quotas and disabling (`sandboxes_disabled`,
    `sandbox_creation_paused`) still apply.
    """


class AIRetrieveSandboxAccessResponse(BaseModel):
    data: Data
    """Whether Sandboxes is enabled for your organization."""
