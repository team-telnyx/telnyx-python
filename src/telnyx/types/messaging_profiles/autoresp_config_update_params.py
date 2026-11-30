# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["AutorespConfigUpdateParams"]


class AutorespConfigUpdateParams(TypedDict, total=False):
    profile_id: Required[str]

    country_code: Required[str]
    """
    ISO 3166-1 alpha-2 code of the sender's country the rule applies to, or `*` for
    every country. A rule for the sender's country takes precedence over a `*` rule,
    keyword by keyword. A `*` rule must include its `op`'s default keyword, exactly
    as written: `STOP` for `stop`, `START` for `start`, `HELP` for `info`.
    """

    keywords: Required[SequenceNotStr[str]]
    """Keywords that trigger this rule, 1 to 20 characters each.

    Matching ignores case and surrounding spaces, and a keyword can appear in only
    one rule per messaging profile and `country_code`. Reserved keywords can only be
    used with one `op`: `STOP`, `STOPALL`, `STOP ALL`, `END`, `CANCEL`,
    `UNSUBSCRIBE`, `QUIT`, `REVOKE`, `OPT OUT`, `OPTOUT` and `OPT-OUT` with `stop`;
    `START` and `UNSTOP` with `start`; `HELP` with `info`. A rule created before
    these limits may keep an existing keyword that breaks them when updated with the
    same `op`.
    """

    op: Required[Literal["start", "stop", "info"]]
    """
    What a matching inbound message does: `stop` opts the sender out (creates a
    block rule), `start` opts them back in (removes it), and `info` only sends
    `resp_text`.
    """

    resp_text: str
    """Reply sent to the sender when the rule matches."""
