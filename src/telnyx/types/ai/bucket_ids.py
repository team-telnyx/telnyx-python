# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["BucketIDs"]


class BucketIDs(BaseModel):
    bucket_ids: List[str]
    """
    List of
    [embedded storage buckets](https://developers.telnyx.com/api-reference/embeddings/embed-documents)
    to use for retrieval-augmented generation. Multiple buckets can be searched
    through a single retrieval tool: list them all here. An assistant allows only
    one tool of type `retrieval` (HTTP 400 with error code 10015 otherwise), so a
    per-language or per-topic knowledge base is added by appending its bucket id to
    this array, not by attaching a second retrieval tool.
    """

    max_num_results: Optional[int] = None
    """The maximum number of results to retrieve as context for the language model."""
