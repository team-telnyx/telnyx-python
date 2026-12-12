# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["SettingPatchAllParams"]


class SettingPatchAllParams(TypedDict, total=False):
    enabled: bool
    """`true` enables IAM for the organization, and `false` disables it."""

    service_account_token_rules: "IamServiceAccountTokenRulesParam"

    v2_api_key_rules: "IamV2APIKeyRulesParam"


from .iam_v2_api_key_rules_param import IamV2APIKeyRulesParam
from .iam_service_account_token_rules_param import IamServiceAccountTokenRulesParam
