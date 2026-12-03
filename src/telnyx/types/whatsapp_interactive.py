# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .whatsapp_media import WhatsappMedia

__all__ = [
    "WhatsappInteractive",
    "Action",
    "ActionButton",
    "ActionButtonReply",
    "ActionCard",
    "ActionCardAction",
    "ActionCardBody",
    "ActionCardHeader",
    "ActionParameters",
    "ActionParametersFlowActionPayload",
    "ActionSection",
    "ActionSectionProductItem",
    "ActionSectionRow",
    "Body",
    "Footer",
    "Header",
]


class ActionButtonReply(BaseModel):
    id: Optional[str] = None
    """unique identifier for each button, 256 character maximum"""

    title: Optional[str] = None
    """button label, 20 character maximum"""


class ActionButton(BaseModel):
    reply: Optional[ActionButtonReply] = None

    type: Optional[Literal["reply"]] = None


class ActionCardAction(BaseModel):
    catalog_id: Optional[str] = None
    """the unique ID of the catalog"""

    product_retailer_id: Optional[str] = None
    """the unique retailer ID of the product"""


class ActionCardBody(BaseModel):
    text: Optional[str] = None
    """160 character maximum, up to 2 line breaks"""


class ActionCardHeader(BaseModel):
    image: Optional[WhatsappMedia] = None

    type: Optional[Literal["image", "video"]] = None

    video: Optional[WhatsappMedia] = None


class ActionCard(BaseModel):
    action: Optional[ActionCardAction] = None

    body: Optional[ActionCardBody] = None

    card_index: Optional[int] = None
    """unique index for each card (0-9)"""

    header: Optional[ActionCardHeader] = None

    type: Optional[Literal["cta_url"]] = None


class ActionParametersFlowActionPayload(BaseModel):
    """optional initial screen and data.

    When omitted, the flow opens on its first entry screen. Must be omitted when flow_action is data_exchange
    """

    data: Optional[Dict[str, object]] = None
    """input data for the first screen. Must be a non-empty object when provided"""

    screen: Optional[str] = None
    """ID of the first screen to show"""


class ActionParameters(BaseModel):
    display_text: Optional[str] = None
    """button label text, 20 character maximum"""

    flow_action: Optional[Literal["navigate", "data_exchange"]] = None
    """how the flow starts.

    navigate opens the screen in flow_action_payload; data_exchange requests the
    first screen from the business's flow endpoint. Defaults to navigate
    """

    flow_action_payload: Optional[ActionParametersFlowActionPayload] = None
    """optional initial screen and data.

    When omitted, the flow opens on its first entry screen. Must be omitted when
    flow_action is data_exchange
    """

    flow_cta: Optional[str] = None
    """text of the button that opens the flow, 1-20 characters, no emoji.

    Required for flow messages
    """

    flow_id: Optional[str] = None
    """ID of the flow to open. Provide exactly one of flow_id or flow_name"""

    flow_message_version: Optional[str] = None
    """flow message version, must be 3. Required for flow messages"""

    flow_name: Optional[str] = None
    """name of the flow to open. Provide exactly one of flow_id or flow_name"""

    flow_token: Optional[str] = None
    """business-generated identifier for the flow session.

    Returned in the flow response for correlation
    """

    mode: Optional[Literal["draft", "published"]] = None
    """use draft to test an unpublished flow. Defaults to published"""

    url: Optional[str] = None
    """button URL to load when tapped by the user"""


class ActionSectionProductItem(BaseModel):
    product_retailer_id: Optional[str] = None


class ActionSectionRow(BaseModel):
    id: Optional[str] = None
    """arbitrary string identifying the row, 200 character maximum"""

    description: Optional[str] = None
    """row description, 72 character maximum"""

    title: Optional[str] = None
    """row title, 24 character maximum"""


class ActionSection(BaseModel):
    product_items: Optional[List[ActionSectionProductItem]] = None

    rows: Optional[List[ActionSectionRow]] = None

    title: Optional[str] = None
    """section title, 24 character maximum"""


class Action(BaseModel):
    button: Optional[str] = None

    buttons: Optional[List[ActionButton]] = None

    cards: Optional[List[ActionCard]] = None

    catalog_id: Optional[str] = None

    mode: Optional[str] = None

    name: Optional[str] = None

    parameters: Optional[ActionParameters] = None

    product_retailer_id: Optional[str] = None

    sections: Optional[List[ActionSection]] = None


class Body(BaseModel):
    text: Optional[str] = None
    """body text, 1024 character maximum"""


class Footer(BaseModel):
    text: Optional[str] = None
    """footer text, 60 character maximum"""


class Header(BaseModel):
    type: Literal["document", "image", "text", "video"]
    """header type.

    Required when a header is provided; the matching document, image, text, or video
    field must be set
    """

    document: Optional[WhatsappMedia] = None

    image: Optional[WhatsappMedia] = None

    sub_text: Optional[str] = None

    text: Optional[str] = None
    """header text, 60 character maximum"""

    video: Optional[WhatsappMedia] = None


class WhatsappInteractive(BaseModel):
    action: Optional[Action] = None

    body: Optional[Body] = None

    footer: Optional[Footer] = None

    header: Optional[Header] = None

    type: Optional[Literal["cta_url", "list", "carousel", "button", "location_request_message", "flow"]] = None
