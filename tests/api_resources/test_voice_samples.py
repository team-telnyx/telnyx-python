# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import httpx
import pytest
from respx import MockRouter

from telnyx import Telnyx, AsyncTelnyx
from tests.utils import assert_matches_type
from telnyx.types import (
    VoiceSampleData,
    VoiceSampleResponse,
    VoiceSampleRetrieveReferenceResponse,
)
from telnyx._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
)
from telnyx.pagination import SyncDefaultFlatPagination, AsyncDefaultFlatPagination

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestVoiceSamples:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.create(
            audio_file=b"Example data",
            language="en",
            name="Narrator sample",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.create(
            audio_file=b"Example data",
            language="en",
            name="Narrator sample",
            ref_text="ref_text",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Telnyx) -> None:
        response = client.voice_samples.with_raw_response.create(
            audio_file=b"Example data",
            language="en",
            name="Narrator sample",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = response.parse()
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Telnyx) -> None:
        with client.voice_samples.with_streaming_response.create(
            audio_file=b"Example data",
            language="en",
            name="Narrator sample",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = response.parse()
            assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Telnyx) -> None:
        response = client.voice_samples.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = response.parse()
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Telnyx) -> None:
        with client.voice_samples.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = response.parse()
            assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.voice_samples.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.list()
        assert_matches_type(SyncDefaultFlatPagination[VoiceSampleData], voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.list(
            filter_name="filter[name]",
            page_number=1,
            page_size=1,
            sort="name",
        )
        assert_matches_type(SyncDefaultFlatPagination[VoiceSampleData], voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Telnyx) -> None:
        response = client.voice_samples.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = response.parse()
        assert_matches_type(SyncDefaultFlatPagination[VoiceSampleData], voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Telnyx) -> None:
        with client.voice_samples.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = response.parse()
            assert_matches_type(SyncDefaultFlatPagination[VoiceSampleData], voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert voice_sample is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Telnyx) -> None:
        response = client.voice_samples.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = response.parse()
        assert voice_sample is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Telnyx) -> None:
        with client.voice_samples.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = response.parse()
            assert voice_sample is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.voice_samples.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_from_clone(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.from_clone(
            voice_clone_id="660f9511-f3ac-52e5-b827-557766551111",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_from_clone_with_all_params(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.from_clone(
            voice_clone_id="660f9511-f3ac-52e5-b827-557766551111",
            language="en",
            name="Support agent sample",
            ref_text="ref_text",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_from_clone(self, client: Telnyx) -> None:
        response = client.voice_samples.with_raw_response.from_clone(
            voice_clone_id="660f9511-f3ac-52e5-b827-557766551111",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = response.parse()
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_from_clone(self, client: Telnyx) -> None:
        with client.voice_samples.with_streaming_response.from_clone(
            voice_clone_id="660f9511-f3ac-52e5-b827-557766551111",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = response.parse()
            assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_retrieve_audio(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/voice_samples/182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e/audio").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        voice_sample = client.voice_samples.retrieve_audio(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert voice_sample.is_closed
        assert voice_sample.json() == {"foo": "bar"}
        assert cast(Any, voice_sample.is_closed) is True
        assert isinstance(voice_sample, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_retrieve_audio_with_all_params(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/voice_samples/182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e/audio").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        voice_sample = client.voice_samples.retrieve_audio(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            language="language",
            model_id="Qwen3TTS",
            provider="telnyx",
        )
        assert voice_sample.is_closed
        assert voice_sample.json() == {"foo": "bar"}
        assert cast(Any, voice_sample.is_closed) is True
        assert isinstance(voice_sample, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_retrieve_audio(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/voice_samples/182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e/audio").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        voice_sample = client.voice_samples.with_raw_response.retrieve_audio(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert voice_sample.is_closed is True
        assert voice_sample.http_request.headers.get("X-Stainless-Lang") == "python"
        assert voice_sample.json() == {"foo": "bar"}
        assert isinstance(voice_sample, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_retrieve_audio(self, client: Telnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/voice_samples/182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e/audio").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        with client.voice_samples.with_streaming_response.retrieve_audio(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as voice_sample:
            assert not voice_sample.is_closed
            assert voice_sample.http_request.headers.get("X-Stainless-Lang") == "python"

            assert voice_sample.json() == {"foo": "bar"}
            assert cast(Any, voice_sample.is_closed) is True
            assert isinstance(voice_sample, StreamedBinaryAPIResponse)

        assert cast(Any, voice_sample.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_retrieve_audio(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.voice_samples.with_raw_response.retrieve_audio(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_reference(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.retrieve_reference(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(VoiceSampleRetrieveReferenceResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_reference_with_all_params(self, client: Telnyx) -> None:
        voice_sample = client.voice_samples.retrieve_reference(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            language="language",
            model_id="Qwen3TTS",
            provider="telnyx",
        )
        assert_matches_type(VoiceSampleRetrieveReferenceResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_reference(self, client: Telnyx) -> None:
        response = client.voice_samples.with_raw_response.retrieve_reference(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = response.parse()
        assert_matches_type(VoiceSampleRetrieveReferenceResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_reference(self, client: Telnyx) -> None:
        with client.voice_samples.with_streaming_response.retrieve_reference(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = response.parse()
            assert_matches_type(VoiceSampleRetrieveReferenceResponse, voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve_reference(self, client: Telnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.voice_samples.with_raw_response.retrieve_reference(
                id="",
            )


class TestAsyncVoiceSamples:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.create(
            audio_file=b"Example data",
            language="en",
            name="Narrator sample",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.create(
            audio_file=b"Example data",
            language="en",
            name="Narrator sample",
            ref_text="ref_text",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.voice_samples.with_raw_response.create(
            audio_file=b"Example data",
            language="en",
            name="Narrator sample",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = await response.parse()
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncTelnyx) -> None:
        async with async_client.voice_samples.with_streaming_response.create(
            audio_file=b"Example data",
            language="en",
            name="Narrator sample",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = await response.parse()
            assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.voice_samples.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = await response.parse()
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncTelnyx) -> None:
        async with async_client.voice_samples.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = await response.parse()
            assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.voice_samples.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.list()
        assert_matches_type(AsyncDefaultFlatPagination[VoiceSampleData], voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.list(
            filter_name="filter[name]",
            page_number=1,
            page_size=1,
            sort="name",
        )
        assert_matches_type(AsyncDefaultFlatPagination[VoiceSampleData], voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.voice_samples.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = await response.parse()
        assert_matches_type(AsyncDefaultFlatPagination[VoiceSampleData], voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncTelnyx) -> None:
        async with async_client.voice_samples.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = await response.parse()
            assert_matches_type(AsyncDefaultFlatPagination[VoiceSampleData], voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert voice_sample is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.voice_samples.with_raw_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = await response.parse()
        assert voice_sample is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncTelnyx) -> None:
        async with async_client.voice_samples.with_streaming_response.delete(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = await response.parse()
            assert voice_sample is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.voice_samples.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_from_clone(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.from_clone(
            voice_clone_id="660f9511-f3ac-52e5-b827-557766551111",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_from_clone_with_all_params(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.from_clone(
            voice_clone_id="660f9511-f3ac-52e5-b827-557766551111",
            language="en",
            name="Support agent sample",
            ref_text="ref_text",
        )
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_from_clone(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.voice_samples.with_raw_response.from_clone(
            voice_clone_id="660f9511-f3ac-52e5-b827-557766551111",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = await response.parse()
        assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_from_clone(self, async_client: AsyncTelnyx) -> None:
        async with async_client.voice_samples.with_streaming_response.from_clone(
            voice_clone_id="660f9511-f3ac-52e5-b827-557766551111",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = await response.parse()
            assert_matches_type(VoiceSampleResponse, voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_retrieve_audio(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/voice_samples/182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e/audio").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        voice_sample = await async_client.voice_samples.retrieve_audio(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert voice_sample.is_closed
        assert await voice_sample.json() == {"foo": "bar"}
        assert cast(Any, voice_sample.is_closed) is True
        assert isinstance(voice_sample, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_retrieve_audio_with_all_params(
        self, async_client: AsyncTelnyx, respx_mock: MockRouter
    ) -> None:
        respx_mock.get("/voice_samples/182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e/audio").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        voice_sample = await async_client.voice_samples.retrieve_audio(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            language="language",
            model_id="Qwen3TTS",
            provider="telnyx",
        )
        assert voice_sample.is_closed
        assert await voice_sample.json() == {"foo": "bar"}
        assert cast(Any, voice_sample.is_closed) is True
        assert isinstance(voice_sample, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_retrieve_audio(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/voice_samples/182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e/audio").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        voice_sample = await async_client.voice_samples.with_raw_response.retrieve_audio(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert voice_sample.is_closed is True
        assert voice_sample.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await voice_sample.json() == {"foo": "bar"}
        assert isinstance(voice_sample, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_retrieve_audio(self, async_client: AsyncTelnyx, respx_mock: MockRouter) -> None:
        respx_mock.get("/voice_samples/182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e/audio").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        async with async_client.voice_samples.with_streaming_response.retrieve_audio(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as voice_sample:
            assert not voice_sample.is_closed
            assert voice_sample.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await voice_sample.json() == {"foo": "bar"}
            assert cast(Any, voice_sample.is_closed) is True
            assert isinstance(voice_sample, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, voice_sample.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_retrieve_audio(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.voice_samples.with_raw_response.retrieve_audio(
                id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_reference(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.retrieve_reference(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(VoiceSampleRetrieveReferenceResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_reference_with_all_params(self, async_client: AsyncTelnyx) -> None:
        voice_sample = await async_client.voice_samples.retrieve_reference(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            language="language",
            model_id="Qwen3TTS",
            provider="telnyx",
        )
        assert_matches_type(VoiceSampleRetrieveReferenceResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_reference(self, async_client: AsyncTelnyx) -> None:
        response = await async_client.voice_samples.with_raw_response.retrieve_reference(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        voice_sample = await response.parse()
        assert_matches_type(VoiceSampleRetrieveReferenceResponse, voice_sample, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_reference(self, async_client: AsyncTelnyx) -> None:
        async with async_client.voice_samples.with_streaming_response.retrieve_reference(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            voice_sample = await response.parse()
            assert_matches_type(VoiceSampleRetrieveReferenceResponse, voice_sample, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve_reference(self, async_client: AsyncTelnyx) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.voice_samples.with_raw_response.retrieve_reference(
                id="",
            )
