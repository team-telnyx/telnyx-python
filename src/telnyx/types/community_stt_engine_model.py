# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from .._models import BaseModel

__all__ = ["CommunitySttEngineModel"]


class CommunitySttEngineModel(BaseModel):
    """One model an engine offers, with the languages it supports."""

    name: str
    """
    The model's name, sent by callers as `model` and to your engine as the `model`
    connect parameter. 1-32 characters: lowercase letters, digits, hyphens,
    underscores and dots, starting with a letter or digit.
    """

    supported_languages: Optional[List[str]] = None
    """The languages this model supports.

    Omit or leave empty for no restriction. A model's languages are its own.
    """
