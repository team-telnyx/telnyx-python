# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["CommunitySttEngineModelParam"]


class CommunitySttEngineModelParam(TypedDict, total=False):
    """One model an engine offers, with the languages it supports."""

    name: Required[str]
    """
    The model's name, sent by callers as `model` and to your engine as the `model`
    connect parameter. 1-32 characters: lowercase letters, digits, hyphens,
    underscores and dots, starting with a letter or digit.
    """

    supported_languages: SequenceNotStr[str]
    """The languages this model supports.

    Omit or leave empty for no restriction. A model's languages are its own.
    """
