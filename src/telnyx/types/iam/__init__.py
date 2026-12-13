# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .role_list_params import RoleListParams as RoleListParams
from .grant_list_params import GrantListParams as GrantListParams
from .action_list_params import ActionListParams as ActionListParams
from .role_create_params import RoleCreateParams as RoleCreateParams
from .role_update_params import RoleUpdateParams as RoleUpdateParams
from .api_key_list_params import APIKeyListParams as APIKeyListParams
from .grant_create_params import GrantCreateParams as GrantCreateParams
from .setting_patch_all_params import SettingPatchAllParams as SettingPatchAllParams
from .iam_v2_api_key_rules_param import IamV2APIKeyRulesParam as IamV2APIKeyRulesParam
from .service_account_list_params import ServiceAccountListParams as ServiceAccountListParams
from .service_account_create_params import ServiceAccountCreateParams as ServiceAccountCreateParams
from .service_account_update_params import ServiceAccountUpdateParams as ServiceAccountUpdateParams
from .iam_service_account_token_rules_param import IamServiceAccountTokenRulesParam as IamServiceAccountTokenRulesParam

if TYPE_CHECKING:
    from .iam_role import IamRole as IamRole
    from .iam_grant import IamGrant as IamGrant
    from .iam_action import IamAction as IamAction
    from .iam_api_key import IamAPIKey as IamAPIKey
    from .iam_settings import IamSettings as IamSettings
    from .iam_role_response import IamRoleResponse as IamRoleResponse
    from .iam_grant_response import IamGrantResponse as IamGrantResponse
    from .iam_pagination_meta import IamPaginationMeta as IamPaginationMeta
    from .iam_service_account import IamServiceAccount as IamServiceAccount
    from .iam_api_key_response import IamAPIKeyResponse as IamAPIKeyResponse
    from .iam_v2_api_key_rules import IamV2APIKeyRules as IamV2APIKeyRules
    from .iam_settings_response import IamSettingsResponse as IamSettingsResponse
    from .action_retrieve_response import ActionRetrieveResponse as ActionRetrieveResponse
    from .iam_service_account_response import IamServiceAccountResponse as IamServiceAccountResponse
    from .iam_service_account_token_rules import IamServiceAccountTokenRules as IamServiceAccountTokenRules


def __getattr__(name: str) -> Any:
    if name == "IamAction":
        from .iam_action import IamAction

        return IamAction
    if name == "IamPaginationMeta":
        from .iam_pagination_meta import IamPaginationMeta

        return IamPaginationMeta
    if name == "ActionRetrieveResponse":
        from .action_retrieve_response import ActionRetrieveResponse

        return ActionRetrieveResponse
    if name == "IamAPIKey":
        from .iam_api_key import IamAPIKey

        return IamAPIKey
    if name == "IamAPIKeyResponse":
        from .iam_api_key_response import IamAPIKeyResponse

        return IamAPIKeyResponse
    if name == "IamGrant":
        from .iam_grant import IamGrant

        return IamGrant
    if name == "IamGrantResponse":
        from .iam_grant_response import IamGrantResponse

        return IamGrantResponse
    if name == "IamRole":
        from .iam_role import IamRole

        return IamRole
    if name == "IamRoleResponse":
        from .iam_role_response import IamRoleResponse

        return IamRoleResponse
    if name == "IamServiceAccount":
        from .iam_service_account import IamServiceAccount

        return IamServiceAccount
    if name == "IamServiceAccountResponse":
        from .iam_service_account_response import IamServiceAccountResponse

        return IamServiceAccountResponse
    if name == "IamServiceAccountTokenRules":
        from .iam_service_account_token_rules import IamServiceAccountTokenRules

        return IamServiceAccountTokenRules
    if name == "IamSettings":
        from .iam_settings import IamSettings

        return IamSettings
    if name == "IamSettingsResponse":
        from .iam_settings_response import IamSettingsResponse

        return IamSettingsResponse
    if name == "IamV2APIKeyRules":
        from .iam_v2_api_key_rules import IamV2APIKeyRules

        return IamV2APIKeyRules
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
