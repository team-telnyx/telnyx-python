# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from .rcs import (
    RcsResource,
    AsyncRcsResource,
    RcsResourceWithRawResponse,
    AsyncRcsResourceWithRawResponse,
    RcsResourceWithStreamingResponse,
    AsyncRcsResourceWithStreamingResponse,
)
from ...types import (
    message_send_params,
    message_schedule_params,
    message_whatsapp_params,
    message_send_group_mms_params,
    message_send_long_code_params,
    message_send_short_code_params,
    message_send_number_pool_params,
    message_send_with_alphanumeric_sender_params,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.message_send_response import MessageSendResponse
from ...types.message_retrieve_response import MessageRetrieveResponse
from ...types.message_schedule_response import MessageScheduleResponse
from ...types.message_whatsapp_response import MessageWhatsappResponse
from ...types.message_send_group_mms_response import MessageSendGroupMmsResponse
from ...types.message_send_long_code_response import MessageSendLongCodeResponse
from ...types.message_send_short_code_response import MessageSendShortCodeResponse
from ...types.message_cancel_scheduled_response import MessageCancelScheduledResponse
from ...types.message_send_number_pool_response import MessageSendNumberPoolResponse
from ...types.message_retrieve_group_messages_response import MessageRetrieveGroupMessagesResponse
from ...types.message_send_with_alphanumeric_sender_response import MessageSendWithAlphanumericSenderResponse

__all__ = ["MessagesResource", "AsyncMessagesResource"]


class MessagesResource(SyncAPIResource):
    @cached_property
    def rcs(self) -> RcsResource:
        """Send RCS messages"""
        return RcsResource(self._client)

    @cached_property
    def with_raw_response(self) -> MessagesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return MessagesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MessagesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return MessagesResourceWithStreamingResponse(self)

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageRetrieveResponse:
        """
        Note: This API endpoint can only retrieve messages that are no older than 10
        days since their creation. If you require messages older than this, please
        generate an
        [MDR report.](https://developers.telnyx.com/api-reference/mdr-usage-reports/create-mdr-usage-report)

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/messages/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageRetrieveResponse,
        )

    def cancel_scheduled(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageCancelScheduledResponse:
        """Cancel a scheduled message that has not yet been sent.

        Only messages with
        `status=scheduled` and `send_at` more than a minute from now can be cancelled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._delete(
            path_template("/messages/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageCancelScheduledResponse,
        )

    def retrieve_group_messages(
        self,
        message_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageRetrieveGroupMessagesResponse:
        """
        Retrieve all messages in a group MMS conversation by the group message ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        return self._get(
            path_template("/messages/group/{message_id}", message_id=message_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageRetrieveGroupMessagesResponse,
        )

    def schedule(
        self,
        *,
        to: str,
        auto_detect: bool | Omit = omit,
        from_: str | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        messaging_profile_id: str | Omit = omit,
        send_at: Union[str, datetime] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageScheduleResponse:
        """
        Schedule a message with a Phone Number, Alphanumeric Sender ID, Short Code or
        Number Pool.

        This endpoint allows you to schedule a message with any messaging resource.
        Current messaging resources include: long-code, short-code, number-pool, and
        alphanumeric-sender-id.

        Args:
          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before smart encoding is
              applied, not a count of the parts the message is sent in. Not applied to MMS or
              to messages sent from an alphanumeric sender ID.

          from_: Sending address (+E.164 formatted phone number, alphanumeric sender ID, or short
              code).

              **Required if sending with a phone number, short code, or alphanumeric sender
              ID.**

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          messaging_profile_id: Unique identifier for a messaging profile.

              **Required if sending via number pool or with an alphanumeric sender ID.**

          send_at: ISO 8601 formatted date indicating when to send the message - accurate up till a
              minute.

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/messages/schedule",
            body=maybe_transform(
                {
                    "to": to,
                    "auto_detect": auto_detect,
                    "from_": from_,
                    "media_urls": media_urls,
                    "messaging_profile_id": messaging_profile_id,
                    "send_at": send_at,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_schedule_params.MessageScheduleParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageScheduleResponse,
        )

    def send(
        self,
        *,
        to: str,
        auto_detect: bool | Omit = omit,
        encoding: Literal["auto", "gsm7", "ucs2"] | Omit = omit,
        from_: str | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        messaging_profile_id: str | Omit = omit,
        send_at: Union[str, datetime, None] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendResponse:
        """
        Send a message with a Phone Number, Alphanumeric Sender ID, Short Code or Number
        Pool.

        This endpoint allows you to send a message with any messaging resource. Current
        messaging resources include: long-code, short-code, number-pool, and
        alphanumeric-sender-id.

        Args:
          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before `encoding` or smart
              encoding is applied, not a count of the parts the message is sent in. Not
              applied to MMS or to messages sent from an alphanumeric sender ID.

          encoding: Encoding to use for the message. `auto` (default) uses smart encoding to
              automatically select the most efficient encoding. `gsm7` forces GSM-7 encoding
              (returns 400 if message contains characters that cannot be encoded). `ucs2`
              forces UCS-2 encoding and disables smart encoding. When set, this overrides the
              messaging profile's `smart_encoding` setting.

          from_: Sending address (+E.164 formatted phone number, alphanumeric sender ID, or short
              code).

              **Required if sending with a phone number, short code, or alphanumeric sender
              ID.**

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          messaging_profile_id: Unique identifier for a messaging profile.

              **Required if sending via number pool or with an alphanumeric sender ID.**

          send_at: ISO 8601 formatted date indicating when to send the message - accurate up till a
              minute.

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/messages",
            body=maybe_transform(
                {
                    "to": to,
                    "auto_detect": auto_detect,
                    "encoding": encoding,
                    "from_": from_,
                    "media_urls": media_urls,
                    "messaging_profile_id": messaging_profile_id,
                    "send_at": send_at,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_params.MessageSendParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendResponse,
        )

    def send_group_mms(
        self,
        *,
        from_: str,
        to: SequenceNotStr[str],
        media_urls: SequenceNotStr[str] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendGroupMmsResponse:
        """Queues an MMS addressed to multiple recipients as a group conversation.

        Delivery
        events are reported asynchronously through messaging webhooks.

        Args:
          from_: Phone number, in +E.164 format, used to send the message.

          to: A list of destinations. No more than 8 destinations are allowed.

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/messages/group_mms",
            body=maybe_transform(
                {
                    "from_": from_,
                    "to": to,
                    "media_urls": media_urls,
                    "subject": subject,
                    "text": text,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_group_mms_params.MessageSendGroupMmsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendGroupMmsResponse,
        )

    def send_long_code(
        self,
        *,
        from_: str,
        to: str,
        auto_detect: bool | Omit = omit,
        encoding: Literal["auto", "gsm7", "ucs2"] | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendLongCodeResponse:
        """Queues an outbound SMS or MMS using a long-code sender.

        Delivery progress and
        final disposition are reported asynchronously through messaging webhooks.

        Args:
          from_: Phone number, in +E.164 format, used to send the message.

          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before `encoding` or smart
              encoding is applied, not a count of the parts the message is sent in. Not
              applied to MMS.

          encoding: Encoding to use for the message. `auto` (default) uses smart encoding to
              automatically select the most efficient encoding. `gsm7` forces GSM-7 encoding
              (returns 400 if message contains characters that cannot be encoded). `ucs2`
              forces UCS-2 encoding and disables smart encoding. When set, this overrides the
              messaging profile's `smart_encoding` setting.

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/messages/long_code",
            body=maybe_transform(
                {
                    "from_": from_,
                    "to": to,
                    "auto_detect": auto_detect,
                    "encoding": encoding,
                    "media_urls": media_urls,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_long_code_params.MessageSendLongCodeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendLongCodeResponse,
        )

    def send_number_pool(
        self,
        *,
        messaging_profile_id: str,
        to: str,
        auto_detect: bool | Omit = omit,
        encoding: Literal["auto", "gsm7", "ucs2"] | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendNumberPoolResponse:
        """Queues an outbound message using a number pool.

        Telnyx selects an eligible
        sender from the pool according to its messaging profile configuration.

        Args:
          messaging_profile_id: Unique identifier for a messaging profile.

          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before `encoding` or smart
              encoding is applied, not a count of the parts the message is sent in. Not
              applied to MMS.

          encoding: Encoding to use for the message. `auto` (default) uses smart encoding to
              automatically select the most efficient encoding. `gsm7` forces GSM-7 encoding
              (returns 400 if message contains characters that cannot be encoded). `ucs2`
              forces UCS-2 encoding and disables smart encoding. When set, this overrides the
              messaging profile's `smart_encoding` setting.

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/messages/number_pool",
            body=maybe_transform(
                {
                    "messaging_profile_id": messaging_profile_id,
                    "to": to,
                    "auto_detect": auto_detect,
                    "encoding": encoding,
                    "media_urls": media_urls,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_number_pool_params.MessageSendNumberPoolParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendNumberPoolResponse,
        )

    def send_short_code(
        self,
        *,
        from_: str,
        to: str,
        auto_detect: bool | Omit = omit,
        encoding: Literal["auto", "gsm7", "ucs2"] | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendShortCodeResponse:
        """Queues an outbound SMS or MMS using a short-code sender.

        Delivery progress and
        final disposition are reported asynchronously through messaging webhooks.

        Args:
          from_: Phone number, in +E.164 format, used to send the message.

          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before `encoding` or smart
              encoding is applied, not a count of the parts the message is sent in. Not
              applied to MMS.

          encoding: Encoding to use for the message. `auto` (default) uses smart encoding to
              automatically select the most efficient encoding. `gsm7` forces GSM-7 encoding
              (returns 400 if message contains characters that cannot be encoded). `ucs2`
              forces UCS-2 encoding and disables smart encoding. When set, this overrides the
              messaging profile's `smart_encoding` setting.

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/messages/short_code",
            body=maybe_transform(
                {
                    "from_": from_,
                    "to": to,
                    "auto_detect": auto_detect,
                    "encoding": encoding,
                    "media_urls": media_urls,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_short_code_params.MessageSendShortCodeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendShortCodeResponse,
        )

    def send_with_alphanumeric_sender(
        self,
        *,
        from_: str,
        messaging_profile_id: str,
        text: str,
        to: str,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: Optional[str] | Omit = omit,
        webhook_url: Optional[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendWithAlphanumericSenderResponse:
        """Send an SMS message using an alphanumeric sender ID.

        This is SMS only.

        Args:
          from_: A valid alphanumeric sender ID on the user's account.

          messaging_profile_id: The messaging profile ID to use.

          text: The message body.

          to: Receiving address (+E.164 formatted phone number).

          use_profile_webhooks: If true, use the messaging profile's webhook settings.

          webhook_failover_url: Failover callback URL for delivery status updates.

          webhook_url: Callback URL for delivery status updates.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/messages/alphanumeric_sender_id",
            body=maybe_transform(
                {
                    "from_": from_,
                    "messaging_profile_id": messaging_profile_id,
                    "text": text,
                    "to": to,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_with_alphanumeric_sender_params.MessageSendWithAlphanumericSenderParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendWithAlphanumericSenderResponse,
        )

    def whatsapp(
        self,
        *,
        from_: str,
        to: str,
        whatsapp_message: message_whatsapp_params.WhatsappMessage,
        messaging_profile_id: str | Omit = omit,
        type: Literal["WHATSAPP"] | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageWhatsappResponse:
        """Sends a WhatsApp message using a Telnyx WhatsApp-enabled number.

        The message
        body, interactive elements, media, location, and reaction content are specified
        in the `whatsapp_message` field. Delivery progress and final disposition are
        reported asynchronously through messaging webhooks.

        Args:
          from_: Phone number in +E.164 format associated with Whatsapp account

          to: Recipient phone number in +E.164 format, or the business-scoped user ID (BSUID)
              of a WhatsApp user who hides their phone number, for example
              `US.13491208655302741918`. Authentication templates cannot be sent to a BSUID.

          messaging_profile_id: Messaging profile ID - required if the 'from' number is not SMS-enabled

          type: Message type - must be set to "WHATSAPP"

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/messages/whatsapp",
            body=maybe_transform(
                {
                    "from_": from_,
                    "to": to,
                    "whatsapp_message": whatsapp_message,
                    "messaging_profile_id": messaging_profile_id,
                    "type": type,
                    "webhook_url": webhook_url,
                },
                message_whatsapp_params.MessageWhatsappParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageWhatsappResponse,
        )


class AsyncMessagesResource(AsyncAPIResource):
    @cached_property
    def rcs(self) -> AsyncRcsResource:
        """Send RCS messages"""
        return AsyncRcsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncMessagesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMessagesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMessagesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/team-telnyx/telnyx-python#with_streaming_response
        """
        return AsyncMessagesResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageRetrieveResponse:
        """
        Note: This API endpoint can only retrieve messages that are no older than 10
        days since their creation. If you require messages older than this, please
        generate an
        [MDR report.](https://developers.telnyx.com/api-reference/mdr-usage-reports/create-mdr-usage-report)

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/messages/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageRetrieveResponse,
        )

    async def cancel_scheduled(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageCancelScheduledResponse:
        """Cancel a scheduled message that has not yet been sent.

        Only messages with
        `status=scheduled` and `send_at` more than a minute from now can be cancelled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._delete(
            path_template("/messages/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageCancelScheduledResponse,
        )

    async def retrieve_group_messages(
        self,
        message_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageRetrieveGroupMessagesResponse:
        """
        Retrieve all messages in a group MMS conversation by the group message ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_id:
            raise ValueError(f"Expected a non-empty value for `message_id` but received {message_id!r}")
        return await self._get(
            path_template("/messages/group/{message_id}", message_id=message_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageRetrieveGroupMessagesResponse,
        )

    async def schedule(
        self,
        *,
        to: str,
        auto_detect: bool | Omit = omit,
        from_: str | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        messaging_profile_id: str | Omit = omit,
        send_at: Union[str, datetime] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageScheduleResponse:
        """
        Schedule a message with a Phone Number, Alphanumeric Sender ID, Short Code or
        Number Pool.

        This endpoint allows you to schedule a message with any messaging resource.
        Current messaging resources include: long-code, short-code, number-pool, and
        alphanumeric-sender-id.

        Args:
          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before smart encoding is
              applied, not a count of the parts the message is sent in. Not applied to MMS or
              to messages sent from an alphanumeric sender ID.

          from_: Sending address (+E.164 formatted phone number, alphanumeric sender ID, or short
              code).

              **Required if sending with a phone number, short code, or alphanumeric sender
              ID.**

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          messaging_profile_id: Unique identifier for a messaging profile.

              **Required if sending via number pool or with an alphanumeric sender ID.**

          send_at: ISO 8601 formatted date indicating when to send the message - accurate up till a
              minute.

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/messages/schedule",
            body=await async_maybe_transform(
                {
                    "to": to,
                    "auto_detect": auto_detect,
                    "from_": from_,
                    "media_urls": media_urls,
                    "messaging_profile_id": messaging_profile_id,
                    "send_at": send_at,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_schedule_params.MessageScheduleParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageScheduleResponse,
        )

    async def send(
        self,
        *,
        to: str,
        auto_detect: bool | Omit = omit,
        encoding: Literal["auto", "gsm7", "ucs2"] | Omit = omit,
        from_: str | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        messaging_profile_id: str | Omit = omit,
        send_at: Union[str, datetime, None] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendResponse:
        """
        Send a message with a Phone Number, Alphanumeric Sender ID, Short Code or Number
        Pool.

        This endpoint allows you to send a message with any messaging resource. Current
        messaging resources include: long-code, short-code, number-pool, and
        alphanumeric-sender-id.

        Args:
          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before `encoding` or smart
              encoding is applied, not a count of the parts the message is sent in. Not
              applied to MMS or to messages sent from an alphanumeric sender ID.

          encoding: Encoding to use for the message. `auto` (default) uses smart encoding to
              automatically select the most efficient encoding. `gsm7` forces GSM-7 encoding
              (returns 400 if message contains characters that cannot be encoded). `ucs2`
              forces UCS-2 encoding and disables smart encoding. When set, this overrides the
              messaging profile's `smart_encoding` setting.

          from_: Sending address (+E.164 formatted phone number, alphanumeric sender ID, or short
              code).

              **Required if sending with a phone number, short code, or alphanumeric sender
              ID.**

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          messaging_profile_id: Unique identifier for a messaging profile.

              **Required if sending via number pool or with an alphanumeric sender ID.**

          send_at: ISO 8601 formatted date indicating when to send the message - accurate up till a
              minute.

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/messages",
            body=await async_maybe_transform(
                {
                    "to": to,
                    "auto_detect": auto_detect,
                    "encoding": encoding,
                    "from_": from_,
                    "media_urls": media_urls,
                    "messaging_profile_id": messaging_profile_id,
                    "send_at": send_at,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_params.MessageSendParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendResponse,
        )

    async def send_group_mms(
        self,
        *,
        from_: str,
        to: SequenceNotStr[str],
        media_urls: SequenceNotStr[str] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendGroupMmsResponse:
        """Queues an MMS addressed to multiple recipients as a group conversation.

        Delivery
        events are reported asynchronously through messaging webhooks.

        Args:
          from_: Phone number, in +E.164 format, used to send the message.

          to: A list of destinations. No more than 8 destinations are allowed.

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/messages/group_mms",
            body=await async_maybe_transform(
                {
                    "from_": from_,
                    "to": to,
                    "media_urls": media_urls,
                    "subject": subject,
                    "text": text,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_group_mms_params.MessageSendGroupMmsParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendGroupMmsResponse,
        )

    async def send_long_code(
        self,
        *,
        from_: str,
        to: str,
        auto_detect: bool | Omit = omit,
        encoding: Literal["auto", "gsm7", "ucs2"] | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendLongCodeResponse:
        """Queues an outbound SMS or MMS using a long-code sender.

        Delivery progress and
        final disposition are reported asynchronously through messaging webhooks.

        Args:
          from_: Phone number, in +E.164 format, used to send the message.

          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before `encoding` or smart
              encoding is applied, not a count of the parts the message is sent in. Not
              applied to MMS.

          encoding: Encoding to use for the message. `auto` (default) uses smart encoding to
              automatically select the most efficient encoding. `gsm7` forces GSM-7 encoding
              (returns 400 if message contains characters that cannot be encoded). `ucs2`
              forces UCS-2 encoding and disables smart encoding. When set, this overrides the
              messaging profile's `smart_encoding` setting.

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/messages/long_code",
            body=await async_maybe_transform(
                {
                    "from_": from_,
                    "to": to,
                    "auto_detect": auto_detect,
                    "encoding": encoding,
                    "media_urls": media_urls,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_long_code_params.MessageSendLongCodeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendLongCodeResponse,
        )

    async def send_number_pool(
        self,
        *,
        messaging_profile_id: str,
        to: str,
        auto_detect: bool | Omit = omit,
        encoding: Literal["auto", "gsm7", "ucs2"] | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendNumberPoolResponse:
        """Queues an outbound message using a number pool.

        Telnyx selects an eligible
        sender from the pool according to its messaging profile configuration.

        Args:
          messaging_profile_id: Unique identifier for a messaging profile.

          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before `encoding` or smart
              encoding is applied, not a count of the parts the message is sent in. Not
              applied to MMS.

          encoding: Encoding to use for the message. `auto` (default) uses smart encoding to
              automatically select the most efficient encoding. `gsm7` forces GSM-7 encoding
              (returns 400 if message contains characters that cannot be encoded). `ucs2`
              forces UCS-2 encoding and disables smart encoding. When set, this overrides the
              messaging profile's `smart_encoding` setting.

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/messages/number_pool",
            body=await async_maybe_transform(
                {
                    "messaging_profile_id": messaging_profile_id,
                    "to": to,
                    "auto_detect": auto_detect,
                    "encoding": encoding,
                    "media_urls": media_urls,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_number_pool_params.MessageSendNumberPoolParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendNumberPoolResponse,
        )

    async def send_short_code(
        self,
        *,
        from_: str,
        to: str,
        auto_detect: bool | Omit = omit,
        encoding: Literal["auto", "gsm7", "ucs2"] | Omit = omit,
        media_urls: SequenceNotStr[str] | Omit = omit,
        subject: str | Omit = omit,
        text: str | Omit = omit,
        type: Literal["SMS", "MMS"] | Omit = omit,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: str | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendShortCodeResponse:
        """Queues an outbound SMS or MMS using a short-code sender.

        Delivery progress and
        final disposition are reported asynchronously through messaging webhooks.

        Args:
          from_: Phone number, in +E.164 format, used to send the message.

          to: Receiving address (+E.164 formatted phone number or short code).

          auto_detect: When `true`, rejects the request with error `40328` if `text` is longer than 765
              characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
              This is a character limit on `text` as submitted, before `encoding` or smart
              encoding is applied, not a count of the parts the message is sent in. Not
              applied to MMS.

          encoding: Encoding to use for the message. `auto` (default) uses smart encoding to
              automatically select the most efficient encoding. `gsm7` forces GSM-7 encoding
              (returns 400 if message contains characters that cannot be encoded). `ucs2`
              forces UCS-2 encoding and disables smart encoding. When set, this overrides the
              messaging profile's `smart_encoding` setting.

          media_urls: A list of media URLs. The total media size must be less than 1 MB.

              **Required for MMS**

          subject: Subject of multimedia message

          text: Message body (i.e., content) as a non-empty string.

              **Required for SMS**

          type: The protocol for sending the message, either SMS or MMS.

          use_profile_webhooks: If the profile this number is associated with has webhooks, use them for
              delivery notifications. If webhooks are also specified on the message itself,
              they will be attempted first, then those on the profile.

          webhook_failover_url: The failover URL where webhooks related to this message will be sent if sending
              to the primary URL fails.

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/messages/short_code",
            body=await async_maybe_transform(
                {
                    "from_": from_,
                    "to": to,
                    "auto_detect": auto_detect,
                    "encoding": encoding,
                    "media_urls": media_urls,
                    "subject": subject,
                    "text": text,
                    "type": type,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_short_code_params.MessageSendShortCodeParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendShortCodeResponse,
        )

    async def send_with_alphanumeric_sender(
        self,
        *,
        from_: str,
        messaging_profile_id: str,
        text: str,
        to: str,
        use_profile_webhooks: bool | Omit = omit,
        webhook_failover_url: Optional[str] | Omit = omit,
        webhook_url: Optional[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendWithAlphanumericSenderResponse:
        """Send an SMS message using an alphanumeric sender ID.

        This is SMS only.

        Args:
          from_: A valid alphanumeric sender ID on the user's account.

          messaging_profile_id: The messaging profile ID to use.

          text: The message body.

          to: Receiving address (+E.164 formatted phone number).

          use_profile_webhooks: If true, use the messaging profile's webhook settings.

          webhook_failover_url: Failover callback URL for delivery status updates.

          webhook_url: Callback URL for delivery status updates.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/messages/alphanumeric_sender_id",
            body=await async_maybe_transform(
                {
                    "from_": from_,
                    "messaging_profile_id": messaging_profile_id,
                    "text": text,
                    "to": to,
                    "use_profile_webhooks": use_profile_webhooks,
                    "webhook_failover_url": webhook_failover_url,
                    "webhook_url": webhook_url,
                },
                message_send_with_alphanumeric_sender_params.MessageSendWithAlphanumericSenderParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendWithAlphanumericSenderResponse,
        )

    async def whatsapp(
        self,
        *,
        from_: str,
        to: str,
        whatsapp_message: message_whatsapp_params.WhatsappMessage,
        messaging_profile_id: str | Omit = omit,
        type: Literal["WHATSAPP"] | Omit = omit,
        webhook_url: str | Omit = omit,
        idempotency_key: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageWhatsappResponse:
        """Sends a WhatsApp message using a Telnyx WhatsApp-enabled number.

        The message
        body, interactive elements, media, location, and reaction content are specified
        in the `whatsapp_message` field. Delivery progress and final disposition are
        reported asynchronously through messaging webhooks.

        Args:
          from_: Phone number in +E.164 format associated with Whatsapp account

          to: Recipient phone number in +E.164 format, or the business-scoped user ID (BSUID)
              of a WhatsApp user who hides their phone number, for example
              `US.13491208655302741918`. Authentication templates cannot be sent to a BSUID.

          messaging_profile_id: Messaging profile ID - required if the 'from' number is not SMS-enabled

          type: Message type - must be set to "WHATSAPP"

          webhook_url: The URL where webhooks related to this message will be sent.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/messages/whatsapp",
            body=await async_maybe_transform(
                {
                    "from_": from_,
                    "to": to,
                    "whatsapp_message": whatsapp_message,
                    "messaging_profile_id": messaging_profile_id,
                    "type": type,
                    "webhook_url": webhook_url,
                },
                message_whatsapp_params.MessageWhatsappParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageWhatsappResponse,
        )


class MessagesResourceWithRawResponse:
    def __init__(self, messages: MessagesResource) -> None:
        self._messages = messages

        self.retrieve = to_raw_response_wrapper(
            messages.retrieve,
        )
        self.cancel_scheduled = to_raw_response_wrapper(
            messages.cancel_scheduled,
        )
        self.retrieve_group_messages = to_raw_response_wrapper(
            messages.retrieve_group_messages,
        )
        self.schedule = to_raw_response_wrapper(
            messages.schedule,
        )
        self.send = to_raw_response_wrapper(
            messages.send,
        )
        self.send_group_mms = to_raw_response_wrapper(
            messages.send_group_mms,
        )
        self.send_long_code = to_raw_response_wrapper(
            messages.send_long_code,
        )
        self.send_number_pool = to_raw_response_wrapper(
            messages.send_number_pool,
        )
        self.send_short_code = to_raw_response_wrapper(
            messages.send_short_code,
        )
        self.send_with_alphanumeric_sender = to_raw_response_wrapper(
            messages.send_with_alphanumeric_sender,
        )
        self.whatsapp = to_raw_response_wrapper(
            messages.whatsapp,
        )

    @cached_property
    def rcs(self) -> RcsResourceWithRawResponse:
        """Send RCS messages"""
        return RcsResourceWithRawResponse(self._messages.rcs)


class AsyncMessagesResourceWithRawResponse:
    def __init__(self, messages: AsyncMessagesResource) -> None:
        self._messages = messages

        self.retrieve = async_to_raw_response_wrapper(
            messages.retrieve,
        )
        self.cancel_scheduled = async_to_raw_response_wrapper(
            messages.cancel_scheduled,
        )
        self.retrieve_group_messages = async_to_raw_response_wrapper(
            messages.retrieve_group_messages,
        )
        self.schedule = async_to_raw_response_wrapper(
            messages.schedule,
        )
        self.send = async_to_raw_response_wrapper(
            messages.send,
        )
        self.send_group_mms = async_to_raw_response_wrapper(
            messages.send_group_mms,
        )
        self.send_long_code = async_to_raw_response_wrapper(
            messages.send_long_code,
        )
        self.send_number_pool = async_to_raw_response_wrapper(
            messages.send_number_pool,
        )
        self.send_short_code = async_to_raw_response_wrapper(
            messages.send_short_code,
        )
        self.send_with_alphanumeric_sender = async_to_raw_response_wrapper(
            messages.send_with_alphanumeric_sender,
        )
        self.whatsapp = async_to_raw_response_wrapper(
            messages.whatsapp,
        )

    @cached_property
    def rcs(self) -> AsyncRcsResourceWithRawResponse:
        """Send RCS messages"""
        return AsyncRcsResourceWithRawResponse(self._messages.rcs)


class MessagesResourceWithStreamingResponse:
    def __init__(self, messages: MessagesResource) -> None:
        self._messages = messages

        self.retrieve = to_streamed_response_wrapper(
            messages.retrieve,
        )
        self.cancel_scheduled = to_streamed_response_wrapper(
            messages.cancel_scheduled,
        )
        self.retrieve_group_messages = to_streamed_response_wrapper(
            messages.retrieve_group_messages,
        )
        self.schedule = to_streamed_response_wrapper(
            messages.schedule,
        )
        self.send = to_streamed_response_wrapper(
            messages.send,
        )
        self.send_group_mms = to_streamed_response_wrapper(
            messages.send_group_mms,
        )
        self.send_long_code = to_streamed_response_wrapper(
            messages.send_long_code,
        )
        self.send_number_pool = to_streamed_response_wrapper(
            messages.send_number_pool,
        )
        self.send_short_code = to_streamed_response_wrapper(
            messages.send_short_code,
        )
        self.send_with_alphanumeric_sender = to_streamed_response_wrapper(
            messages.send_with_alphanumeric_sender,
        )
        self.whatsapp = to_streamed_response_wrapper(
            messages.whatsapp,
        )

    @cached_property
    def rcs(self) -> RcsResourceWithStreamingResponse:
        """Send RCS messages"""
        return RcsResourceWithStreamingResponse(self._messages.rcs)


class AsyncMessagesResourceWithStreamingResponse:
    def __init__(self, messages: AsyncMessagesResource) -> None:
        self._messages = messages

        self.retrieve = async_to_streamed_response_wrapper(
            messages.retrieve,
        )
        self.cancel_scheduled = async_to_streamed_response_wrapper(
            messages.cancel_scheduled,
        )
        self.retrieve_group_messages = async_to_streamed_response_wrapper(
            messages.retrieve_group_messages,
        )
        self.schedule = async_to_streamed_response_wrapper(
            messages.schedule,
        )
        self.send = async_to_streamed_response_wrapper(
            messages.send,
        )
        self.send_group_mms = async_to_streamed_response_wrapper(
            messages.send_group_mms,
        )
        self.send_long_code = async_to_streamed_response_wrapper(
            messages.send_long_code,
        )
        self.send_number_pool = async_to_streamed_response_wrapper(
            messages.send_number_pool,
        )
        self.send_short_code = async_to_streamed_response_wrapper(
            messages.send_short_code,
        )
        self.send_with_alphanumeric_sender = async_to_streamed_response_wrapper(
            messages.send_with_alphanumeric_sender,
        )
        self.whatsapp = async_to_streamed_response_wrapper(
            messages.whatsapp,
        )

    @cached_property
    def rcs(self) -> AsyncRcsResourceWithStreamingResponse:
        """Send RCS messages"""
        return AsyncRcsResourceWithStreamingResponse(self._messages.rcs)
