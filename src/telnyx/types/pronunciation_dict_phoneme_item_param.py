# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["PronunciationDictPhonemeItemParam"]


class PronunciationDictPhonemeItemParam(TypedDict, total=False):
    """A phoneme pronunciation item.

    When the `text` value is found in input, it is pronounced using the specified IPA phoneme notation.
    """

    alphabet: Required[Literal["ipa"]]
    """The phonetic alphabet used for the phoneme notation."""

    phoneme: Required[str]
    """
    The phoneme notation representing the desired pronunciation: 1-500 characters
    and at most 4,000 bytes (UTF-8).
    """

    text: Required[str]
    """The text to match in the input: 1-200 characters and at most 1,600 bytes
    (UTF-8).

    Matching is case-insensitive. Text that starts and ends with a letter, digit or
    underscore matches whole words only; other text matches anywhere, including
    inside a word, and only its ASCII letters match case-insensitively. When items
    overlap, the leftmost match wins, and the longest match wins at the same
    position.
    """

    type: Required[Literal["phoneme"]]
    """The item type."""
