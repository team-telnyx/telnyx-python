# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ...._models import BaseModel
from .iam_service_account_federated_credential import IamServiceAccountFederatedCredential

__all__ = ["IamServiceAccountFederatedCredentialResponse"]


class IamServiceAccountFederatedCredentialResponse(BaseModel):
    data: IamServiceAccountFederatedCredential
