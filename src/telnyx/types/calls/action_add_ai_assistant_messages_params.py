# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Union, Iterable, ForwardRef
from typing_extensions import TypeAlias, TypedDict

__all__ = ["ActionAddAIAssistantMessagesParams", "Message"]


class ActionAddAIAssistantMessagesParams(TypedDict, total=False):
    client_state: str
    """Use this field to add state to every subsequent webhook.

    It must be a valid Base-64 encoded string.
    """

    command_id: str
    """Use this field to avoid duplicate commands.

    Telnyx will ignore any command with the same `command_id` for the same
    `call_control_id`.
    """

    messages: Iterable[Message]
    """The messages to add to the conversation."""

    trigger_response: bool
    """
    When `true`, the injected messages immediately trigger an assistant
    response/turn instead of waiting for the next natural turn or idle timeout. This
    may interrupt a user who is still speaking. How the turn starts depends on the
    last message in `messages`: if it is a `user` message, the assistant responds to
    that message as if the caller had said it, whether or not `trigger_response` is
    set. Any other last role (`system`, `developer`, `assistant`, `tool`) starts a
    turn with no new user input, as after a long silence. When `trigger_response` is
    not set, a payload that does not end in a `user` message is context only and
    does not start a turn. GPT Live models (`openai/gpt-live-*`) do not support a
    forced mid-session turn: injected `system`, `developer`, and `assistant` content
    is appended to the Live session's instructions and the model brings it into its
    next turn on its own; an injected `tool` record is not forwarded to the Live
    session, so it stays context only and never reaches the Live model. Any of
    `user`, `system`, `developer`, or `assistant` is the supported way to get
    content into the Live session.
    """


if TYPE_CHECKING:
    Message: TypeAlias = Union[
        "UserMessageParam", "AssistantMessageParam", "ToolMessageParam", "SystemMessageParam", "DeveloperMessageParam"
    ]
else:
    Message = Union[
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).UserMessageParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).AssistantMessageParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).ToolMessageParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).SystemMessageParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).DeveloperMessageParam"),
    ]

from .tool_message_param import ToolMessageParam
from .user_message_param import UserMessageParam
from .system_message_param import SystemMessageParam
from .assistant_message_param import AssistantMessageParam
from .developer_message_param import DeveloperMessageParam
