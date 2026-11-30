# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["MeetingSessionRetrieveMeetingResponse", "Data", "DataCounts", "DataParticipantEvent", "DataParticipant"]


class DataCounts(BaseModel):
    chat_messages: int
    """Chat messages posted by participants."""

    participants: int
    """Number of entries in `participants`."""

    peak: int
    """Highest number of participants present at the same time."""

    present: int
    """Participants currently in the meeting. 0 once the session has ended."""

    truncated: bool
    """
    True when the session has more than 50,000 participant and chat events and the
    response is built from the first 50,000.
    """


class DataParticipantEvent(BaseModel):
    """A participant joining or leaving the meeting."""

    is_host: bool
    """Host status at the time of the event."""

    name: Optional[str] = None
    """Display name at the time of the event."""

    occurred_at: datetime
    """When the event happened."""

    participant_id: str
    """Matches `participants[].id`."""

    relative_ts: Optional[float] = None
    """Seconds from meeting start, or null when unavailable."""

    type: Literal["join", "leave"]
    """Whether the participant joined or left."""


class DataParticipant(BaseModel):
    """One participant connection seen in the meeting. The bot itself is not listed."""

    id: str
    """The meeting platform's ID for this participant connection.

    Stable while the participant stays connected; a participant who leaves and
    rejoins can receive a new ID and then appears as a second entry. The same value
    is used as `participant_id` on participant events and transcript segments.
    """

    email: Optional[str] = None
    """Email of the calendar invitee whose display name matches this participant.

    Filled only for a session scheduled from a connected calendar, when the name
    matches exactly one invitee or the organizer, and only for the user who owns
    that calendar connection. Otherwise null. The match is by display name and is
    not verified by the meeting platform.
    """

    first_joined_at: Optional[datetime] = None
    """When the participant was first seen joining.

    Null when the join was not observed and the participant was only seen speaking
    or chatting.
    """

    is_host: bool
    """Whether the participant was a host, using the most recent value seen."""

    last_left_at: Optional[datetime] = None
    """When the participant was last seen leaving.

    Null when no leave was observed, which is always the case for `present_at_end`.
    """

    name: Optional[str] = None
    """Display name shown in the meeting, using the most recent value seen.

    Not a verified identity.
    """

    status: Literal["present", "left", "present_at_end"]
    """`present`: the session is live and the participant is in the meeting.

    `left`: a leave was observed. `present_at_end`: the session ended while the
    participant was still in the meeting, so no leave was observed.
    """

    talk_time_seconds: int
    """Approximate total speaking time, from speech start and stop detection."""


class Data(BaseModel):
    """
    Meeting title and timing for a session, with the participants seen in the meeting and their join and leave events. The transcript is not included.
    """

    counts: DataCounts

    ended_at: Optional[datetime] = None
    """Timestamp when the session ended, or null if ongoing."""

    joined_at: Optional[datetime] = None
    """
    Timestamp when the session first became `active`, or null if it never became
    active. This remains positive admission evidence after terminal transitions.
    """

    meeting_url: str
    """The meeting URL the bot joins."""

    participant_events: List[DataParticipantEvent]
    """Join and leave events in the order they happened.

    Speech and chat events are not included; read them from the events operation.
    """

    participants: List[DataParticipant]
    """One entry per participant ID."""

    platform: Literal["zoom", "google_meet", "teams", "webex", "unknown"]
    """Detected meeting platform."""

    session_id: str
    """The meeting session this data belongs to."""

    status: Literal[
        "scheduled", "joining", "waiting_for_admission", "active", "leaving", "ended", "failed", "admission_denied"
    ]
    """Session lifecycle status, as on the retrieve operation."""

    title: Optional[str] = None
    """Meeting title, or null when none is known.

    A title read from the meeting is stored shortly after the bot joins, so it can
    be null on earlier reads.
    """

    title_source: Optional[Literal["calendar", "meeting"]] = None
    """Where `title` came from.

    `calendar` is the title of the calendar event the session was scheduled from.
    `meeting` is the title the meeting showed the bot after it joined, which can be
    a generic platform title. Null when `title` is null.
    """


class MeetingSessionRetrieveMeetingResponse(BaseModel):
    data: Data
    """
    Meeting title and timing for a session, with the participants seen in the
    meeting and their join and leave events. The transcript is not included.
    """
