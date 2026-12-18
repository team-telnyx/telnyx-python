# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ...._models import BaseModel

__all__ = ["LoaListResponse", "Data"]


class Data(BaseModel):
    rnd_caller_agent_appointment: bool
    """
    `true` when the form appoints Telnyx as the enterprise's Caller Agent for the
    FCC Reassigned Numbers Database (`reputation_loa_v2` and later). A signed LOA
    with this appointment is required before numbers hosted with another provider
    can be verified.
    """

    template_version: str
    """
    Name of the LOA form that `POST .../reputation/loa` renders today; the rendered
    PDF is named `<template_version>.pdf`. Send it as `loa_template_version` with a
    document generated from this form.
    """


class LoaListResponse(BaseModel):
    data: Data
