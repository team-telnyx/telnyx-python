# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List

from ......_models import BaseModel
from ..test_run_response import TestRunResponse
from ...inference_embedding_meta import InferenceEmbeddingMeta

__all__ = ["PaginatedTestRunList"]


class PaginatedTestRunList(BaseModel):
    """Paginated list of test runs with metadata.

    Returns test run execution results with pagination support for
    handling large numbers of test executions.
    """

    data: List[TestRunResponse]
    """Array of test run objects for the current page."""

    meta: InferenceEmbeddingMeta
    """Pagination metadata including total counts and current page info."""
