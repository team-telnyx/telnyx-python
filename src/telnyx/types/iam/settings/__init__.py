# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .action_apply_template_params import ActionApplyTemplateParams as ActionApplyTemplateParams

if TYPE_CHECKING:
    from .iam_error import IamError as IamError
    from .action_apply_template_response import ActionApplyTemplateResponse as ActionApplyTemplateResponse


def __getattr__(name: str) -> Any:
    if name == "IamError":
        from .iam_error import IamError

        return IamError
    if name == "ActionApplyTemplateResponse":
        from .action_apply_template_response import ActionApplyTemplateResponse

        return ActionApplyTemplateResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
