# Shared Types

```python
from telnyx.types import (
    APIError,
    AvailablePhoneNumbersMetadata,
    AzureVoiceSettings,
    BookAppointmentTool,
    BookAppointmentToolParams,
    CallControlBucketIDs,
    CallControlRetrievalTool,
    CheckAvailabilityTool,
    CheckAvailabilityToolParams,
    ConnectionJitterBuffer,
    ConnectionNoiseSuppressionDetails,
    ConnectionsPaginationMeta,
    CostInformation,
    Cursor,
    DocReqsRequirementType,
    Feature,
    HostedNumber,
    InworldVoiceSettings,
    MessagingError,
    MessagingFeatureSet,
    MessagingHostedNumberOrder,
    MessagingPaginationMeta,
    Metadata,
    MinimaxVoiceSettings,
    NetappsLocation,
    NumberHealthMetrics,
    PhoneNumberWithMessagingSettings,
    PhoneNumbersJobPhoneNumber,
    PortingOrderStatus,
    PortingOrdersExceptionType,
    RegionInformation,
    ReputationData,
    ResembleVoiceSettings,
    RoomParticipant,
    ShortCode,
    SimCardStatus,
    SimpleSimCard,
    SubNumberOrderRegulatoryRequirementWithValue,
    WhatsappTemplateData,
    XaiVoiceSettings,
)
```

# BrowserSessions

Types:

```python
from telnyx.types import (
    Session,
    BrowserSessionCreateResponse,
    BrowserSessionRetrieveResponse,
    BrowserSessionListResponse,
    BrowserSessionDeleteResponse,
    BrowserSessionRetrieveArtifactResponse,
)
```

Methods:

- <code title="post /browser_sessions">client.browser_sessions.<a href="./src/telnyx/resources/browser_sessions/browser_sessions.py">create</a>(\*\*<a href="src/telnyx/types/browser_session_create_params.py">params</a>) -> <a href="./src/telnyx/types/browser_session_create_response.py">BrowserSessionCreateResponse</a></code>
- <code title="get /browser_sessions/{id}">client.browser_sessions.<a href="./src/telnyx/resources/browser_sessions/browser_sessions.py">retrieve</a>(id) -> <a href="./src/telnyx/types/browser_session_retrieve_response.py">BrowserSessionRetrieveResponse</a></code>
- <code title="get /browser_sessions">client.browser_sessions.<a href="./src/telnyx/resources/browser_sessions/browser_sessions.py">list</a>(\*\*<a href="src/telnyx/types/browser_session_list_params.py">params</a>) -> <a href="./src/telnyx/types/browser_session_list_response.py">BrowserSessionListResponse</a></code>
- <code title="delete /browser_sessions/{id}">client.browser_sessions.<a href="./src/telnyx/resources/browser_sessions/browser_sessions.py">delete</a>(id) -> <a href="./src/telnyx/types/browser_session_delete_response.py">BrowserSessionDeleteResponse</a></code>
- <code title="get /browser_sessions/{id}/artifacts/{artifactId}">client.browser_sessions.<a href="./src/telnyx/resources/browser_sessions/browser_sessions.py">retrieve_artifact</a>(artifact_id, \*, id) -> <a href="./src/telnyx/types/browser_session_retrieve_artifact_response.py">BrowserSessionRetrieveArtifactResponse</a></code>

## Actions

Types:

```python
from telnyx.types.browser_sessions import (
    ActionResponse,
    ClickAction,
    FillAction,
    NavigateAction,
    ObserveAction,
    PressAction,
    ScreenshotAction,
    ScrollAction,
    SelectAction,
    WaitForAction,
    ActionCreateResponse,
    ActionRetrieveResponse,
)
```

Methods:

- <code title="post /browser_sessions/{id}/actions">client.browser_sessions.actions.<a href="./src/telnyx/resources/browser_sessions/actions.py">create</a>(id, \*\*<a href="src/telnyx/types/browser_sessions/action_create_params.py">params</a>) -> <a href="./src/telnyx/types/browser_sessions/action_create_response.py">ActionCreateResponse</a></code>
- <code title="get /browser_sessions/{id}/actions/{actionId}">client.browser_sessions.actions.<a href="./src/telnyx/resources/browser_sessions/actions.py">retrieve</a>(action_id, \*, id) -> <a href="./src/telnyx/types/browser_sessions/action_retrieve_response.py">ActionRetrieveResponse</a></code>

# Legacy

## Reporting

### BatchDetailRecords

Types:

```python
from telnyx.types.legacy.reporting import Filter
```

#### Messaging

Types:

```python
from telnyx.types.legacy.reporting.batch_detail_records import (
    BatchCsvPaginationMeta,
    BatchCsvPaginationMeta705dfa7312,
    MdrDetailReportResponse,
    MessagingCreateResponse,
    MessagingRetrieveResponse,
    MessagingDeleteResponse,
)
```

Methods:

- <code title="post /legacy/reporting/batch_detail_records/messaging">client.legacy.reporting.batch_detail_records.messaging.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/messaging.py">create</a>(\*\*<a href="src/telnyx/types/legacy/reporting/batch_detail_records/messaging_create_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/messaging_create_response.py">MessagingCreateResponse</a></code>
- <code title="get /legacy/reporting/batch_detail_records/messaging/{id}">client.legacy.reporting.batch_detail_records.messaging.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/messaging.py">retrieve</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/messaging_retrieve_response.py">MessagingRetrieveResponse</a></code>
- <code title="get /legacy/reporting/batch_detail_records/messaging">client.legacy.reporting.batch_detail_records.messaging.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/messaging.py">list</a>(\*\*<a href="src/telnyx/types/legacy/reporting/batch_detail_records/messaging_list_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/mdr_detail_report_response.py">SyncDefaultFlatPagination[MdrDetailReportResponse]</a></code>
- <code title="delete /legacy/reporting/batch_detail_records/messaging/{id}">client.legacy.reporting.batch_detail_records.messaging.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/messaging.py">delete</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/messaging_delete_response.py">MessagingDeleteResponse</a></code>

#### SpeechToText

Types:

```python
from telnyx.types.legacy.reporting.batch_detail_records import (
    SttDetailReportResponse,
    SpeechToTextCreateResponse,
    SpeechToTextRetrieveResponse,
    SpeechToTextListResponse,
    SpeechToTextDeleteResponse,
)
```

Methods:

- <code title="post /legacy/reporting/batch_detail_records/speech_to_text">client.legacy.reporting.batch_detail_records.speech_to_text.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/speech_to_text.py">create</a>(\*\*<a href="src/telnyx/types/legacy/reporting/batch_detail_records/speech_to_text_create_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/speech_to_text_create_response.py">SpeechToTextCreateResponse</a></code>
- <code title="get /legacy/reporting/batch_detail_records/speech_to_text/{id}">client.legacy.reporting.batch_detail_records.speech_to_text.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/speech_to_text.py">retrieve</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/speech_to_text_retrieve_response.py">SpeechToTextRetrieveResponse</a></code>
- <code title="get /legacy/reporting/batch_detail_records/speech_to_text">client.legacy.reporting.batch_detail_records.speech_to_text.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/speech_to_text.py">list</a>(\*\*<a href="src/telnyx/types/legacy/reporting/batch_detail_records/speech_to_text_list_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/speech_to_text_list_response.py">SpeechToTextListResponse</a></code>
- <code title="delete /legacy/reporting/batch_detail_records/speech_to_text/{id}">client.legacy.reporting.batch_detail_records.speech_to_text.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/speech_to_text.py">delete</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/speech_to_text_delete_response.py">SpeechToTextDeleteResponse</a></code>

#### Voice

Types:

```python
from telnyx.types.legacy.reporting.batch_detail_records import (
    CdrDetailedReqResponse,
    VoiceCreateResponse,
    VoiceRetrieveResponse,
    VoiceDeleteResponse,
    VoiceRetrieveFieldsResponse,
)
```

Methods:

- <code title="post /legacy/reporting/batch_detail_records/voice">client.legacy.reporting.batch_detail_records.voice.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/voice.py">create</a>(\*\*<a href="src/telnyx/types/legacy/reporting/batch_detail_records/voice_create_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/voice_create_response.py">VoiceCreateResponse</a></code>
- <code title="get /legacy/reporting/batch_detail_records/voice/{id}">client.legacy.reporting.batch_detail_records.voice.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/voice.py">retrieve</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/voice_retrieve_response.py">VoiceRetrieveResponse</a></code>
- <code title="get /legacy/reporting/batch_detail_records/voice">client.legacy.reporting.batch_detail_records.voice.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/voice.py">list</a>(\*\*<a href="src/telnyx/types/legacy/reporting/batch_detail_records/voice_list_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/cdr_detailed_req_response.py">SyncDefaultFlatPagination[CdrDetailedReqResponse]</a></code>
- <code title="delete /legacy/reporting/batch_detail_records/voice/{id}">client.legacy.reporting.batch_detail_records.voice.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/voice.py">delete</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/voice_delete_response.py">VoiceDeleteResponse</a></code>
- <code title="get /legacy/reporting/batch_detail_records/voice/fields">client.legacy.reporting.batch_detail_records.voice.<a href="./src/telnyx/resources/legacy/reporting/batch_detail_records/voice.py">retrieve_fields</a>() -> <a href="./src/telnyx/types/legacy/reporting/batch_detail_records/voice_retrieve_fields_response.py">VoiceRetrieveFieldsResponse</a></code>

### UsageReports

Types:

```python
from telnyx.types.legacy.reporting import UsageReportRetrieveSpeechToTextResponse
```

Methods:

- <code title="get /legacy/reporting/usage_reports/speech_to_text">client.legacy.reporting.usage_reports.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/usage_reports.py">retrieve_speech_to_text</a>(\*\*<a href="src/telnyx/types/legacy/reporting/usage_report_retrieve_speech_to_text_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/usage_report_retrieve_speech_to_text_response.py">UsageReportRetrieveSpeechToTextResponse</a></code>

#### Messaging

Types:

```python
from telnyx.types.legacy.reporting.usage_reports import (
    MdrUsageReportResponseLegacy,
    StandardPaginationMeta,
    StandardPaginationMetaFfba4faa88,
    MessagingCreateResponse,
    MessagingRetrieveResponse,
    MessagingDeleteResponse,
)
```

Methods:

- <code title="post /legacy/reporting/usage_reports/messaging">client.legacy.reporting.usage_reports.messaging.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/messaging.py">create</a>(\*\*<a href="src/telnyx/types/legacy/reporting/usage_reports/messaging_create_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/messaging_create_response.py">MessagingCreateResponse</a></code>
- <code title="get /legacy/reporting/usage_reports/messaging/{id}">client.legacy.reporting.usage_reports.messaging.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/messaging.py">retrieve</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/messaging_retrieve_response.py">MessagingRetrieveResponse</a></code>
- <code title="get /legacy/reporting/usage_reports/messaging">client.legacy.reporting.usage_reports.messaging.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/messaging.py">list</a>(\*\*<a href="src/telnyx/types/legacy/reporting/usage_reports/messaging_list_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/mdr_usage_report_response_legacy.py">SyncPerPagePagination[MdrUsageReportResponseLegacy]</a></code>
- <code title="delete /legacy/reporting/usage_reports/messaging/{id}">client.legacy.reporting.usage_reports.messaging.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/messaging.py">delete</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/messaging_delete_response.py">MessagingDeleteResponse</a></code>

#### NumberLookup

Types:

```python
from telnyx.types.legacy.reporting.usage_reports import (
    TelcoDataAggregation,
    TelcoDataUsageRecord,
    TelcoDataUsageReportResponse,
    NumberLookupCreateResponse,
    NumberLookupRetrieveResponse,
)
```

Methods:

- <code title="post /legacy/reporting/usage_reports/number_lookup">client.legacy.reporting.usage_reports.number_lookup.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/number_lookup.py">create</a>(\*\*<a href="src/telnyx/types/legacy/reporting/usage_reports/number_lookup_create_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/number_lookup_create_response.py">NumberLookupCreateResponse</a></code>
- <code title="get /legacy/reporting/usage_reports/number_lookup/{id}">client.legacy.reporting.usage_reports.number_lookup.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/number_lookup.py">retrieve</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/number_lookup_retrieve_response.py">NumberLookupRetrieveResponse</a></code>
- <code title="get /legacy/reporting/usage_reports/number_lookup">client.legacy.reporting.usage_reports.number_lookup.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/number_lookup.py">list</a>(\*\*<a href="src/telnyx/types/legacy/reporting/usage_reports/number_lookup_list_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/telco_data_usage_report_response.py">SyncPerPagePagination[TelcoDataUsageReportResponse]</a></code>
- <code title="delete /legacy/reporting/usage_reports/number_lookup/{id}">client.legacy.reporting.usage_reports.number_lookup.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/number_lookup.py">delete</a>(id) -> None</code>

#### Voice

Types:

```python
from telnyx.types.legacy.reporting.usage_reports import (
    CdrUsageReportResponseLegacy,
    VoiceCreateResponse,
    VoiceRetrieveResponse,
    VoiceDeleteResponse,
)
```

Methods:

- <code title="post /legacy/reporting/usage_reports/voice">client.legacy.reporting.usage_reports.voice.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/voice.py">create</a>(\*\*<a href="src/telnyx/types/legacy/reporting/usage_reports/voice_create_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/voice_create_response.py">VoiceCreateResponse</a></code>
- <code title="get /legacy/reporting/usage_reports/voice/{id}">client.legacy.reporting.usage_reports.voice.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/voice.py">retrieve</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/voice_retrieve_response.py">VoiceRetrieveResponse</a></code>
- <code title="get /legacy/reporting/usage_reports/voice">client.legacy.reporting.usage_reports.voice.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/voice.py">list</a>(\*\*<a href="src/telnyx/types/legacy/reporting/usage_reports/voice_list_params.py">params</a>) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/cdr_usage_report_response_legacy.py">SyncPerPagePagination[CdrUsageReportResponseLegacy]</a></code>
- <code title="delete /legacy/reporting/usage_reports/voice/{id}">client.legacy.reporting.usage_reports.voice.<a href="./src/telnyx/resources/legacy/reporting/usage_reports/voice.py">delete</a>(id) -> <a href="./src/telnyx/types/legacy/reporting/usage_reports/voice_delete_response.py">VoiceDeleteResponse</a></code>

# OAuth

Types:

```python
from telnyx.types import (
    OAuthRetrieveResponse,
    OAuthGrantsResponse,
    OAuthIntrospectResponse,
    OAuthRegisterResponse,
    OAuthRetrieveAuthorizeResponse,
    OAuthRetrieveJwksResponse,
    OAuthTokenResponse,
)
```

Methods:

- <code title="get /oauth/consent/{consent_token}">client.oauth.<a href="./src/telnyx/resources/oauth.py">retrieve</a>(consent_token) -> <a href="./src/telnyx/types/oauth_retrieve_response.py">OAuthRetrieveResponse</a></code>
- <code title="post /oauth/grants">client.oauth.<a href="./src/telnyx/resources/oauth.py">grants</a>(\*\*<a href="src/telnyx/types/oauth_grants_params.py">params</a>) -> <a href="./src/telnyx/types/oauth_grants_response.py">OAuthGrantsResponse</a></code>
- <code title="post /oauth/introspect">client.oauth.<a href="./src/telnyx/resources/oauth.py">introspect</a>(\*\*<a href="src/telnyx/types/oauth_introspect_params.py">params</a>) -> <a href="./src/telnyx/types/oauth_introspect_response.py">OAuthIntrospectResponse</a></code>
- <code title="post /oauth/register">client.oauth.<a href="./src/telnyx/resources/oauth.py">register</a>(\*\*<a href="src/telnyx/types/oauth_register_params.py">params</a>) -> <a href="./src/telnyx/types/oauth_register_response.py">OAuthRegisterResponse</a></code>
- <code title="get /oauth/authorize">client.oauth.<a href="./src/telnyx/resources/oauth.py">retrieve_authorize</a>(\*\*<a href="src/telnyx/types/oauth_retrieve_authorize_params.py">params</a>) -> str</code>
- <code title="get /oauth/jwks">client.oauth.<a href="./src/telnyx/resources/oauth.py">retrieve_jwks</a>() -> <a href="./src/telnyx/types/oauth_retrieve_jwks_response.py">OAuthRetrieveJwksResponse</a></code>
- <code title="post /oauth/token">client.oauth.<a href="./src/telnyx/resources/oauth.py">token</a>(\*\*<a href="src/telnyx/types/oauth_token_params.py">params</a>) -> <a href="./src/telnyx/types/oauth_token_response.py">OAuthTokenResponse</a></code>

# OAuthClients

Types:

```python
from telnyx.types import (
    OAuthClient,
    PaginationMetaOAuth,
    OAuthClientCreateResponse,
    OAuthClientRetrieveResponse,
    OAuthClientUpdateResponse,
)
```

Methods:

- <code title="post /oauth_clients">client.oauth_clients.<a href="./src/telnyx/resources/oauth_clients.py">create</a>(\*\*<a href="src/telnyx/types/oauth_client_create_params.py">params</a>) -> <a href="./src/telnyx/types/oauth_client_create_response.py">OAuthClientCreateResponse</a></code>
- <code title="get /oauth_clients/{id}">client.oauth_clients.<a href="./src/telnyx/resources/oauth_clients.py">retrieve</a>(id) -> <a href="./src/telnyx/types/oauth_client_retrieve_response.py">OAuthClientRetrieveResponse</a></code>
- <code title="patch /oauth_clients/{id}">client.oauth_clients.<a href="./src/telnyx/resources/oauth_clients.py">update</a>(id, \*\*<a href="src/telnyx/types/oauth_client_update_params.py">params</a>) -> <a href="./src/telnyx/types/oauth_client_update_response.py">OAuthClientUpdateResponse</a></code>
- <code title="get /oauth_clients">client.oauth_clients.<a href="./src/telnyx/resources/oauth_clients.py">list</a>(\*\*<a href="src/telnyx/types/oauth_client_list_params.py">params</a>) -> <a href="./src/telnyx/types/oauth_client.py">SyncDefaultFlatPagination[OAuthClient]</a></code>
- <code title="delete /oauth_clients/{id}">client.oauth_clients.<a href="./src/telnyx/resources/oauth_clients.py">delete</a>(id) -> None</code>

# OAuthGrants

Types:

```python
from telnyx.types import OAuthGrant, OAuthGrantRetrieveResponse, OAuthGrantDeleteResponse
```

Methods:

- <code title="get /oauth_grants/{id}">client.oauth_grants.<a href="./src/telnyx/resources/oauth_grants.py">retrieve</a>(id) -> <a href="./src/telnyx/types/oauth_grant_retrieve_response.py">OAuthGrantRetrieveResponse</a></code>
- <code title="get /oauth_grants">client.oauth_grants.<a href="./src/telnyx/resources/oauth_grants.py">list</a>(\*\*<a href="src/telnyx/types/oauth_grant_list_params.py">params</a>) -> <a href="./src/telnyx/types/oauth_grant.py">SyncDefaultFlatPagination[OAuthGrant]</a></code>
- <code title="delete /oauth_grants/{id}">client.oauth_grants.<a href="./src/telnyx/resources/oauth_grants.py">delete</a>(id) -> <a href="./src/telnyx/types/oauth_grant_delete_response.py">OAuthGrantDeleteResponse</a></code>

# Webhooks

Types:

```python
from telnyx.types import (
    CallAIGatherEnded,
    CallAIGatherMessageHistoryUpdated,
    CallAIGatherPartialResults,
    CallAnswered,
    CallBridged,
    CallConversationEnded,
    CallConversationInsightsGenerated,
    CallDtmfReceived,
    CallEnqueued,
    CallForkStarted,
    CallForkStopped,
    CallGatherEnded,
    CallHangup,
    CallInitiated,
    CallLeftQueue,
    CallMachineDetectionEnded,
    CallMachineGreetingEnded,
    CallMachinePremiumDetectionEnded,
    CallMachinePremiumGreetingEnded,
    CallPlaybackEnded,
    CallPlaybackStarted,
    CallRecordingError,
    CallRecordingSaved,
    CallRecordingTranscriptionSaved,
    CallReferCompleted,
    CallReferFailed,
    CallReferStarted,
    CallSiprecFailed,
    CallSiprecStarted,
    CallSiprecStopped,
    CallSpeakEnded,
    CallSpeakStarted,
    CallStreamingFailed,
    CallStreamingStarted,
    CallStreamingStopped,
    CampaignStatusUpdate,
    ConferenceCreated,
    ConferenceEnded,
    ConferenceFloorChanged,
    ConferenceParticipantJoined,
    ConferenceParticipantLeft,
    ConferenceParticipantPlaybackEnded,
    ConferenceParticipantPlaybackStarted,
    ConferenceParticipantSpeakEnded,
    ConferenceParticipantSpeakStarted,
    ConferencePlaybackEnded,
    ConferencePlaybackStarted,
    ConferenceRecordingSaved,
    ConferenceSpeakEnded,
    ConferenceSpeakStarted,
    FaxDelivered,
    FaxFailed,
    FaxMediaProcessed,
    FaxQueued,
    FaxSendingStarted,
    InboundMessage,
    InboundSipHeader,
    MessagingInboundMessage,
    NumberOrderStatusUpdate,
    OutboundMessage,
    ReplacedLinkClick,
    Transcription,
    WhatsappAccountUpdate,
    WhatsappMessageEcho,
    CallAIGatherEndedWebhookEvent,
    CallAIGatherMessageHistoryUpdatedWebhookEvent,
    CallAIGatherPartialResultsWebhookEvent,
    ArtifactCompletedWebhookEvent,
    ArtifactFailedWebhookEvent,
    CallAnalyzedWebhookEvent,
    CallAnsweredWebhookEvent,
    CallBridgedWebhookEvent,
    CallConversationCreatedWebhookEvent,
    CallConversationEndedWebhookEvent,
    CallConversationInsightsGeneratedWebhookEvent,
    CallConversationMessagesAddedWebhookEvent,
    CallConversationStartFailedWebhookEvent,
    CallCostWebhookEvent,
    CallDeepfakeDetectionErrorWebhookEvent,
    CallDeepfakeDetectionResultWebhookEvent,
    CallDtmfReceivedWebhookEvent,
    CallEnqueuedWebhookEvent,
    CallForkStartedWebhookEvent,
    CallForkStoppedWebhookEvent,
    CallGatherEndedWebhookEvent,
    CallHangupWebhookEvent,
    CallHoldWebhookEvent,
    CallInitiatedWebhookEvent,
    CallLeftQueueWebhookEvent,
    CallMachineDetectionEndedWebhookEvent,
    CallMachineGreetingEndedWebhookEvent,
    CallMachinePremiumCallScreeningDetectedWebhookEvent,
    CallMachinePremiumDetectionEndedWebhookEvent,
    CallMachinePremiumDetectionStartedWebhookEvent,
    CallMachinePremiumGreetingEndedWebhookEvent,
    CallPaymentCompletedWebhookEvent,
    CallPaymentProgressWebhookEvent,
    CallPlaybackEndedWebhookEvent,
    CallPlaybackStartedWebhookEvent,
    CallRecordingErrorWebhookEvent,
    CallRecordingSavedWebhookEvent,
    CallRecordingTranscriptionSavedWebhookEvent,
    CallReferCompletedWebhookEvent,
    CallReferFailedWebhookEvent,
    CallReferStartedWebhookEvent,
    CallSiprecFailedWebhookEvent,
    CallSiprecStartedWebhookEvent,
    CallSiprecStoppedWebhookEvent,
    CallSpeakEndedWebhookEvent,
    CallSpeakStartedWebhookEvent,
    CallStreamingFailedWebhookEvent,
    CallStreamingStartedWebhookEvent,
    CallStreamingStoppedWebhookEvent,
    CallUnholdWebhookEvent,
    ConferenceCreatedWebhookEvent,
    ConferenceEndedWebhookEvent,
    ConferenceParticipantJoinedWebhookEvent,
    ConferenceParticipantLeftWebhookEvent,
    ConferenceParticipantPlaybackEndedWebhookEvent,
    ConferenceParticipantPlaybackStartedWebhookEvent,
    ConferenceParticipantSpeakEndedWebhookEvent,
    ConferenceParticipantSpeakStartedWebhookEvent,
    ConferencePlaybackEndedWebhookEvent,
    ConferencePlaybackStartedWebhookEvent,
    ConferenceRecordingSavedWebhookEvent,
    ConferenceSpeakEndedWebhookEvent,
    ConferenceSpeakStartedWebhookEvent,
    DeliveryUpdateWebhookEvent,
    HostedNumberOrderEventWebhookEvent,
    InboundMessageWebhookEvent,
    NumberReputationExternalVerificationStatusChangedWebhookEvent,
    NumberReputationNumberFlaggedWebhookEvent,
    NumberReputationNumberRemovedWebhookEvent,
    RecordingDeletedWebhookEvent,
    RecordingDeletionFailedWebhookEvent,
    RecordingExportFailedWebhookEvent,
    RecordingExportedWebhookEvent,
    ReplacedLinkClickWebhookEvent,
    SessionStatusChangedWebhookEvent,
    TranscriptCompletedWebhookEvent,
    TranscriptDeletedWebhookEvent,
    TranscriptionWebhookEvent,
    WhatsappWabaAddedWebhookEvent,
    CallAIGatherEndedWebhookEvent,
    CallAIGatherMessageHistoryUpdatedWebhookEvent,
    CallAIGatherPartialResultsWebhookEvent,
    ArtifactCompletedWebhookEvent,
    ArtifactFailedWebhookEvent,
    CallAnalyzedWebhookEvent,
    CallAnsweredWebhookEvent,
    CallBridgedWebhookEvent,
    CallConversationCreatedWebhookEvent,
    CallConversationEndedWebhookEvent,
    CallConversationInsightsGeneratedWebhookEvent,
    CallConversationMessagesAddedWebhookEvent,
    CallConversationStartFailedWebhookEvent,
    CallCostWebhookEvent,
    CallDeepfakeDetectionErrorWebhookEvent,
    CallDeepfakeDetectionResultWebhookEvent,
    CallDtmfReceivedWebhookEvent,
    CallEnqueuedWebhookEvent,
    CallForkStartedWebhookEvent,
    CallForkStoppedWebhookEvent,
    CallGatherEndedWebhookEvent,
    CallHangupWebhookEvent,
    CallHoldWebhookEvent,
    CallInitiatedWebhookEvent,
    CallLeftQueueWebhookEvent,
    CallMachineDetectionEndedWebhookEvent,
    CallMachineGreetingEndedWebhookEvent,
    CallMachinePremiumCallScreeningDetectedWebhookEvent,
    CallMachinePremiumDetectionEndedWebhookEvent,
    CallMachinePremiumDetectionStartedWebhookEvent,
    CallMachinePremiumGreetingEndedWebhookEvent,
    CallPaymentCompletedWebhookEvent,
    CallPaymentProgressWebhookEvent,
    CallPlaybackEndedWebhookEvent,
    CallPlaybackStartedWebhookEvent,
    CallRecordingErrorWebhookEvent,
    CallRecordingSavedWebhookEvent,
    CallRecordingTranscriptionSavedWebhookEvent,
    CallReferCompletedWebhookEvent,
    CallReferFailedWebhookEvent,
    CallReferStartedWebhookEvent,
    CallSiprecFailedWebhookEvent,
    CallSiprecStartedWebhookEvent,
    CallSiprecStoppedWebhookEvent,
    CallSpeakEndedWebhookEvent,
    CallSpeakStartedWebhookEvent,
    CallStreamingFailedWebhookEvent,
    CallStreamingStartedWebhookEvent,
    CallStreamingStoppedWebhookEvent,
    CallUnholdWebhookEvent,
    ConferenceCreatedWebhookEvent,
    ConferenceEndedWebhookEvent,
    ConferenceParticipantJoinedWebhookEvent,
    ConferenceParticipantLeftWebhookEvent,
    ConferenceParticipantPlaybackEndedWebhookEvent,
    ConferenceParticipantPlaybackStartedWebhookEvent,
    ConferenceParticipantSpeakEndedWebhookEvent,
    ConferenceParticipantSpeakStartedWebhookEvent,
    ConferencePlaybackEndedWebhookEvent,
    ConferencePlaybackStartedWebhookEvent,
    ConferenceRecordingSavedWebhookEvent,
    ConferenceSpeakEndedWebhookEvent,
    ConferenceSpeakStartedWebhookEvent,
    DeliveryUpdateWebhookEvent,
    HostedNumberOrderEventWebhookEvent,
    InboundMessageWebhookEvent,
    NumberReputationExternalVerificationStatusChangedWebhookEvent,
    NumberReputationNumberFlaggedWebhookEvent,
    NumberReputationNumberRemovedWebhookEvent,
    RecordingDeletedWebhookEvent,
    RecordingDeletionFailedWebhookEvent,
    RecordingExportFailedWebhookEvent,
    RecordingExportedWebhookEvent,
    ReplacedLinkClickWebhookEvent,
    SessionStatusChangedWebhookEvent,
    TranscriptCompletedWebhookEvent,
    TranscriptDeletedWebhookEvent,
    TranscriptionWebhookEvent,
    WhatsappWabaAddedWebhookEvent,
    UnsafeUnwrapWebhookEvent,
    UnwrapWebhookEvent,
)
```

# AccessIPAddress

Types:

```python
from telnyx.types import (
    AccessIPAddressResponse,
    CloudflareSyncStatus,
    PaginationMetaCloudflareIPListSync,
)
```

Methods:

- <code title="post /access_ip_address">client.access_ip_address.<a href="./src/telnyx/resources/access_ip_address.py">create</a>(\*\*<a href="src/telnyx/types/access_ip_address_create_params.py">params</a>) -> <a href="./src/telnyx/types/access_ip_address_response.py">AccessIPAddressResponse</a></code>
- <code title="get /access_ip_address/{access_ip_address_id}">client.access_ip_address.<a href="./src/telnyx/resources/access_ip_address.py">retrieve</a>(access_ip_address_id) -> <a href="./src/telnyx/types/access_ip_address_response.py">AccessIPAddressResponse</a></code>
- <code title="get /access_ip_address">client.access_ip_address.<a href="./src/telnyx/resources/access_ip_address.py">list</a>(\*\*<a href="src/telnyx/types/access_ip_address_list_params.py">params</a>) -> <a href="./src/telnyx/types/access_ip_address_response.py">SyncDefaultFlatPagination[AccessIPAddressResponse]</a></code>
- <code title="delete /access_ip_address/{access_ip_address_id}">client.access_ip_address.<a href="./src/telnyx/resources/access_ip_address.py">delete</a>(access_ip_address_id) -> <a href="./src/telnyx/types/access_ip_address_response.py">AccessIPAddressResponse</a></code>

# AccessIPRanges

Types:

```python
from telnyx.types import AccessIPRange
```

Methods:

- <code title="post /access_ip_ranges">client.access_ip_ranges.<a href="./src/telnyx/resources/access_ip_ranges.py">create</a>(\*\*<a href="src/telnyx/types/access_ip_range_create_params.py">params</a>) -> <a href="./src/telnyx/types/access_ip_range.py">AccessIPRange</a></code>
- <code title="get /access_ip_ranges">client.access_ip_ranges.<a href="./src/telnyx/resources/access_ip_ranges.py">list</a>(\*\*<a href="src/telnyx/types/access_ip_range_list_params.py">params</a>) -> <a href="./src/telnyx/types/access_ip_range.py">SyncDefaultFlatPagination[AccessIPRange]</a></code>
- <code title="delete /access_ip_ranges/{access_ip_range_id}">client.access_ip_ranges.<a href="./src/telnyx/resources/access_ip_ranges.py">delete</a>(access_ip_range_id) -> <a href="./src/telnyx/types/access_ip_range.py">AccessIPRange</a></code>

# Actions

Types:

```python
from telnyx.types import WirelessError
```

## Purchase

Types:

```python
from telnyx.types.actions import WirelessErrorC5290d5308, PurchaseCreateResponse
```

Methods:

- <code title="post /actions/purchase/esims">client.actions.purchase.<a href="./src/telnyx/resources/actions/purchase.py">create</a>(\*\*<a href="src/telnyx/types/actions/purchase_create_params.py">params</a>) -> <a href="./src/telnyx/types/actions/purchase_create_response.py">PurchaseCreateResponse</a></code>

## Register

Types:

```python
from telnyx.types.actions import RegisterCreateResponse
```

Methods:

- <code title="post /actions/register/sim_cards">client.actions.register.<a href="./src/telnyx/resources/actions/register.py">create</a>(\*\*<a href="src/telnyx/types/actions/register_create_params.py">params</a>) -> <a href="./src/telnyx/types/actions/register_create_response.py">RegisterCreateResponse</a></code>

# Addresses

Types:

```python
from telnyx.types import (
    Address,
    AddressCreateResponse,
    AddressRetrieveResponse,
    AddressDeleteResponse,
)
```

Methods:

- <code title="post /addresses">client.addresses.<a href="./src/telnyx/resources/addresses/addresses.py">create</a>(\*\*<a href="src/telnyx/types/address_create_params.py">params</a>) -> <a href="./src/telnyx/types/address_create_response.py">AddressCreateResponse</a></code>
- <code title="get /addresses/{id}">client.addresses.<a href="./src/telnyx/resources/addresses/addresses.py">retrieve</a>(id) -> <a href="./src/telnyx/types/address_retrieve_response.py">AddressRetrieveResponse</a></code>
- <code title="get /addresses">client.addresses.<a href="./src/telnyx/resources/addresses/addresses.py">list</a>(\*\*<a href="src/telnyx/types/address_list_params.py">params</a>) -> <a href="./src/telnyx/types/address.py">SyncDefaultFlatPagination[Address]</a></code>
- <code title="delete /addresses/{id}">client.addresses.<a href="./src/telnyx/resources/addresses/addresses.py">delete</a>(id) -> <a href="./src/telnyx/types/address_delete_response.py">AddressDeleteResponse</a></code>

## Actions

Types:

```python
from telnyx.types.addresses import ActionAcceptSuggestionsResponse, ActionValidateResponse
```

Methods:

- <code title="post /addresses/{id}/actions/accept_suggestions">client.addresses.actions.<a href="./src/telnyx/resources/addresses/actions.py">accept_suggestions</a>(address_uuid, \*\*<a href="src/telnyx/types/addresses/action_accept_suggestions_params.py">params</a>) -> <a href="./src/telnyx/types/addresses/action_accept_suggestions_response.py">ActionAcceptSuggestionsResponse</a></code>
- <code title="post /addresses/actions/validate">client.addresses.actions.<a href="./src/telnyx/resources/addresses/actions.py">validate</a>(\*\*<a href="src/telnyx/types/addresses/action_validate_params.py">params</a>) -> <a href="./src/telnyx/types/addresses/action_validate_response.py">ActionValidateResponse</a></code>

# AdvancedOrders

Types:

```python
from telnyx.types import AdvancedOrder, AdvancedOrderRequest, AdvancedOrderListResponse
```

Methods:

- <code title="post /advanced_orders">client.advanced_orders.<a href="./src/telnyx/resources/advanced_orders.py">create</a>(\*\*<a href="src/telnyx/types/advanced_order_create_params.py">params</a>) -> <a href="./src/telnyx/types/advanced_order.py">AdvancedOrder</a></code>
- <code title="get /advanced_orders/{order_id}">client.advanced_orders.<a href="./src/telnyx/resources/advanced_orders.py">retrieve</a>(order_id) -> <a href="./src/telnyx/types/advanced_order.py">AdvancedOrder</a></code>
- <code title="get /advanced_orders">client.advanced_orders.<a href="./src/telnyx/resources/advanced_orders.py">list</a>() -> <a href="./src/telnyx/types/advanced_order_list_response.py">AdvancedOrderListResponse</a></code>
- <code title="patch /advanced_orders/{advanced-order-id}/requirement_group">client.advanced_orders.<a href="./src/telnyx/resources/advanced_orders.py">update_requirement_group</a>(advanced_order_id, \*\*<a href="src/telnyx/types/advanced_order_update_requirement_group_params.py">params</a>) -> <a href="./src/telnyx/types/advanced_order.py">AdvancedOrder</a></code>

# AI

Types:

```python
from telnyx.types import (
    IntRange,
    ModelMetadata,
    ModelsResponse,
    SandboxesMeta,
    AIRetrieveConversationHistoriesResponse,
    AIRetrieveSandboxAccessResponse,
    AIRetrieveSandboxGPUTypesResponse,
    AISummarizeResponse,
)
```

Methods:

- <code title="get /ai/conversation_histories">client.ai.<a href="./src/telnyx/resources/ai/ai.py">retrieve_conversation_histories</a>(\*\*<a href="src/telnyx/types/ai_retrieve_conversation_histories_params.py">params</a>) -> <a href="./src/telnyx/types/ai_retrieve_conversation_histories_response.py">SyncDefaultFlatPagination[AIRetrieveConversationHistoriesResponse]</a></code>
- <code title="get /ai/sandbox-access">client.ai.<a href="./src/telnyx/resources/ai/ai.py">retrieve_sandbox_access</a>() -> <a href="./src/telnyx/types/ai_retrieve_sandbox_access_response.py">AIRetrieveSandboxAccessResponse</a></code>
- <code title="get /ai/sandbox-gpu-types">client.ai.<a href="./src/telnyx/resources/ai/ai.py">retrieve_sandbox_gpu_types</a>(\*\*<a href="src/telnyx/types/ai_retrieve_sandbox_gpu_types_params.py">params</a>) -> <a href="./src/telnyx/types/ai_retrieve_sandbox_gpu_types_response.py">AIRetrieveSandboxGPUTypesResponse</a></code>
- <code title="post /ai/summarize">client.ai.<a href="./src/telnyx/resources/ai/ai.py">summarize</a>(\*\*<a href="src/telnyx/types/ai_summarize_params.py">params</a>) -> <a href="./src/telnyx/types/ai_summarize_response.py">AISummarizeResponse</a></code>

## Assistants

Types:

```python
from telnyx.types.ai import (
    ArithmeticExpression,
    Assistant,
    AssistantA2AAgent,
    AssistantIntegration,
    AssistantMcpServer,
    AssistantTool,
    AssistantsList,
    AudioVisualizerConfig,
    AuthenticationMethod,
    AvatarSettingsRequest,
    BooleanOpExpression,
    ComparisonExpression,
    ConversationFlow,
    ConversationFlowReq,
    DelegationSettings,
    EnabledFeatures,
    Expression,
    ExternalLlm,
    ExternalLlmReq,
    FallbackConfig,
    FallbackConfigReq,
    FlowEdge,
    FlowNode,
    FlowNodeReq,
    HangupTool,
    HangupToolParams,
    ImportMetadata,
    InferenceEmbedding,
    InferenceEmbeddingInterruptionSettings,
    InferenceEmbeddingVoiceSettings,
    InferenceEmbeddingWebhookToolParams,
    InsightSettings,
    MessagingSettings,
    NodePosition,
    Observability,
    ObservabilityReq,
    ObservabilityStatus,
    PostConversationSettings,
    PostConversationSettingsReq,
    PrivacySettings,
    PromptSyncStatus,
    RetrievalTool,
    SpeakNode,
    SpeakNodeReq,
    StartSpeakingPlan,
    TelephonySettings,
    TelnyxAvatarSettings,
    ToolNode,
    ToolNodeReq,
    TranscriptionChallenger,
    TranscriptionEndpointingPlan,
    TranscriptionFallbackModel,
    TranscriptionSettings,
    TranscriptionSettingsConfig,
    TransferTool,
    VoiceSettings,
    WebhookTool,
    WebsocketSettings,
    WidgetSettings,
    AssistantDeleteResponse,
    AssistantChatResponse,
    AssistantGetTexmlResponse,
    AssistantSendSMSResponse,
    AssistantWhatsappResponse,
)
```

Methods:

- <code title="post /ai/assistants">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">create</a>(\*\*<a href="src/telnyx/types/ai/assistant_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/inference_embedding.py">InferenceEmbedding</a></code>
- <code title="get /ai/assistants/{assistant_id}">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">retrieve</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistant_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/ai/inference_embedding.py">InferenceEmbedding</a></code>
- <code title="post /ai/assistants/{assistant_id}">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">update</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistant_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/inference_embedding.py">InferenceEmbedding</a></code>
- <code title="get /ai/assistants">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">list</a>() -> <a href="./src/telnyx/types/ai/assistants_list.py">AssistantsList</a></code>
- <code title="delete /ai/assistants/{assistant_id}">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">delete</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistant_delete_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistant_delete_response.py">AssistantDeleteResponse</a></code>
- <code title="post /ai/assistants/{assistant_id}/chat">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">chat</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistant_chat_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistant_chat_response.py">AssistantChatResponse</a></code>
- <code title="post /ai/assistants/{assistant_id}/clone">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">clone</a>(assistant_id) -> <a href="./src/telnyx/types/ai/inference_embedding.py">InferenceEmbedding</a></code>
- <code title="get /ai/assistants/{assistant_id}/texml">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">get_texml</a>(assistant_id) -> str</code>
- <code title="post /ai/assistants/import">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">imports</a>(\*\*<a href="src/telnyx/types/ai/assistant_imports_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants_list.py">AssistantsList</a></code>
- <code title="post /ai/assistants/{assistant_id}/restore">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">restore</a>(assistant_id) -> <a href="./src/telnyx/types/ai/inference_embedding.py">InferenceEmbedding</a></code>
- <code title="post /ai/assistants/{assistant_id}/chat/sms">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">send_sms</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistant_send_sms_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistant_send_sms_response.py">AssistantSendSMSResponse</a></code>
- <code title="post /ai/assistants/{assistant_id}/chat/whatsapp">client.ai.assistants.<a href="./src/telnyx/resources/ai/assistants/assistants.py">whatsapp</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistant_whatsapp_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistant_whatsapp_response.py">AssistantWhatsappResponse</a></code>

### Tests

Types:

```python
from telnyx.types.ai.assistants import AssistantTest, TelnyxConversationChannel
```

Methods:

- <code title="post /ai/assistants/tests">client.ai.assistants.tests.<a href="./src/telnyx/resources/ai/assistants/tests/tests.py">create</a>(\*\*<a href="src/telnyx/types/ai/assistants/test_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/assistant_test.py">AssistantTest</a></code>
- <code title="get /ai/assistants/tests/{test_id}">client.ai.assistants.tests.<a href="./src/telnyx/resources/ai/assistants/tests/tests.py">retrieve</a>(test_id) -> <a href="./src/telnyx/types/ai/assistants/assistant_test.py">AssistantTest</a></code>
- <code title="put /ai/assistants/tests/{test_id}">client.ai.assistants.tests.<a href="./src/telnyx/resources/ai/assistants/tests/tests.py">update</a>(test_id, \*\*<a href="src/telnyx/types/ai/assistants/test_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/assistant_test.py">AssistantTest</a></code>
- <code title="get /ai/assistants/tests">client.ai.assistants.tests.<a href="./src/telnyx/resources/ai/assistants/tests/tests.py">list</a>(\*\*<a href="src/telnyx/types/ai/assistants/test_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/assistant_test.py">SyncDefaultFlatPagination[AssistantTest]</a></code>
- <code title="delete /ai/assistants/tests/{test_id}">client.ai.assistants.tests.<a href="./src/telnyx/resources/ai/assistants/tests/tests.py">delete</a>(test_id) -> None</code>

#### TestSuites

Types:

```python
from telnyx.types.ai.assistants.tests import TestSuiteListResponse
```

Methods:

- <code title="get /ai/assistants/tests/test-suites">client.ai.assistants.tests.test_suites.<a href="./src/telnyx/resources/ai/assistants/tests/test_suites/test_suites.py">list</a>() -> <a href="./src/telnyx/types/ai/assistants/tests/test_suite_list_response.py">TestSuiteListResponse</a></code>

##### Runs

Types:

```python
from telnyx.types.ai.assistants.tests.test_suites import (
    Meta,
    PaginatedTestRunList,
    RunTriggerResponse,
)
```

Methods:

- <code title="get /ai/assistants/tests/test-suites/{suite_name}/runs">client.ai.assistants.tests.test_suites.runs.<a href="./src/telnyx/resources/ai/assistants/tests/test_suites/runs.py">list</a>(suite_name, \*\*<a href="src/telnyx/types/ai/assistants/tests/test_suites/run_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/tests/test_run_response.py">SyncDefaultFlatPagination[TestRunResponse]</a></code>
- <code title="post /ai/assistants/tests/test-suites/{suite_name}/runs">client.ai.assistants.tests.test_suites.runs.<a href="./src/telnyx/resources/ai/assistants/tests/test_suites/runs.py">trigger</a>(suite_name, \*\*<a href="src/telnyx/types/ai/assistants/tests/test_suites/run_trigger_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/tests/test_suites/run_trigger_response.py">RunTriggerResponse</a></code>

#### Runs

Types:

```python
from telnyx.types.ai.assistants.tests import TestRunDetailResult, TestRunResponse, TestStatus
```

Methods:

- <code title="get /ai/assistants/tests/{test_id}/runs/{run_id}">client.ai.assistants.tests.runs.<a href="./src/telnyx/resources/ai/assistants/tests/runs.py">retrieve</a>(run_id, \*, test_id) -> <a href="./src/telnyx/types/ai/assistants/tests/test_run_response.py">TestRunResponse</a></code>
- <code title="get /ai/assistants/tests/{test_id}/runs">client.ai.assistants.tests.runs.<a href="./src/telnyx/resources/ai/assistants/tests/runs.py">list</a>(test_id, \*\*<a href="src/telnyx/types/ai/assistants/tests/run_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/tests/test_run_response.py">SyncDefaultFlatPagination[TestRunResponse]</a></code>
- <code title="post /ai/assistants/tests/{test_id}/runs">client.ai.assistants.tests.runs.<a href="./src/telnyx/resources/ai/assistants/tests/runs.py">trigger</a>(test_id, \*\*<a href="src/telnyx/types/ai/assistants/tests/run_trigger_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/tests/test_run_response.py">TestRunResponse</a></code>

### CanaryDeploys

Types:

```python
from telnyx.types.ai.assistants import (
    CanaryDeploy,
    CanaryDeployResponse,
    Clause,
    RolloutSlot,
    RuleInput,
    RuleOutput,
    Serve,
)
```

Methods:

- <code title="post /ai/assistants/{assistant_id}/canary-deploys">client.ai.assistants.canary_deploys.<a href="./src/telnyx/resources/ai/assistants/canary_deploys.py">create</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistants/canary_deploy_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/canary_deploy_response.py">CanaryDeployResponse</a></code>
- <code title="get /ai/assistants/{assistant_id}/canary-deploys">client.ai.assistants.canary_deploys.<a href="./src/telnyx/resources/ai/assistants/canary_deploys.py">retrieve</a>(assistant_id) -> <a href="./src/telnyx/types/ai/assistants/canary_deploy_response.py">CanaryDeployResponse</a></code>
- <code title="put /ai/assistants/{assistant_id}/canary-deploys">client.ai.assistants.canary_deploys.<a href="./src/telnyx/resources/ai/assistants/canary_deploys.py">update</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistants/canary_deploy_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/canary_deploy_response.py">CanaryDeployResponse</a></code>
- <code title="delete /ai/assistants/{assistant_id}/canary-deploys">client.ai.assistants.canary_deploys.<a href="./src/telnyx/resources/ai/assistants/canary_deploys.py">delete</a>(assistant_id) -> None</code>

### ScheduledEvents

Types:

```python
from telnyx.types.ai.assistants import (
    ConversationChannelType,
    EventStatus,
    ScheduledCallSettings,
    ScheduledEventResponse,
    ScheduledPhoneCallEventResponse,
    ScheduledSMSEventResponse,
    SipRegion,
    ScheduledEventListResponse,
)
```

Methods:

- <code title="post /ai/assistants/{assistant_id}/scheduled_events">client.ai.assistants.scheduled_events.<a href="./src/telnyx/resources/ai/assistants/scheduled_events.py">create</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistants/scheduled_event_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/scheduled_event_response.py">ScheduledEventResponse</a></code>
- <code title="get /ai/assistants/{assistant_id}/scheduled_events/{event_id}">client.ai.assistants.scheduled_events.<a href="./src/telnyx/resources/ai/assistants/scheduled_events.py">retrieve</a>(event_id, \*, assistant_id) -> <a href="./src/telnyx/types/ai/assistants/scheduled_event_response.py">ScheduledEventResponse</a></code>
- <code title="get /ai/assistants/{assistant_id}/scheduled_events">client.ai.assistants.scheduled_events.<a href="./src/telnyx/resources/ai/assistants/scheduled_events.py">list</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistants/scheduled_event_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/scheduled_event_list_response.py">SyncDefaultFlatPagination[ScheduledEventListResponse]</a></code>
- <code title="delete /ai/assistants/{assistant_id}/scheduled_events/{event_id}">client.ai.assistants.scheduled_events.<a href="./src/telnyx/resources/ai/assistants/scheduled_events.py">delete</a>(event_id, \*, assistant_id) -> None</code>

### Tools

Types:

```python
from telnyx.types.ai.assistants import ToolTestResponse
```

Methods:

- <code title="put /ai/assistants/{assistant_id}/tools/{tool_id}">client.ai.assistants.tools.<a href="./src/telnyx/resources/ai/assistants/tools.py">add</a>(tool_id, \*, assistant_id) -> object</code>
- <code title="delete /ai/assistants/{assistant_id}/tools/{tool_id}">client.ai.assistants.tools.<a href="./src/telnyx/resources/ai/assistants/tools.py">remove</a>(tool_id, \*, assistant_id) -> object</code>
- <code title="post /ai/assistants/{assistant_id}/tools/{tool_id}/test">client.ai.assistants.tools.<a href="./src/telnyx/resources/ai/assistants/tools.py">test</a>(tool_id, \*, assistant_id, \*\*<a href="src/telnyx/types/ai/assistants/tool_test_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/tool_test_response.py">ToolTestResponse</a></code>

### Versions

Types:

```python
from telnyx.types.ai.assistants import UpdateAssistant
```

Methods:

- <code title="get /ai/assistants/{assistant_id}/versions/{version_id}">client.ai.assistants.versions.<a href="./src/telnyx/resources/ai/assistants/versions.py">retrieve</a>(version_id, \*, assistant_id, \*\*<a href="src/telnyx/types/ai/assistants/version_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/ai/inference_embedding.py">InferenceEmbedding</a></code>
- <code title="post /ai/assistants/{assistant_id}/versions/{version_id}">client.ai.assistants.versions.<a href="./src/telnyx/resources/ai/assistants/versions.py">update</a>(version_id, \*, assistant_id, \*\*<a href="src/telnyx/types/ai/assistants/version_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/inference_embedding.py">InferenceEmbedding</a></code>
- <code title="get /ai/assistants/{assistant_id}/versions">client.ai.assistants.versions.<a href="./src/telnyx/resources/ai/assistants/versions.py">list</a>(assistant_id) -> <a href="./src/telnyx/types/ai/assistants_list.py">AssistantsList</a></code>
- <code title="delete /ai/assistants/{assistant_id}/versions/{version_id}">client.ai.assistants.versions.<a href="./src/telnyx/resources/ai/assistants/versions.py">delete</a>(version_id, \*, assistant_id) -> None</code>
- <code title="post /ai/assistants/{assistant_id}/versions/{version_id}/promote">client.ai.assistants.versions.<a href="./src/telnyx/resources/ai/assistants/versions.py">promote</a>(version_id, \*, assistant_id) -> <a href="./src/telnyx/types/ai/inference_embedding.py">InferenceEmbedding</a></code>

### Tags

Types:

```python
from telnyx.types.ai.assistants import TagsResponse
```

Methods:

- <code title="get /ai/assistants/tags">client.ai.assistants.tags.<a href="./src/telnyx/resources/ai/assistants/tags.py">list</a>() -> <a href="./src/telnyx/types/ai/assistants/tags_response.py">TagsResponse</a></code>
- <code title="post /ai/assistants/{assistant_id}/tags">client.ai.assistants.tags.<a href="./src/telnyx/resources/ai/assistants/tags.py">add</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistants/tag_add_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/tags_response.py">TagsResponse</a></code>
- <code title="delete /ai/assistants/{assistant_id}/tags/{tag}">client.ai.assistants.tags.<a href="./src/telnyx/resources/ai/assistants/tags.py">remove</a>(tag, \*, assistant_id) -> <a href="./src/telnyx/types/ai/assistants/tags_response.py">TagsResponse</a></code>

### Instructions

Types:

```python
from telnyx.types.ai.assistants import InstructionEnhanceResponse
```

Methods:

- <code title="post /ai/assistants/{assistant_id}/instructions/enhance">client.ai.assistants.instructions.<a href="./src/telnyx/resources/ai/assistants/instructions.py">enhance</a>(assistant_id, \*\*<a href="src/telnyx/types/ai/assistants/instruction_enhance_params.py">params</a>) -> str</code>

### Deleted

Types:

```python
from telnyx.types.ai.assistants import DeletedAssistant, InferenceEmbeddingMeta
```

Methods:

- <code title="get /ai/assistants/deleted">client.ai.assistants.deleted.<a href="./src/telnyx/resources/ai/assistants/deleted.py">list</a>(\*\*<a href="src/telnyx/types/ai/assistants/deleted_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/assistants/deleted_assistant.py">SyncDefaultFlatPagination[DeletedAssistant]</a></code>
- <code title="get /ai/assistants/{assistant_id}/deleted">client.ai.assistants.deleted.<a href="./src/telnyx/resources/ai/assistants/deleted.py">get</a>(assistant_id) -> <a href="./src/telnyx/types/ai/assistants/deleted_assistant.py">DeletedAssistant</a></code>

## Audio

Types:

```python
from telnyx.types.ai import AudioTranscriptionResponseWord, AudioTranscribeResponse
```

Methods:

- <code title="post /ai/audio/transcriptions">client.ai.audio.<a href="./src/telnyx/resources/ai/audio.py">transcribe</a>(\*\*<a href="src/telnyx/types/ai/audio_transcribe_params.py">params</a>) -> <a href="./src/telnyx/types/ai/audio_transcribe_response.py">AudioTranscribeResponse</a></code>

## Chat

Types:

```python
from telnyx.types.ai import BucketIDs, ChatCompletionRequest
```

## Clusters

Types:

```python
from telnyx.types.ai import (
    RecursiveCluster,
    ClusterRetrieveResponse,
    ClusterListResponse,
    ClusterComputeResponse,
)
```

Methods:

- <code title="get /ai/clusters/{task_id}">client.ai.clusters.<a href="./src/telnyx/resources/ai/clusters.py">retrieve</a>(task_id, \*\*<a href="src/telnyx/types/ai/cluster_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/ai/cluster_retrieve_response.py">ClusterRetrieveResponse</a></code>
- <code title="get /ai/clusters">client.ai.clusters.<a href="./src/telnyx/resources/ai/clusters.py">list</a>(\*\*<a href="src/telnyx/types/ai/cluster_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/cluster_list_response.py">SyncDefaultFlatPagination[ClusterListResponse]</a></code>
- <code title="delete /ai/clusters/{task_id}">client.ai.clusters.<a href="./src/telnyx/resources/ai/clusters.py">delete</a>(task_id) -> None</code>
- <code title="post /ai/clusters">client.ai.clusters.<a href="./src/telnyx/resources/ai/clusters.py">compute</a>(\*\*<a href="src/telnyx/types/ai/cluster_compute_params.py">params</a>) -> <a href="./src/telnyx/types/ai/cluster_compute_response.py">ClusterComputeResponse</a></code>
- <code title="get /ai/clusters/{task_id}/graph">client.ai.clusters.<a href="./src/telnyx/resources/ai/clusters.py">fetch_graph</a>(task_id, \*\*<a href="src/telnyx/types/ai/cluster_fetch_graph_params.py">params</a>) -> BinaryAPIResponse</code>

## Collections

Types:

```python
from telnyx.types.ai import Collection, CollectionEnvelope
```

Methods:

- <code title="post /ai/collections">client.ai.collections.<a href="./src/telnyx/resources/ai/collections/collections.py">create</a>(\*\*<a href="src/telnyx/types/ai/collection_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/collection_envelope.py">CollectionEnvelope</a></code>
- <code title="get /ai/collections/slug/{slug}">client.ai.collections.<a href="./src/telnyx/resources/ai/collections/collections.py">retrieve</a>(slug) -> <a href="./src/telnyx/types/ai/collection_envelope.py">CollectionEnvelope</a></code>
- <code title="patch /ai/collections/{uuid}">client.ai.collections.<a href="./src/telnyx/resources/ai/collections/collections.py">update</a>(uuid, \*\*<a href="src/telnyx/types/ai/collection_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/collection_envelope.py">CollectionEnvelope</a></code>
- <code title="get /ai/collections">client.ai.collections.<a href="./src/telnyx/resources/ai/collections/collections.py">list</a>(\*\*<a href="src/telnyx/types/ai/collection_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/collection.py">SyncDefaultFlatPagination[Collection]</a></code>
- <code title="delete /ai/collections/{uuid}">client.ai.collections.<a href="./src/telnyx/resources/ai/collections/collections.py">delete</a>(uuid) -> None</code>
- <code title="get /ai/collections/{uuid}">client.ai.collections.<a href="./src/telnyx/resources/ai/collections/collections.py">retrieve_by_id</a>(uuid) -> <a href="./src/telnyx/types/ai/collection_envelope.py">CollectionEnvelope</a></code>

### Settings

Types:

```python
from telnyx.types.ai.collections import (
    RetrievalSettings,
    RetrievalSettingsWrapper,
    SettingsEnvelope,
    SettingsRequest,
)
```

Methods:

- <code title="put /ai/collections/{uuid}/settings">client.ai.collections.settings.<a href="./src/telnyx/resources/ai/collections/settings.py">create</a>(uuid, \*\*<a href="src/telnyx/types/ai/collections/setting_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/collections/settings_envelope.py">SettingsEnvelope</a></code>
- <code title="get /ai/collections/{uuid}/settings">client.ai.collections.settings.<a href="./src/telnyx/resources/ai/collections/settings.py">list</a>(uuid) -> <a href="./src/telnyx/types/ai/collections/settings_envelope.py">SettingsEnvelope</a></code>
- <code title="patch /ai/collections/{uuid}/settings">client.ai.collections.settings.<a href="./src/telnyx/resources/ai/collections/settings.py">patch_all</a>(uuid, \*\*<a href="src/telnyx/types/ai/collections/setting_patch_all_params.py">params</a>) -> <a href="./src/telnyx/types/ai/collections/settings_envelope.py">SettingsEnvelope</a></code>

### Sources

Types:

```python
from telnyx.types.ai.collections import (
    CollectionsSource,
    Source,
    SourceRequest,
    SourceType,
    SourceCreateResponse,
    SourceListResponse,
    SourceReplaceResponse,
)
```

Methods:

- <code title="post /ai/collections/{uuid}/sources">client.ai.collections.sources.<a href="./src/telnyx/resources/ai/collections/sources.py">create</a>(uuid, \*\*<a href="src/telnyx/types/ai/collections/source_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/collections/source_create_response.py">SourceCreateResponse</a></code>
- <code title="get /ai/collections/{uuid}/sources">client.ai.collections.sources.<a href="./src/telnyx/resources/ai/collections/sources.py">list</a>(uuid) -> <a href="./src/telnyx/types/ai/collections/source_list_response.py">SourceListResponse</a></code>
- <code title="delete /ai/collections/{uuid}/sources/{sourceId}">client.ai.collections.sources.<a href="./src/telnyx/resources/ai/collections/sources.py">delete</a>(source_id, \*, uuid) -> None</code>
- <code title="put /ai/collections/{uuid}/sources">client.ai.collections.sources.<a href="./src/telnyx/resources/ai/collections/sources.py">replace</a>(uuid, \*\*<a href="src/telnyx/types/ai/collections/source_replace_params.py">params</a>) -> <a href="./src/telnyx/types/ai/collections/source_replace_response.py">SourceReplaceResponse</a></code>

## Conversations

Types:

```python
from telnyx.types.ai import (
    Conversation,
    ConversationRetrieveResponse,
    ConversationUpdateResponse,
    ConversationListResponse,
    ConversationRetrieveConversationsInsightsResponse,
)
```

Methods:

- <code title="post /ai/conversations">client.ai.conversations.<a href="./src/telnyx/resources/ai/conversations/conversations.py">create</a>(\*\*<a href="src/telnyx/types/ai/conversation_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversation.py">Conversation</a></code>
- <code title="get /ai/conversations/{conversation_id}">client.ai.conversations.<a href="./src/telnyx/resources/ai/conversations/conversations.py">retrieve</a>(conversation_id) -> <a href="./src/telnyx/types/ai/conversation_retrieve_response.py">ConversationRetrieveResponse</a></code>
- <code title="put /ai/conversations/{conversation_id}">client.ai.conversations.<a href="./src/telnyx/resources/ai/conversations/conversations.py">update</a>(conversation_id, \*\*<a href="src/telnyx/types/ai/conversation_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversation_update_response.py">ConversationUpdateResponse</a></code>
- <code title="get /ai/conversations">client.ai.conversations.<a href="./src/telnyx/resources/ai/conversations/conversations.py">list</a>(\*\*<a href="src/telnyx/types/ai/conversation_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversation_list_response.py">ConversationListResponse</a></code>
- <code title="delete /ai/conversations/{conversation_id}">client.ai.conversations.<a href="./src/telnyx/resources/ai/conversations/conversations.py">delete</a>(conversation_id) -> None</code>
- <code title="post /ai/conversations/{conversation_id}/message">client.ai.conversations.<a href="./src/telnyx/resources/ai/conversations/conversations.py">add_message</a>(conversation_id, \*\*<a href="src/telnyx/types/ai/conversation_add_message_params.py">params</a>) -> None</code>
- <code title="delete /ai/conversations/{conversation_id}/conversations-insights/{insight_id}">client.ai.conversations.<a href="./src/telnyx/resources/ai/conversations/conversations.py">delete_delete</a>(insight_id, \*, conversation_id) -> None</code>
- <code title="get /ai/conversations/{conversation_id}/conversations-insights">client.ai.conversations.<a href="./src/telnyx/resources/ai/conversations/conversations.py">retrieve_conversations_insights</a>(conversation_id) -> <a href="./src/telnyx/types/ai/conversation_retrieve_conversations_insights_response.py">ConversationRetrieveConversationsInsightsResponse</a></code>

### InsightGroups

Types:

```python
from telnyx.types.ai.conversations import InsightTemplateGroup, InsightTemplateGroupDetail
```

Methods:

- <code title="get /ai/conversations/insight-groups/{group_id}">client.ai.conversations.insight_groups.<a href="./src/telnyx/resources/ai/conversations/insight_groups/insight_groups.py">retrieve</a>(group_id) -> <a href="./src/telnyx/types/ai/conversations/insight_template_group_detail.py">InsightTemplateGroupDetail</a></code>
- <code title="put /ai/conversations/insight-groups/{group_id}">client.ai.conversations.insight_groups.<a href="./src/telnyx/resources/ai/conversations/insight_groups/insight_groups.py">update</a>(group_id, \*\*<a href="src/telnyx/types/ai/conversations/insight_group_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversations/insight_template_group_detail.py">InsightTemplateGroupDetail</a></code>
- <code title="delete /ai/conversations/insight-groups/{group_id}">client.ai.conversations.insight_groups.<a href="./src/telnyx/resources/ai/conversations/insight_groups/insight_groups.py">delete</a>(group_id) -> None</code>
- <code title="post /ai/conversations/insight-groups">client.ai.conversations.insight_groups.<a href="./src/telnyx/resources/ai/conversations/insight_groups/insight_groups.py">insight_groups</a>(\*\*<a href="src/telnyx/types/ai/conversations/insight_group_insight_groups_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversations/insight_template_group_detail.py">InsightTemplateGroupDetail</a></code>
- <code title="get /ai/conversations/insight-groups">client.ai.conversations.insight_groups.<a href="./src/telnyx/resources/ai/conversations/insight_groups/insight_groups.py">retrieve_insight_groups</a>(\*\*<a href="src/telnyx/types/ai/conversations/insight_group_retrieve_insight_groups_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversations/insight_template_group.py">SyncDefaultFlatPagination[InsightTemplateGroup]</a></code>

#### Insights

Methods:

- <code title="post /ai/conversations/insight-groups/{group_id}/insights/{insight_id}/assign">client.ai.conversations.insight_groups.insights.<a href="./src/telnyx/resources/ai/conversations/insight_groups/insights.py">assign</a>(insight_id, \*, group_id) -> None</code>
- <code title="delete /ai/conversations/insight-groups/{group_id}/insights/{insight_id}/unassign">client.ai.conversations.insight_groups.insights.<a href="./src/telnyx/resources/ai/conversations/insight_groups/insights.py">delete_unassign</a>(insight_id, \*, group_id) -> None</code>

### Insights

Types:

```python
from telnyx.types.ai.conversations import InsightTemplate, InsightTemplateDetail
```

Methods:

- <code title="post /ai/conversations/insights">client.ai.conversations.insights.<a href="./src/telnyx/resources/ai/conversations/insights.py">create</a>(\*\*<a href="src/telnyx/types/ai/conversations/insight_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversations/insight_template_detail.py">InsightTemplateDetail</a></code>
- <code title="get /ai/conversations/insights/{insight_id}">client.ai.conversations.insights.<a href="./src/telnyx/resources/ai/conversations/insights.py">retrieve</a>(insight_id) -> <a href="./src/telnyx/types/ai/conversations/insight_template_detail.py">InsightTemplateDetail</a></code>
- <code title="put /ai/conversations/insights/{insight_id}">client.ai.conversations.insights.<a href="./src/telnyx/resources/ai/conversations/insights.py">update</a>(insight_id, \*\*<a href="src/telnyx/types/ai/conversations/insight_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversations/insight_template_detail.py">InsightTemplateDetail</a></code>
- <code title="get /ai/conversations/insights">client.ai.conversations.insights.<a href="./src/telnyx/resources/ai/conversations/insights.py">list</a>(\*\*<a href="src/telnyx/types/ai/conversations/insight_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversations/insight_template.py">SyncDefaultFlatPagination[InsightTemplate]</a></code>
- <code title="delete /ai/conversations/insights/{insight_id}">client.ai.conversations.insights.<a href="./src/telnyx/resources/ai/conversations/insights.py">delete</a>(insight_id) -> None</code>

### Messages

Types:

```python
from telnyx.types.ai.conversations import MessageListResponse
```

Methods:

- <code title="get /ai/conversations/{conversation_id}/messages">client.ai.conversations.messages.<a href="./src/telnyx/resources/ai/conversations/messages.py">list</a>(conversation_id, \*\*<a href="src/telnyx/types/ai/conversations/message_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversations/message_list_response.py">SyncDefaultFlatPagination[MessageListResponse]</a></code>

### ConversationInsights

Types:

```python
from telnyx.types.ai.conversations import ConversationInsightRetrieveAggregatesResponse
```

Methods:

- <code title="get /ai/conversations/conversation-insights/aggregates">client.ai.conversations.conversation_insights.<a href="./src/telnyx/resources/ai/conversations/conversation_insights.py">retrieve_aggregates</a>(\*\*<a href="src/telnyx/types/ai/conversations/conversation_insight_retrieve_aggregates_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversations/conversation_insight_retrieve_aggregates_response.py">ConversationInsightRetrieveAggregatesResponse</a></code>

### Quality

Types:

```python
from telnyx.types.ai.conversations import ConversationQuality, QualityGetResponse
```

Methods:

- <code title="get /ai/conversations/quality">client.ai.conversations.quality.<a href="./src/telnyx/resources/ai/conversations/quality.py">list</a>(\*\*<a href="src/telnyx/types/ai/conversations/quality_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/conversations/conversation_quality.py">SyncDefaultFlatPagination[ConversationQuality]</a></code>
- <code title="get /ai/conversations/{conversation_id}/quality">client.ai.conversations.quality.<a href="./src/telnyx/resources/ai/conversations/quality.py">get</a>(conversation_id) -> <a href="./src/telnyx/types/ai/conversations/quality_get_response.py">QualityGetResponse</a></code>

## Embeddings

Types:

```python
from telnyx.types.ai import (
    BackgroundTaskStatus,
    EmbeddingResponse,
    EmbeddingRetrieveResponse,
    EmbeddingListResponse,
    EmbeddingSimilaritySearchResponse,
)
```

Methods:

- <code title="post /ai/embeddings">client.ai.embeddings.<a href="./src/telnyx/resources/ai/embeddings/embeddings.py">create</a>(\*\*<a href="src/telnyx/types/ai/embedding_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/embedding_response.py">EmbeddingResponse</a></code>
- <code title="get /ai/embeddings/{task_id}">client.ai.embeddings.<a href="./src/telnyx/resources/ai/embeddings/embeddings.py">retrieve</a>(task_id) -> <a href="./src/telnyx/types/ai/embedding_retrieve_response.py">EmbeddingRetrieveResponse</a></code>
- <code title="get /ai/embeddings">client.ai.embeddings.<a href="./src/telnyx/resources/ai/embeddings/embeddings.py">list</a>(\*\*<a href="src/telnyx/types/ai/embedding_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/embedding_list_response.py">EmbeddingListResponse</a></code>
- <code title="post /ai/embeddings/similarity-search">client.ai.embeddings.<a href="./src/telnyx/resources/ai/embeddings/embeddings.py">similarity_search</a>(\*\*<a href="src/telnyx/types/ai/embedding_similarity_search_params.py">params</a>) -> <a href="./src/telnyx/types/ai/embedding_similarity_search_response.py">EmbeddingSimilaritySearchResponse</a></code>
- <code title="post /ai/embeddings/url">client.ai.embeddings.<a href="./src/telnyx/resources/ai/embeddings/embeddings.py">url</a>(\*\*<a href="src/telnyx/types/ai/embedding_url_params.py">params</a>) -> <a href="./src/telnyx/types/ai/embedding_response.py">EmbeddingResponse</a></code>

### Buckets

Types:

```python
from telnyx.types.ai.embeddings import BucketRetrieveResponse, BucketListResponse
```

Methods:

- <code title="get /ai/embeddings/buckets/{bucket_name}">client.ai.embeddings.buckets.<a href="./src/telnyx/resources/ai/embeddings/buckets.py">retrieve</a>(bucket_name) -> <a href="./src/telnyx/types/ai/embeddings/bucket_retrieve_response.py">BucketRetrieveResponse</a></code>
- <code title="get /ai/embeddings/buckets">client.ai.embeddings.buckets.<a href="./src/telnyx/resources/ai/embeddings/buckets.py">list</a>() -> <a href="./src/telnyx/types/ai/embeddings/bucket_list_response.py">BucketListResponse</a></code>
- <code title="delete /ai/embeddings/buckets/{bucket_name}">client.ai.embeddings.buckets.<a href="./src/telnyx/resources/ai/embeddings/buckets.py">delete</a>(bucket_name) -> None</code>

## Integrations

Types:

```python
from telnyx.types.ai import Integration, IntegrationListResponse
```

Methods:

- <code title="get /ai/integrations/{integration_id}">client.ai.integrations.<a href="./src/telnyx/resources/ai/integrations/integrations.py">retrieve</a>(integration_id) -> <a href="./src/telnyx/types/ai/integration.py">Integration</a></code>
- <code title="get /ai/integrations">client.ai.integrations.<a href="./src/telnyx/resources/ai/integrations/integrations.py">list</a>() -> <a href="./src/telnyx/types/ai/integration_list_response.py">IntegrationListResponse</a></code>

### Connections

Types:

```python
from telnyx.types.ai.integrations import (
    IntegrationConnection,
    ConnectionRetrieveResponse,
    ConnectionListResponse,
)
```

Methods:

- <code title="get /ai/integrations/connections/{user_connection_id}">client.ai.integrations.connections.<a href="./src/telnyx/resources/ai/integrations/connections.py">retrieve</a>(user_connection_id) -> <a href="./src/telnyx/types/ai/integrations/connection_retrieve_response.py">ConnectionRetrieveResponse</a></code>
- <code title="get /ai/integrations/connections">client.ai.integrations.connections.<a href="./src/telnyx/resources/ai/integrations/connections.py">list</a>() -> <a href="./src/telnyx/types/ai/integrations/connection_list_response.py">ConnectionListResponse</a></code>
- <code title="delete /ai/integrations/connections/{user_connection_id}">client.ai.integrations.connections.<a href="./src/telnyx/resources/ai/integrations/connections.py">delete</a>(user_connection_id) -> None</code>

## McpServers

Types:

```python
from telnyx.types.ai import McpServer, McpStoreFieldMapping
```

Methods:

- <code title="post /ai/mcp_servers">client.ai.mcp_servers.<a href="./src/telnyx/resources/ai/mcp_servers.py">create</a>(\*\*<a href="src/telnyx/types/ai/mcp_server_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/mcp_server.py">McpServer</a></code>
- <code title="get /ai/mcp_servers/{mcp_server_id}">client.ai.mcp_servers.<a href="./src/telnyx/resources/ai/mcp_servers.py">retrieve</a>(mcp_server_id) -> <a href="./src/telnyx/types/ai/mcp_server.py">McpServer</a></code>
- <code title="put /ai/mcp_servers/{mcp_server_id}">client.ai.mcp_servers.<a href="./src/telnyx/resources/ai/mcp_servers.py">update</a>(mcp_server_id, \*\*<a href="src/telnyx/types/ai/mcp_server_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/mcp_server.py">McpServer</a></code>
- <code title="get /ai/mcp_servers">client.ai.mcp_servers.<a href="./src/telnyx/resources/ai/mcp_servers.py">list</a>(\*\*<a href="src/telnyx/types/ai/mcp_server_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/mcp_server.py">SyncDefaultFlatPaginationTopLevelArray[McpServer]</a></code>
- <code title="delete /ai/mcp_servers/{mcp_server_id}">client.ai.mcp_servers.<a href="./src/telnyx/resources/ai/mcp_servers.py">delete</a>(mcp_server_id) -> None</code>

## Missions

Types:

```python
from telnyx.types.ai import (
    EventsListResponse,
    ExecutionMode,
    InferenceMissionsMeta,
    MissionData,
    MissionResponse,
)
```

Methods:

- <code title="post /ai/missions">client.ai.missions.<a href="./src/telnyx/resources/ai/missions/missions.py">create</a>(\*\*<a href="src/telnyx/types/ai/mission_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/mission_response.py">MissionResponse</a></code>
- <code title="get /ai/missions/{mission_id}">client.ai.missions.<a href="./src/telnyx/resources/ai/missions/missions.py">retrieve</a>(mission_id) -> <a href="./src/telnyx/types/ai/mission_response.py">MissionResponse</a></code>
- <code title="get /ai/missions">client.ai.missions.<a href="./src/telnyx/resources/ai/missions/missions.py">list</a>(\*\*<a href="src/telnyx/types/ai/mission_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/mission_data.py">SyncDefaultFlatPagination[MissionData]</a></code>
- <code title="post /ai/missions/{mission_id}/clone">client.ai.missions.<a href="./src/telnyx/resources/ai/missions/missions.py">clone_mission</a>(mission_id) -> object</code>
- <code title="delete /ai/missions/{mission_id}">client.ai.missions.<a href="./src/telnyx/resources/ai/missions/missions.py">delete_mission</a>(mission_id) -> None</code>
- <code title="get /ai/missions/events">client.ai.missions.<a href="./src/telnyx/resources/ai/missions/missions.py">list_events</a>(\*\*<a href="src/telnyx/types/ai/mission_list_events_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/runs/event_data.py">SyncDefaultFlatPagination[EventData]</a></code>
- <code title="put /ai/missions/{mission_id}">client.ai.missions.<a href="./src/telnyx/resources/ai/missions/missions.py">update_mission</a>(mission_id, \*\*<a href="src/telnyx/types/ai/mission_update_mission_params.py">params</a>) -> <a href="./src/telnyx/types/ai/mission_response.py">MissionResponse</a></code>

### Runs

Types:

```python
from telnyx.types.ai.missions import (
    MissionRunData,
    MissionRunResponse,
    MissionRunsListResponse,
    RunStatus,
)
```

Methods:

- <code title="post /ai/missions/{mission_id}/runs">client.ai.missions.runs.<a href="./src/telnyx/resources/ai/missions/runs/runs.py">create</a>(mission_id, \*\*<a href="src/telnyx/types/ai/missions/run_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/mission_run_response.py">MissionRunResponse</a></code>
- <code title="get /ai/missions/{mission_id}/runs/{run_id}">client.ai.missions.runs.<a href="./src/telnyx/resources/ai/missions/runs/runs.py">retrieve</a>(run_id, \*, mission_id) -> <a href="./src/telnyx/types/ai/missions/mission_run_response.py">MissionRunResponse</a></code>
- <code title="patch /ai/missions/{mission_id}/runs/{run_id}">client.ai.missions.runs.<a href="./src/telnyx/resources/ai/missions/runs/runs.py">update</a>(run_id, \*, mission_id, \*\*<a href="src/telnyx/types/ai/missions/run_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/mission_run_response.py">MissionRunResponse</a></code>
- <code title="get /ai/missions/{mission_id}/runs">client.ai.missions.runs.<a href="./src/telnyx/resources/ai/missions/runs/runs.py">list</a>(mission_id, \*\*<a href="src/telnyx/types/ai/missions/run_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/mission_run_data.py">SyncDefaultFlatPagination[MissionRunData]</a></code>
- <code title="post /ai/missions/{mission_id}/runs/{run_id}/cancel">client.ai.missions.runs.<a href="./src/telnyx/resources/ai/missions/runs/runs.py">cancel_run</a>(run_id, \*, mission_id) -> <a href="./src/telnyx/types/ai/missions/mission_run_response.py">MissionRunResponse</a></code>
- <code title="get /ai/missions/runs">client.ai.missions.runs.<a href="./src/telnyx/resources/ai/missions/runs/runs.py">list_runs</a>(\*\*<a href="src/telnyx/types/ai/missions/run_list_runs_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/mission_run_data.py">SyncDefaultFlatPagination[MissionRunData]</a></code>
- <code title="post /ai/missions/{mission_id}/runs/{run_id}/pause">client.ai.missions.runs.<a href="./src/telnyx/resources/ai/missions/runs/runs.py">pause_run</a>(run_id, \*, mission_id) -> <a href="./src/telnyx/types/ai/missions/mission_run_response.py">MissionRunResponse</a></code>
- <code title="post /ai/missions/{mission_id}/runs/{run_id}/resume">client.ai.missions.runs.<a href="./src/telnyx/resources/ai/missions/runs/runs.py">resume_run</a>(run_id, \*, mission_id) -> <a href="./src/telnyx/types/ai/missions/mission_run_response.py">MissionRunResponse</a></code>

#### Events

Types:

```python
from telnyx.types.ai.missions.runs import EventData, EventResponse, EventType
```

Methods:

- <code title="get /ai/missions/{mission_id}/runs/{run_id}/events">client.ai.missions.runs.events.<a href="./src/telnyx/resources/ai/missions/runs/events.py">list</a>(run_id, \*, mission_id, \*\*<a href="src/telnyx/types/ai/missions/runs/event_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/runs/event_data.py">SyncDefaultFlatPagination[EventData]</a></code>
- <code title="get /ai/missions/{mission_id}/runs/{run_id}/events/{event_id}">client.ai.missions.runs.events.<a href="./src/telnyx/resources/ai/missions/runs/events.py">get_event_details</a>(event_id, \*, mission_id, run_id) -> <a href="./src/telnyx/types/ai/missions/runs/event_response.py">EventResponse</a></code>
- <code title="post /ai/missions/{mission_id}/runs/{run_id}/events">client.ai.missions.runs.events.<a href="./src/telnyx/resources/ai/missions/runs/events.py">log</a>(run_id, \*, mission_id, \*\*<a href="src/telnyx/types/ai/missions/runs/event_log_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/runs/event_response.py">EventResponse</a></code>

#### Plan

Types:

```python
from telnyx.types.ai.missions.runs import (
    CreatePlanStepRequest,
    PlanStepData,
    PlanStepResponse,
    PlanStepsCreatedResponse,
    StepStatus,
    PlanRetrieveResponse,
)
```

Methods:

- <code title="post /ai/missions/{mission_id}/runs/{run_id}/plan">client.ai.missions.runs.plan.<a href="./src/telnyx/resources/ai/missions/runs/plan.py">create</a>(run_id, \*, mission_id, \*\*<a href="src/telnyx/types/ai/missions/runs/plan_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/runs/plan_steps_created_response.py">PlanStepsCreatedResponse</a></code>
- <code title="get /ai/missions/{mission_id}/runs/{run_id}/plan">client.ai.missions.runs.plan.<a href="./src/telnyx/resources/ai/missions/runs/plan.py">retrieve</a>(run_id, \*, mission_id) -> <a href="./src/telnyx/types/ai/missions/runs/plan_retrieve_response.py">PlanRetrieveResponse</a></code>
- <code title="post /ai/missions/{mission_id}/runs/{run_id}/plan/steps">client.ai.missions.runs.plan.<a href="./src/telnyx/resources/ai/missions/runs/plan.py">add_steps_to_plan</a>(run_id, \*, mission_id, \*\*<a href="src/telnyx/types/ai/missions/runs/plan_add_steps_to_plan_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/runs/plan_steps_created_response.py">PlanStepsCreatedResponse</a></code>
- <code title="get /ai/missions/{mission_id}/runs/{run_id}/plan/steps/{step_id}">client.ai.missions.runs.plan.<a href="./src/telnyx/resources/ai/missions/runs/plan.py">get_step_details</a>(step_id, \*, mission_id, run_id) -> <a href="./src/telnyx/types/ai/missions/runs/plan_step_response.py">PlanStepResponse</a></code>
- <code title="patch /ai/missions/{mission_id}/runs/{run_id}/plan/steps/{step_id}">client.ai.missions.runs.plan.<a href="./src/telnyx/resources/ai/missions/runs/plan.py">update_step</a>(step_id, \*, mission_id, run_id, \*\*<a href="src/telnyx/types/ai/missions/runs/plan_update_step_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/runs/plan_step_response.py">PlanStepResponse</a></code>

#### TelnyxAgents

Types:

```python
from telnyx.types.ai.missions.runs import (
    TelnyxAgentData,
    TelnyxAgentListResponse,
    TelnyxAgentLinkResponse,
)
```

Methods:

- <code title="get /ai/missions/{mission_id}/runs/{run_id}/telnyx-agents">client.ai.missions.runs.telnyx_agents.<a href="./src/telnyx/resources/ai/missions/runs/telnyx_agents.py">list</a>(run_id, \*, mission_id) -> <a href="./src/telnyx/types/ai/missions/runs/telnyx_agent_list_response.py">TelnyxAgentListResponse</a></code>
- <code title="post /ai/missions/{mission_id}/runs/{run_id}/telnyx-agents">client.ai.missions.runs.telnyx_agents.<a href="./src/telnyx/resources/ai/missions/runs/telnyx_agents.py">link</a>(run_id, \*, mission_id, \*\*<a href="src/telnyx/types/ai/missions/runs/telnyx_agent_link_params.py">params</a>) -> <a href="./src/telnyx/types/ai/missions/runs/telnyx_agent_link_response.py">TelnyxAgentLinkResponse</a></code>
- <code title="delete /ai/missions/{mission_id}/runs/{run_id}/telnyx-agents/{telnyx_agent_id}">client.ai.missions.runs.telnyx_agents.<a href="./src/telnyx/resources/ai/missions/runs/telnyx_agents.py">unlink</a>(telnyx_agent_id, \*, mission_id, run_id) -> None</code>

### KnowledgeBases

Methods:

- <code title="post /ai/missions/{mission_id}/knowledge-bases">client.ai.missions.knowledge_bases.<a href="./src/telnyx/resources/ai/missions/knowledge_bases.py">create_knowledge_base</a>(mission_id) -> object</code>
- <code title="delete /ai/missions/{mission_id}/knowledge-bases/{knowledge_base_id}">client.ai.missions.knowledge_bases.<a href="./src/telnyx/resources/ai/missions/knowledge_bases.py">delete_knowledge_base</a>(knowledge_base_id, \*, mission_id) -> None</code>
- <code title="get /ai/missions/{mission_id}/knowledge-bases/{knowledge_base_id}">client.ai.missions.knowledge_bases.<a href="./src/telnyx/resources/ai/missions/knowledge_bases.py">get_knowledge_base</a>(knowledge_base_id, \*, mission_id) -> object</code>
- <code title="get /ai/missions/{mission_id}/knowledge-bases">client.ai.missions.knowledge_bases.<a href="./src/telnyx/resources/ai/missions/knowledge_bases.py">list_knowledge_bases</a>(mission_id) -> object</code>
- <code title="put /ai/missions/{mission_id}/knowledge-bases/{knowledge_base_id}">client.ai.missions.knowledge_bases.<a href="./src/telnyx/resources/ai/missions/knowledge_bases.py">update_knowledge_base</a>(knowledge_base_id, \*, mission_id) -> object</code>

### McpServers

Methods:

- <code title="post /ai/missions/{mission_id}/mcp-servers">client.ai.missions.mcp_servers.<a href="./src/telnyx/resources/ai/missions/mcp_servers.py">create_mcp_server</a>(mission_id) -> object</code>
- <code title="delete /ai/missions/{mission_id}/mcp-servers/{mcp_server_id}">client.ai.missions.mcp_servers.<a href="./src/telnyx/resources/ai/missions/mcp_servers.py">delete_mcp_server</a>(mcp_server_id, \*, mission_id) -> None</code>
- <code title="get /ai/missions/{mission_id}/mcp-servers/{mcp_server_id}">client.ai.missions.mcp_servers.<a href="./src/telnyx/resources/ai/missions/mcp_servers.py">get_mcp_server</a>(mcp_server_id, \*, mission_id) -> object</code>
- <code title="get /ai/missions/{mission_id}/mcp-servers">client.ai.missions.mcp_servers.<a href="./src/telnyx/resources/ai/missions/mcp_servers.py">list_mcp_servers</a>(mission_id) -> object</code>
- <code title="put /ai/missions/{mission_id}/mcp-servers/{mcp_server_id}">client.ai.missions.mcp_servers.<a href="./src/telnyx/resources/ai/missions/mcp_servers.py">update_mcp_server</a>(mcp_server_id, \*, mission_id) -> object</code>

### Tools

Methods:

- <code title="post /ai/missions/{mission_id}/tools">client.ai.missions.tools.<a href="./src/telnyx/resources/ai/missions/tools.py">create_tool</a>(mission_id) -> object</code>
- <code title="delete /ai/missions/{mission_id}/tools/{tool_id}">client.ai.missions.tools.<a href="./src/telnyx/resources/ai/missions/tools.py">delete_tool</a>(tool_id, \*, mission_id) -> None</code>
- <code title="get /ai/missions/{mission_id}/tools/{tool_id}">client.ai.missions.tools.<a href="./src/telnyx/resources/ai/missions/tools.py">get_tool</a>(tool_id, \*, mission_id) -> object</code>
- <code title="get /ai/missions/{mission_id}/tools">client.ai.missions.tools.<a href="./src/telnyx/resources/ai/missions/tools.py">list_tools</a>(mission_id) -> object</code>
- <code title="put /ai/missions/{mission_id}/tools/{tool_id}">client.ai.missions.tools.<a href="./src/telnyx/resources/ai/missions/tools.py">update_tool</a>(tool_id, \*, mission_id) -> object</code>

## OpenAI

Types:

```python
from telnyx.types.ai import OpenAICreateResponseResponse
```

Methods:

- <code title="post /ai/openai/responses">client.ai.openai.<a href="./src/telnyx/resources/ai/openai/openai.py">create_response</a>(\*\*<a href="src/telnyx/types/ai/openai_create_response_params.py">params</a>) -> <a href="./src/telnyx/types/ai/openai_create_response_response.py">OpenAICreateResponseResponse</a></code>
- <code title="get /ai/openai/models">client.ai.openai.<a href="./src/telnyx/resources/ai/openai/openai.py">list_models</a>() -> <a href="./src/telnyx/types/models_response.py">ModelsResponse</a></code>

### Embeddings

Types:

```python
from telnyx.types.ai.openai import (
    EmbeddingCreateEmbeddingsResponse,
    EmbeddingListEmbeddingModelsResponse,
)
```

Methods:

- <code title="post /ai/openai/embeddings">client.ai.openai.embeddings.<a href="./src/telnyx/resources/ai/openai/embeddings.py">create_embeddings</a>(\*\*<a href="src/telnyx/types/ai/openai/embedding_create_embeddings_params.py">params</a>) -> <a href="./src/telnyx/types/ai/openai/embedding_create_embeddings_response.py">EmbeddingCreateEmbeddingsResponse</a></code>
- <code title="get /ai/openai/embeddings/models">client.ai.openai.embeddings.<a href="./src/telnyx/resources/ai/openai/embeddings.py">list_embedding_models</a>() -> <a href="./src/telnyx/types/ai/openai/embedding_list_embedding_models_response.py">EmbeddingListEmbeddingModelsResponse</a></code>

### Chat

Types:

```python
from telnyx.types.ai.openai import FunctionDefinition, ChatCreateCompletionResponse
```

Methods:

- <code title="post /ai/openai/chat/completions">client.ai.openai.chat.<a href="./src/telnyx/resources/ai/openai/chat.py">create_completion</a>(\*\*<a href="src/telnyx/types/ai/openai/chat_create_completion_params.py">params</a>) -> <a href="./src/telnyx/types/ai/openai/chat_create_completion_response.py">ChatCreateCompletionResponse</a></code>

## Tools

Types:

```python
from telnyx.types.ai import (
    PayToolParams,
    SharedToolResponse,
    UpdateDynamicVariablesToolParams,
    VisionToolParams,
)
```

Methods:

- <code title="post /ai/tools">client.ai.tools.<a href="./src/telnyx/resources/ai/tools.py">create</a>(\*\*<a href="src/telnyx/types/ai/tool_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/shared_tool_response.py">SharedToolResponse</a></code>
- <code title="get /ai/tools/{tool_id}">client.ai.tools.<a href="./src/telnyx/resources/ai/tools.py">retrieve</a>(tool_id) -> <a href="./src/telnyx/types/ai/shared_tool_response.py">SharedToolResponse</a></code>
- <code title="patch /ai/tools/{tool_id}">client.ai.tools.<a href="./src/telnyx/resources/ai/tools.py">update</a>(tool_id, \*\*<a href="src/telnyx/types/ai/tool_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/shared_tool_response.py">SharedToolResponse</a></code>
- <code title="get /ai/tools">client.ai.tools.<a href="./src/telnyx/resources/ai/tools.py">list</a>(\*\*<a href="src/telnyx/types/ai/tool_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/shared_tool_response.py">SyncDefaultFlatPagination[SharedToolResponse]</a></code>
- <code title="delete /ai/tools/{tool_id}">client.ai.tools.<a href="./src/telnyx/resources/ai/tools.py">delete</a>(tool_id) -> None</code>

## Anthropic

### V1

Types:

```python
from telnyx.types.ai.anthropic import V1MessagesResponse
```

Methods:

- <code title="post /ai/anthropic/v1/messages">client.ai.anthropic.v1.<a href="./src/telnyx/resources/ai/anthropic/v1.py">messages</a>(\*\*<a href="src/telnyx/types/ai/anthropic/v1_messages_params.py">params</a>) -> <a href="./src/telnyx/types/ai/anthropic/v1_messages_response.py">V1MessagesResponse</a></code>

## Knowledge

### Collections

Types:

```python
from telnyx.types.ai.knowledge import CollectionRetrieveDocumentsResponse
```

Methods:

- <code title="get /ai/knowledge/collections/{slug}/documents">client.ai.knowledge.collections.<a href="./src/telnyx/resources/ai/knowledge/collections.py">retrieve_documents</a>(slug, \*\*<a href="src/telnyx/types/ai/knowledge/collection_retrieve_documents_params.py">params</a>) -> <a href="./src/telnyx/types/ai/knowledge/collection_retrieve_documents_response.py">CollectionRetrieveDocumentsResponse</a></code>

## Typesafe

### V1

Types:

```python
from telnyx.types.ai.typesafe import V1SystemoneResponse
```

Methods:

- <code title="post /ai/typesafe/v1/systemone">client.ai.typesafe.v1.<a href="./src/telnyx/resources/ai/typesafe/v1.py">systemone</a>(\*\*<a href="src/telnyx/types/ai/typesafe/v1_systemone_params.py">params</a>) -> <a href="./src/telnyx/types/ai/typesafe/v1_systemone_response.py">V1SystemoneResponse</a></code>

## Memory

### Namespaces

Types:

```python
from telnyx.types.ai.memory import (
    Namespace,
    NamespaceCreateResponse,
    NamespaceRetrieveResponse,
    NamespaceListResponse,
)
```

Methods:

- <code title="post /ai/memory/namespaces">client.ai.memory.namespaces.<a href="./src/telnyx/resources/ai/memory/namespaces/namespaces.py">create</a>(\*\*<a href="src/telnyx/types/ai/memory/namespace_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/memory/namespace_create_response.py">NamespaceCreateResponse</a></code>
- <code title="get /ai/memory/namespaces/{namespace}/operations/{operation_id}">client.ai.memory.namespaces.<a href="./src/telnyx/resources/ai/memory/namespaces/namespaces.py">retrieve</a>(operation_id, \*, namespace) -> <a href="./src/telnyx/types/ai/memory/namespace_retrieve_response.py">NamespaceRetrieveResponse</a></code>
- <code title="get /ai/memory/namespaces">client.ai.memory.namespaces.<a href="./src/telnyx/resources/ai/memory/namespaces/namespaces.py">list</a>() -> <a href="./src/telnyx/types/ai/memory/namespace_list_response.py">NamespaceListResponse</a></code>
- <code title="delete /ai/memory/namespaces/{namespace}">client.ai.memory.namespaces.<a href="./src/telnyx/resources/ai/memory/namespaces/namespaces.py">delete</a>(namespace) -> None</code>

#### Profiles

Types:

```python
from telnyx.types.ai.memory.namespaces import (
    AgentMemoryPageMeta,
    PageMeta,
    ProfileListResponse,
    ProfileDeleteResponse,
    ProfileIngestResponse,
    ProfileRecallResponse,
    ProfileRememberResponse,
    ProfileRetrieveSummaryResponse,
)
```

Methods:

- <code title="get /ai/memory/namespaces/{namespace}/profiles">client.ai.memory.namespaces.profiles.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/profiles.py">list</a>(namespace, \*\*<a href="src/telnyx/types/ai/memory/namespaces/profile_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/memory/namespaces/profile_list_response.py">SyncDefaultFlatPagination[ProfileListResponse]</a></code>
- <code title="delete /ai/memory/namespaces/{namespace}/profiles/{profile_id}">client.ai.memory.namespaces.profiles.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/profiles.py">delete</a>(profile_id, \*, namespace) -> <a href="./src/telnyx/types/ai/memory/namespaces/profile_delete_response.py">ProfileDeleteResponse</a></code>
- <code title="post /ai/memory/namespaces/{namespace}/profiles/{profile_id}/ingest">client.ai.memory.namespaces.profiles.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/profiles.py">ingest</a>(profile_id, \*, namespace, \*\*<a href="src/telnyx/types/ai/memory/namespaces/profile_ingest_params.py">params</a>) -> <a href="./src/telnyx/types/ai/memory/namespaces/profile_ingest_response.py">ProfileIngestResponse</a></code>
- <code title="post /ai/memory/namespaces/{namespace}/profiles/{profile_id}/recall">client.ai.memory.namespaces.profiles.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/profiles.py">recall</a>(profile_id, \*, namespace, \*\*<a href="src/telnyx/types/ai/memory/namespaces/profile_recall_params.py">params</a>) -> <a href="./src/telnyx/types/ai/memory/namespaces/profile_recall_response.py">ProfileRecallResponse</a></code>
- <code title="post /ai/memory/namespaces/{namespace}/profiles/{profile_id}/remember">client.ai.memory.namespaces.profiles.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/profiles.py">remember</a>(profile_id, \*, namespace, \*\*<a href="src/telnyx/types/ai/memory/namespaces/profile_remember_params.py">params</a>) -> <a href="./src/telnyx/types/ai/memory/namespaces/profile_remember_response.py">ProfileRememberResponse</a></code>
- <code title="get /ai/memory/namespaces/{namespace}/profiles/{profile_id}/summary">client.ai.memory.namespaces.profiles.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/profiles.py">retrieve_summary</a>(profile_id, \*, namespace) -> <a href="./src/telnyx/types/ai/memory/namespaces/profile_retrieve_summary_response.py">ProfileRetrieveSummaryResponse</a></code>

##### Memories

Types:

```python
from telnyx.types.ai.memory.namespaces.profiles import MemoryRetrieveResponse, MemoryListResponse
```

Methods:

- <code title="get /ai/memory/namespaces/{namespace}/profiles/{profile_id}/memories/{memory_id}">client.ai.memory.namespaces.profiles.memories.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/memories.py">retrieve</a>(memory_id, \*, namespace, profile_id) -> <a href="./src/telnyx/types/ai/memory/namespaces/profiles/memory_retrieve_response.py">MemoryRetrieveResponse</a></code>
- <code title="get /ai/memory/namespaces/{namespace}/profiles/{profile_id}/memories">client.ai.memory.namespaces.profiles.memories.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/memories.py">list</a>(profile_id, \*, namespace, \*\*<a href="src/telnyx/types/ai/memory/namespaces/profiles/memory_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/memory/namespaces/profiles/memory_list_response.py">SyncDefaultFlatPagination[MemoryListResponse]</a></code>

##### Sources

Types:

```python
from telnyx.types.ai.memory.namespaces.profiles import SourceRetrieveResponse, SourceDeleteResponse
```

Methods:

- <code title="get /ai/memory/namespaces/{namespace}/profiles/{profile_id}/sources/{source_id}">client.ai.memory.namespaces.profiles.sources.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/sources.py">retrieve</a>(source_id, \*, namespace, profile_id) -> <a href="./src/telnyx/types/ai/memory/namespaces/profiles/source_retrieve_response.py">SourceRetrieveResponse</a></code>
- <code title="get /ai/memory/namespaces/{namespace}/profiles/{profile_id}/sources">client.ai.memory.namespaces.profiles.sources.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/sources.py">list</a>(profile_id, \*, namespace, \*\*<a href="src/telnyx/types/ai/memory/namespaces/profiles/source_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/collections/source.py">SyncDefaultFlatPagination[Source]</a></code>
- <code title="delete /ai/memory/namespaces/{namespace}/profiles/{profile_id}/sources/{source_id}">client.ai.memory.namespaces.profiles.sources.<a href="./src/telnyx/resources/ai/memory/namespaces/profiles/sources.py">delete</a>(source_id, \*, namespace, profile_id) -> <a href="./src/telnyx/types/ai/memory/namespaces/profiles/source_delete_response.py">SourceDeleteResponse</a></code>

#### Settings

Types:

```python
from telnyx.types.ai.memory.namespaces import (
    NamespaceSettings,
    NamespaceSettingsResponse,
    SummarySettings,
)
```

Methods:

- <code title="get /ai/memory/namespaces/{namespace}/settings">client.ai.memory.namespaces.settings.<a href="./src/telnyx/resources/ai/memory/namespaces/settings.py">list</a>(namespace) -> <a href="./src/telnyx/types/ai/memory/namespaces/namespace_settings_response.py">NamespaceSettingsResponse</a></code>
- <code title="patch /ai/memory/namespaces/{namespace}/settings">client.ai.memory.namespaces.settings.<a href="./src/telnyx/resources/ai/memory/namespaces/settings.py">patch_all</a>(namespace, \*\*<a href="src/telnyx/types/ai/memory/namespaces/setting_patch_all_params.py">params</a>) -> <a href="./src/telnyx/types/ai/memory/namespaces/namespace_settings_response.py">NamespaceSettingsResponse</a></code>

## Avatars

Types:

```python
from telnyx.types.ai import Avatar, AvatarID, AvatarResponse, AvatarType
```

Methods:

- <code title="post /ai/avatars">client.ai.avatars.<a href="./src/telnyx/resources/ai/avatars.py">create</a>(\*\*<a href="src/telnyx/types/ai/avatar_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/avatar_response.py">AvatarResponse</a></code>
- <code title="get /ai/avatars/{avatar_id}">client.ai.avatars.<a href="./src/telnyx/resources/ai/avatars.py">retrieve</a>(avatar_id) -> <a href="./src/telnyx/types/ai/avatar_response.py">AvatarResponse</a></code>
- <code title="patch /ai/avatars/{avatar_id}">client.ai.avatars.<a href="./src/telnyx/resources/ai/avatars.py">update</a>(avatar_id, \*\*<a href="src/telnyx/types/ai/avatar_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/avatar_response.py">AvatarResponse</a></code>
- <code title="get /ai/avatars">client.ai.avatars.<a href="./src/telnyx/resources/ai/avatars.py">list</a>(\*\*<a href="src/telnyx/types/ai/avatar_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/avatar.py">SyncDefaultFlatPagination[Avatar]</a></code>

## Tests

### Schedules

#### V1

##### CronJobs

Types:

```python
from telnyx.types.ai.tests.schedules.v1 import ScheduledTestJob, CronJobRetrieveCronJobsResponse
```

Methods:

- <code title="get /ai/tests/schedules/v1/cron-jobs/{id}">client.ai.tests.schedules.v1.cron_jobs.<a href="./src/telnyx/resources/ai/tests/schedules/v1/cron_jobs.py">retrieve</a>(id) -> <a href="./src/telnyx/types/ai/tests/schedules/v1/scheduled_test_job.py">ScheduledTestJob</a></code>
- <code title="patch /ai/tests/schedules/v1/cron-jobs/{id}">client.ai.tests.schedules.v1.cron_jobs.<a href="./src/telnyx/resources/ai/tests/schedules/v1/cron_jobs.py">update</a>(id, \*\*<a href="src/telnyx/types/ai/tests/schedules/v1/cron_job_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/schedules/v1/scheduled_test_job.py">ScheduledTestJob</a></code>
- <code title="delete /ai/tests/schedules/v1/cron-jobs/{id}">client.ai.tests.schedules.v1.cron_jobs.<a href="./src/telnyx/resources/ai/tests/schedules/v1/cron_jobs.py">delete</a>(id) -> object</code>
- <code title="post /ai/tests/schedules/v1/cron-jobs">client.ai.tests.schedules.v1.cron_jobs.<a href="./src/telnyx/resources/ai/tests/schedules/v1/cron_jobs.py">cron_jobs</a>(\*\*<a href="src/telnyx/types/ai/tests/schedules/v1/cron_job_cron_jobs_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/schedules/v1/scheduled_test_job.py">ScheduledTestJob</a></code>
- <code title="get /ai/tests/schedules/v1/cron-jobs">client.ai.tests.schedules.v1.cron_jobs.<a href="./src/telnyx/resources/ai/tests/schedules/v1/cron_jobs.py">retrieve_cron_jobs</a>(\*\*<a href="src/telnyx/types/ai/tests/schedules/v1/cron_job_retrieve_cron_jobs_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/schedules/v1/cron_job_retrieve_cron_jobs_response.py">CronJobRetrieveCronJobsResponse</a></code>

### TestFramework

#### V1

Types:

```python
from telnyx.types.ai.tests.test_framework import V1RetrievePersonalitiesResponse
```

Methods:

- <code title="get /ai/tests/test_framework/v1/personalities">client.ai.tests.test_framework.v1.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/v1.py">retrieve_personalities</a>() -> <a href="./src/telnyx/types/ai/tests/test_framework/v1_retrieve_personalities_response.py">V1RetrievePersonalitiesResponse</a></code>

##### Aiagents

Types:

```python
from telnyx.types.ai.tests.test_framework.v1 import TestAgent, AiagentListResponse
```

Methods:

- <code title="post /ai/tests/test_framework/v1/aiagents">client.ai.tests.test_framework.v1.aiagents.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/aiagents.py">create</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/aiagent_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/test_agent.py">TestAgent</a></code>
- <code title="get /ai/tests/test_framework/v1/aiagents/{id}">client.ai.tests.test_framework.v1.aiagents.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/aiagents.py">retrieve</a>(id) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/test_agent.py">TestAgent</a></code>
- <code title="put /ai/tests/test_framework/v1/aiagents/{id}">client.ai.tests.test_framework.v1.aiagents.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/aiagents.py">update</a>(id, \*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/aiagent_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/test_agent.py">TestAgent</a></code>
- <code title="get /ai/tests/test_framework/v1/aiagents">client.ai.tests.test_framework.v1.aiagents.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/aiagents.py">list</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/aiagent_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/aiagent_list_response.py">AiagentListResponse</a></code>
- <code title="delete /ai/tests/test_framework/v1/aiagents/{id}">client.ai.tests.test_framework.v1.aiagents.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/aiagents.py">delete</a>(id) -> object</code>

##### Metrics

Types:

```python
from telnyx.types.ai.tests.test_framework.v1 import (
    AITestMetric,
    CreateAITestMetricRequest,
    ScenarioGenerationResponse,
    MetricListResponse,
    MetricBulkCreateResponse,
    MetricRetrieveGenerateMetricsProgressResponse,
)
```

Methods:

- <code title="post /ai/tests/test_framework/v1/metrics">client.ai.tests.test_framework.v1.metrics.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/metrics.py">create</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/metric_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/ai_test_metric.py">AITestMetric</a></code>
- <code title="get /ai/tests/test_framework/v1/metrics/{id}">client.ai.tests.test_framework.v1.metrics.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/metrics.py">retrieve</a>(id) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/ai_test_metric.py">AITestMetric</a></code>
- <code title="patch /ai/tests/test_framework/v1/metrics/{id}">client.ai.tests.test_framework.v1.metrics.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/metrics.py">update</a>(id, \*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/metric_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/ai_test_metric.py">AITestMetric</a></code>
- <code title="get /ai/tests/test_framework/v1/metrics">client.ai.tests.test_framework.v1.metrics.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/metrics.py">list</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/metric_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/metric_list_response.py">MetricListResponse</a></code>
- <code title="delete /ai/tests/test_framework/v1/metrics/{id}">client.ai.tests.test_framework.v1.metrics.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/metrics.py">delete</a>(id) -> object</code>
- <code title="post /ai/tests/test_framework/v1/metrics/bulk_create">client.ai.tests.test_framework.v1.metrics.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/metrics.py">bulk_create</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/metric_bulk_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/metric_bulk_create_response.py">MetricBulkCreateResponse</a></code>
- <code title="post /ai/tests/test_framework/v1/metrics/generate_metrics">client.ai.tests.test_framework.v1.metrics.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/metrics.py">generate_metrics</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/metric_generate_metrics_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/scenario_generation_response.py">ScenarioGenerationResponse</a></code>
- <code title="get /ai/tests/test_framework/v1/metrics/generate_metrics_progress">client.ai.tests.test_framework.v1.metrics.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/metrics.py">retrieve_generate_metrics_progress</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/metric_retrieve_generate_metrics_progress_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/metric_retrieve_generate_metrics_progress_response.py">MetricRetrieveGenerateMetricsProgressResponse</a></code>

##### Results

Types:

```python
from telnyx.types.ai.tests.test_framework.v1 import TestRunResult, ResultListResponse
```

Methods:

- <code title="get /ai/tests/test_framework/v1/results/{id}">client.ai.tests.test_framework.v1.results.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/results.py">retrieve</a>(id) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/test_run_result.py">TestRunResult</a></code>
- <code title="get /ai/tests/test_framework/v1/results">client.ai.tests.test_framework.v1.results.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/results.py">list</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/result_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/result_list_response.py">ResultListResponse</a></code>
- <code title="delete /ai/tests/test_framework/v1/results/{id}">client.ai.tests.test_framework.v1.results.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/results.py">delete</a>(id) -> object</code>
- <code title="post /ai/tests/test_framework/v1/results/{id}/rerun">client.ai.tests.test_framework.v1.results.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/results.py">rerun</a>(id) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/test_run_result.py">TestRunResult</a></code>

##### Scenarios

Types:

```python
from telnyx.types.ai.tests.test_framework.v1 import (
    EvaluatorScenarioDetail,
    ScenarioListResponse,
    ScenarioRetrieveGenerateProgressResponse,
    ScenarioRetrieveScenarioAgentProgressResponse,
    ScenarioRunScenariosResponse,
    ScenarioScenarioAgentResponse,
)
```

Methods:

- <code title="post /ai/tests/test_framework/v1/scenarios">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">create</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/scenario_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/evaluator_scenario_detail.py">EvaluatorScenarioDetail</a></code>
- <code title="get /ai/tests/test_framework/v1/scenarios/{id}">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">retrieve</a>(id) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/evaluator_scenario_detail.py">EvaluatorScenarioDetail</a></code>
- <code title="patch /ai/tests/test_framework/v1/scenarios/{id}">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">update</a>(id, \*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/scenario_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/evaluator_scenario_detail.py">EvaluatorScenarioDetail</a></code>
- <code title="get /ai/tests/test_framework/v1/scenarios">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">list</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/scenario_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/scenario_list_response.py">ScenarioListResponse</a></code>
- <code title="delete /ai/tests/test_framework/v1/scenarios/{id}">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">delete</a>(id) -> object</code>
- <code title="post /ai/tests/test_framework/v1/scenarios/generate-bg">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">generate_bg</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/scenario_generate_bg_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/scenario_generation_response.py">ScenarioGenerationResponse</a></code>
- <code title="get /ai/tests/test_framework/v1/scenarios/export_scenarios">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">retrieve_export_scenarios</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/scenario_retrieve_export_scenarios_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /ai/tests/test_framework/v1/scenarios/generate-progress">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">retrieve_generate_progress</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/scenario_retrieve_generate_progress_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/scenario_retrieve_generate_progress_response.py">ScenarioRetrieveGenerateProgressResponse</a></code>
- <code title="get /ai/tests/test_framework/v1/scenarios/scenario-agent-progress">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">retrieve_scenario_agent_progress</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/scenario_retrieve_scenario_agent_progress_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/scenario_retrieve_scenario_agent_progress_response.py">ScenarioRetrieveScenarioAgentProgressResponse</a></code>
- <code title="post /ai/tests/test_framework/v1/scenarios/run_scenarios">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">run_scenarios</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/scenario_run_scenarios_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/scenario_run_scenarios_response.py">ScenarioRunScenariosResponse</a></code>
- <code title="post /ai/tests/test_framework/v1/scenarios/scenario-agent">client.ai.tests.test_framework.v1.scenarios.<a href="./src/telnyx/resources/ai/tests/test_framework/v1/scenarios.py">scenario_agent</a>(\*\*<a href="src/telnyx/types/ai/tests/test_framework/v1/scenario_scenario_agent_params.py">params</a>) -> <a href="./src/telnyx/types/ai/tests/test_framework/v1/scenario_scenario_agent_response.py">ScenarioScenarioAgentResponse</a></code>

## Sandboxes

Types:

```python
from telnyx.types.ai import (
    GPUSpec,
    ImageSpec,
    LogStream,
    ReadinessProbe,
    Sandbox,
    SandboxRespData,
    SandboxState,
    SandboxRetrieveLogsResponse,
    SandboxRetrieveMetricsResponse,
)
```

Methods:

- <code title="post /ai/sandboxes">client.ai.sandboxes.<a href="./src/telnyx/resources/ai/sandboxes/sandboxes.py">create</a>(\*\*<a href="src/telnyx/types/ai/sandbox_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandbox_resp_data.py">SandboxRespData</a></code>
- <code title="get /ai/sandboxes/{sandbox_id}">client.ai.sandboxes.<a href="./src/telnyx/resources/ai/sandboxes/sandboxes.py">retrieve</a>(sandbox_id) -> <a href="./src/telnyx/types/ai/sandbox_resp_data.py">SandboxRespData</a></code>
- <code title="patch /ai/sandboxes/{sandbox_id}">client.ai.sandboxes.<a href="./src/telnyx/resources/ai/sandboxes/sandboxes.py">update</a>(sandbox_id, \*\*<a href="src/telnyx/types/ai/sandbox_update_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandbox_resp_data.py">SandboxRespData</a></code>
- <code title="get /ai/sandboxes">client.ai.sandboxes.<a href="./src/telnyx/resources/ai/sandboxes/sandboxes.py">list</a>(\*\*<a href="src/telnyx/types/ai/sandbox_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandbox.py">SyncDefaultFlatPagination[Sandbox]</a></code>
- <code title="get /ai/sandboxes/{sandbox_id}/logs">client.ai.sandboxes.<a href="./src/telnyx/resources/ai/sandboxes/sandboxes.py">retrieve_logs</a>(sandbox_id, \*\*<a href="src/telnyx/types/ai/sandbox_retrieve_logs_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandbox_retrieve_logs_response.py">SandboxRetrieveLogsResponse</a></code>
- <code title="get /ai/sandboxes/{sandbox_id}/metrics">client.ai.sandboxes.<a href="./src/telnyx/resources/ai/sandboxes/sandboxes.py">retrieve_metrics</a>(sandbox_id, \*\*<a href="src/telnyx/types/ai/sandbox_retrieve_metrics_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandbox_retrieve_metrics_response.py">SandboxRetrieveMetricsResponse</a></code>
- <code title="get /ai/sandboxes/{sandbox_id}/wait">client.ai.sandboxes.<a href="./src/telnyx/resources/ai/sandboxes/sandboxes.py">retrieve_wait</a>(sandbox_id, \*\*<a href="src/telnyx/types/ai/sandbox_retrieve_wait_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandbox_resp_data.py">SandboxRespData</a></code>
- <code title="post /ai/sandboxes/{sandbox_id}/terminate">client.ai.sandboxes.<a href="./src/telnyx/resources/ai/sandboxes/sandboxes.py">terminate</a>(sandbox_id) -> <a href="./src/telnyx/types/ai/sandbox_resp_data.py">SandboxRespData</a></code>

### Execs

Types:

```python
from telnyx.types.ai.sandboxes import Exec, ExecRespData, ExecStatus
```

Methods:

- <code title="post /ai/sandboxes/{sandbox_id}/execs">client.ai.sandboxes.execs.<a href="./src/telnyx/resources/ai/sandboxes/execs/execs.py">create</a>(sandbox_id, \*\*<a href="src/telnyx/types/ai/sandboxes/exec_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandboxes/exec_resp_data.py">ExecRespData</a></code>
- <code title="get /ai/sandboxes/{sandbox_id}/execs/{exec_id}">client.ai.sandboxes.execs.<a href="./src/telnyx/resources/ai/sandboxes/execs/execs.py">retrieve</a>(exec_id, \*, sandbox_id, \*\*<a href="src/telnyx/types/ai/sandboxes/exec_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandboxes/exec_resp_data.py">ExecRespData</a></code>
- <code title="get /ai/sandboxes/{sandbox_id}/execs">client.ai.sandboxes.execs.<a href="./src/telnyx/resources/ai/sandboxes/execs/execs.py">list</a>(sandbox_id, \*\*<a href="src/telnyx/types/ai/sandboxes/exec_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandboxes/exec.py">SyncDefaultFlatPagination[Exec]</a></code>
- <code title="post /ai/sandboxes/{sandbox_id}/execs/{exec_id}/kill">client.ai.sandboxes.execs.<a href="./src/telnyx/resources/ai/sandboxes/execs/execs.py">kill</a>(exec_id, \*, sandbox_id, \*\*<a href="src/telnyx/types/ai/sandboxes/exec_kill_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandboxes/exec_resp_data.py">ExecRespData</a></code>

#### Stdin

Methods:

- <code title="post /ai/sandboxes/{sandbox_id}/execs/{exec_id}/stdin/close">client.ai.sandboxes.execs.stdin.<a href="./src/telnyx/resources/ai/sandboxes/execs/stdin.py">close</a>(exec_id, \*, sandbox_id) -> <a href="./src/telnyx/types/ai/sandboxes/exec_resp_data.py">ExecRespData</a></code>

### Files

Types:

```python
from telnyx.types.ai.sandboxes import FileEntry, FileCreateResponse
```

Methods:

- <code title="put /ai/sandboxes/{sandbox_id}/files">client.ai.sandboxes.files.<a href="./src/telnyx/resources/ai/sandboxes/files.py">create</a>(sandbox_id, body, \*\*<a href="src/telnyx/types/ai/sandboxes/file_create_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandboxes/file_create_response.py">FileCreateResponse</a></code>
- <code title="get /ai/sandboxes/{sandbox_id}/files">client.ai.sandboxes.files.<a href="./src/telnyx/resources/ai/sandboxes/files.py">list</a>(sandbox_id, \*\*<a href="src/telnyx/types/ai/sandboxes/file_list_params.py">params</a>) -> <a href="./src/telnyx/types/ai/sandboxes/file_entry.py">SyncDefaultFlatPagination[FileEntry]</a></code>
- <code title="delete /ai/sandboxes/{sandbox_id}/files">client.ai.sandboxes.files.<a href="./src/telnyx/resources/ai/sandboxes/files.py">delete_all</a>(sandbox_id, \*\*<a href="src/telnyx/types/ai/sandboxes/file_delete_all_params.py">params</a>) -> None</code>

### Stdin

Methods:

- <code title="post /ai/sandboxes/{sandbox_id}/stdin/close">client.ai.sandboxes.stdin.<a href="./src/telnyx/resources/ai/sandboxes/stdin.py">close</a>(sandbox_id) -> <a href="./src/telnyx/types/ai/sandbox_resp_data.py">SandboxRespData</a></code>

# AuditEvents

Types:

```python
from telnyx.types import AuditEventListResponse
```

Methods:

- <code title="get /audit_events">client.audit_events.<a href="./src/telnyx/resources/audit_events.py">list</a>(\*\*<a href="src/telnyx/types/audit_event_list_params.py">params</a>) -> <a href="./src/telnyx/types/audit_event_list_response.py">SyncDefaultFlatPagination[AuditEventListResponse]</a></code>

# AuthenticationProviders

Types:

```python
from telnyx.types import (
    AuthenticationProvider,
    PaginationMeta,
    Settings,
    AuthenticationProviderCreateResponse,
    AuthenticationProviderRetrieveResponse,
    AuthenticationProviderUpdateResponse,
    AuthenticationProviderDeleteResponse,
)
```

Methods:

- <code title="post /authentication_providers">client.authentication_providers.<a href="./src/telnyx/resources/authentication_providers.py">create</a>(\*\*<a href="src/telnyx/types/authentication_provider_create_params.py">params</a>) -> <a href="./src/telnyx/types/authentication_provider_create_response.py">AuthenticationProviderCreateResponse</a></code>
- <code title="get /authentication_providers/{id}">client.authentication_providers.<a href="./src/telnyx/resources/authentication_providers.py">retrieve</a>(id) -> <a href="./src/telnyx/types/authentication_provider_retrieve_response.py">AuthenticationProviderRetrieveResponse</a></code>
- <code title="patch /authentication_providers/{id}">client.authentication_providers.<a href="./src/telnyx/resources/authentication_providers.py">update</a>(id, \*\*<a href="src/telnyx/types/authentication_provider_update_params.py">params</a>) -> <a href="./src/telnyx/types/authentication_provider_update_response.py">AuthenticationProviderUpdateResponse</a></code>
- <code title="get /authentication_providers">client.authentication_providers.<a href="./src/telnyx/resources/authentication_providers.py">list</a>(\*\*<a href="src/telnyx/types/authentication_provider_list_params.py">params</a>) -> <a href="./src/telnyx/types/authentication_provider.py">SyncDefaultFlatPagination[AuthenticationProvider]</a></code>
- <code title="delete /authentication_providers/{id}">client.authentication_providers.<a href="./src/telnyx/resources/authentication_providers.py">delete</a>(id) -> <a href="./src/telnyx/types/authentication_provider_delete_response.py">AuthenticationProviderDeleteResponse</a></code>

# AvailablePhoneNumberBlocks

Types:

```python
from telnyx.types import AvailablePhoneNumberBlockListResponse
```

Methods:

- <code title="get /available_phone_number_blocks">client.available_phone_number_blocks.<a href="./src/telnyx/resources/available_phone_number_blocks.py">list</a>(\*\*<a href="src/telnyx/types/available_phone_number_block_list_params.py">params</a>) -> <a href="./src/telnyx/types/available_phone_number_block_list_response.py">AvailablePhoneNumberBlockListResponse</a></code>

# AvailablePhoneNumbers

Types:

```python
from telnyx.types import AvailablePhoneNumberListResponse
```

Methods:

- <code title="get /available_phone_numbers">client.available_phone_numbers.<a href="./src/telnyx/resources/available_phone_numbers.py">list</a>(\*\*<a href="src/telnyx/types/available_phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/available_phone_number_list_response.py">AvailablePhoneNumberListResponse</a></code>

# Balance

Types:

```python
from telnyx.types import BalanceRetrieveResponse
```

Methods:

- <code title="get /balance">client.balance.<a href="./src/telnyx/resources/balance.py">retrieve</a>() -> <a href="./src/telnyx/types/balance_retrieve_response.py">BalanceRetrieveResponse</a></code>

# BillingGroups

Types:

```python
from telnyx.types import (
    BillingGroup,
    BillingGroupCreateResponse,
    BillingGroupRetrieveResponse,
    BillingGroupUpdateResponse,
    BillingGroupDeleteResponse,
)
```

Methods:

- <code title="post /billing_groups">client.billing_groups.<a href="./src/telnyx/resources/billing_groups.py">create</a>(\*\*<a href="src/telnyx/types/billing_group_create_params.py">params</a>) -> <a href="./src/telnyx/types/billing_group_create_response.py">BillingGroupCreateResponse</a></code>
- <code title="get /billing_groups/{id}">client.billing_groups.<a href="./src/telnyx/resources/billing_groups.py">retrieve</a>(id) -> <a href="./src/telnyx/types/billing_group_retrieve_response.py">BillingGroupRetrieveResponse</a></code>
- <code title="patch /billing_groups/{id}">client.billing_groups.<a href="./src/telnyx/resources/billing_groups.py">update</a>(id, \*\*<a href="src/telnyx/types/billing_group_update_params.py">params</a>) -> <a href="./src/telnyx/types/billing_group_update_response.py">BillingGroupUpdateResponse</a></code>
- <code title="get /billing_groups">client.billing_groups.<a href="./src/telnyx/resources/billing_groups.py">list</a>(\*\*<a href="src/telnyx/types/billing_group_list_params.py">params</a>) -> <a href="./src/telnyx/types/billing_group.py">SyncDefaultFlatPagination[BillingGroup]</a></code>
- <code title="delete /billing_groups/{id}">client.billing_groups.<a href="./src/telnyx/resources/billing_groups.py">delete</a>(id) -> <a href="./src/telnyx/types/billing_group_delete_response.py">BillingGroupDeleteResponse</a></code>

# BulkSimCardActions

Types:

```python
from telnyx.types import (
    BulkSimCardActionDetailed,
    SimCardActionsSummary,
    BulkSimCardActionRetrieveResponse,
)
```

Methods:

- <code title="get /bulk_sim_card_actions/{id}">client.bulk_sim_card_actions.<a href="./src/telnyx/resources/bulk_sim_card_actions.py">retrieve</a>(id) -> <a href="./src/telnyx/types/bulk_sim_card_action_retrieve_response.py">BulkSimCardActionRetrieveResponse</a></code>
- <code title="get /bulk_sim_card_actions">client.bulk_sim_card_actions.<a href="./src/telnyx/resources/bulk_sim_card_actions.py">list</a>(\*\*<a href="src/telnyx/types/bulk_sim_card_action_list_params.py">params</a>) -> <a href="./src/telnyx/types/bulk_sim_card_action_detailed.py">SyncDefaultFlatPagination[BulkSimCardActionDetailed]</a></code>

# BundlePricing

## BillingBundles

Types:

```python
from telnyx.types.bundle_pricing import (
    BillingBundleSummary,
    PaginationResponse,
    BillingBundleRetrieveResponse,
)
```

Methods:

- <code title="get /bundle_pricing/billing_bundles/{bundle_id}">client.bundle_pricing.billing_bundles.<a href="./src/telnyx/resources/bundle_pricing/billing_bundles.py">retrieve</a>(bundle_id) -> <a href="./src/telnyx/types/bundle_pricing/billing_bundle_retrieve_response.py">BillingBundleRetrieveResponse</a></code>
- <code title="get /bundle_pricing/billing_bundles">client.bundle_pricing.billing_bundles.<a href="./src/telnyx/resources/bundle_pricing/billing_bundles.py">list</a>(\*\*<a href="src/telnyx/types/bundle_pricing/billing_bundle_list_params.py">params</a>) -> <a href="./src/telnyx/types/bundle_pricing/billing_bundle_summary.py">SyncDefaultFlatPagination[BillingBundleSummary]</a></code>

## UserBundles

Types:

```python
from telnyx.types.bundle_pricing import (
    UserBundle,
    UserBundleResource,
    UserBundleCreateResponse,
    UserBundleRetrieveResponse,
    UserBundleDeactivateResponse,
    UserBundleListResourcesResponse,
    UserBundleListUnusedResponse,
)
```

Methods:

- <code title="post /bundle_pricing/user_bundles/bulk">client.bundle_pricing.user_bundles.<a href="./src/telnyx/resources/bundle_pricing/user_bundles.py">create</a>(\*\*<a href="src/telnyx/types/bundle_pricing/user_bundle_create_params.py">params</a>) -> <a href="./src/telnyx/types/bundle_pricing/user_bundle_create_response.py">UserBundleCreateResponse</a></code>
- <code title="get /bundle_pricing/user_bundles/{user_bundle_id}">client.bundle_pricing.user_bundles.<a href="./src/telnyx/resources/bundle_pricing/user_bundles.py">retrieve</a>(user_bundle_id) -> <a href="./src/telnyx/types/bundle_pricing/user_bundle_retrieve_response.py">UserBundleRetrieveResponse</a></code>
- <code title="get /bundle_pricing/user_bundles">client.bundle_pricing.user_bundles.<a href="./src/telnyx/resources/bundle_pricing/user_bundles.py">list</a>(\*\*<a href="src/telnyx/types/bundle_pricing/user_bundle_list_params.py">params</a>) -> <a href="./src/telnyx/types/bundle_pricing/user_bundle.py">SyncDefaultFlatPagination[UserBundle]</a></code>
- <code title="delete /bundle_pricing/user_bundles/{user_bundle_id}">client.bundle_pricing.user_bundles.<a href="./src/telnyx/resources/bundle_pricing/user_bundles.py">deactivate</a>(user_bundle_id) -> <a href="./src/telnyx/types/bundle_pricing/user_bundle_deactivate_response.py">UserBundleDeactivateResponse</a></code>
- <code title="get /bundle_pricing/user_bundles/{user_bundle_id}/resources">client.bundle_pricing.user_bundles.<a href="./src/telnyx/resources/bundle_pricing/user_bundles.py">list_resources</a>(user_bundle_id) -> <a href="./src/telnyx/types/bundle_pricing/user_bundle_list_resources_response.py">UserBundleListResourcesResponse</a></code>
- <code title="get /bundle_pricing/user_bundles/unused">client.bundle_pricing.user_bundles.<a href="./src/telnyx/resources/bundle_pricing/user_bundles.py">list_unused</a>(\*\*<a href="src/telnyx/types/bundle_pricing/user_bundle_list_unused_params.py">params</a>) -> <a href="./src/telnyx/types/bundle_pricing/user_bundle_list_unused_response.py">UserBundleListUnusedResponse</a></code>

# CallControlApplications

Types:

```python
from telnyx.types import (
    CallControlApplication,
    CallControlApplicationInbound,
    CallControlApplicationOutbound,
    CallControlApplicationCreateResponse,
    CallControlApplicationRetrieveResponse,
    CallControlApplicationUpdateResponse,
    CallControlApplicationDeleteResponse,
)
```

Methods:

- <code title="post /call_control_applications">client.call_control_applications.<a href="./src/telnyx/resources/call_control_applications.py">create</a>(\*\*<a href="src/telnyx/types/call_control_application_create_params.py">params</a>) -> <a href="./src/telnyx/types/call_control_application_create_response.py">CallControlApplicationCreateResponse</a></code>
- <code title="get /call_control_applications/{id}">client.call_control_applications.<a href="./src/telnyx/resources/call_control_applications.py">retrieve</a>(id) -> <a href="./src/telnyx/types/call_control_application_retrieve_response.py">CallControlApplicationRetrieveResponse</a></code>
- <code title="patch /call_control_applications/{id}">client.call_control_applications.<a href="./src/telnyx/resources/call_control_applications.py">update</a>(id, \*\*<a href="src/telnyx/types/call_control_application_update_params.py">params</a>) -> <a href="./src/telnyx/types/call_control_application_update_response.py">CallControlApplicationUpdateResponse</a></code>
- <code title="get /call_control_applications">client.call_control_applications.<a href="./src/telnyx/resources/call_control_applications.py">list</a>(\*\*<a href="src/telnyx/types/call_control_application_list_params.py">params</a>) -> <a href="./src/telnyx/types/call_control_application.py">SyncDefaultFlatPagination[CallControlApplication]</a></code>
- <code title="delete /call_control_applications/{id}">client.call_control_applications.<a href="./src/telnyx/resources/call_control_applications.py">delete</a>(id) -> <a href="./src/telnyx/types/call_control_application_delete_response.py">CallControlApplicationDeleteResponse</a></code>

# CallEvents

Types:

```python
from telnyx.types import CallEventListResponse
```

Methods:

- <code title="get /call_events">client.call_events.<a href="./src/telnyx/resources/call_events.py">list</a>(\*\*<a href="src/telnyx/types/call_event_list_params.py">params</a>) -> <a href="./src/telnyx/types/call_event_list_response.py">SyncDefaultFlatPagination[CallEventListResponse]</a></code>

# Calls

Types:

```python
from telnyx.types import (
    CallAssistantRequest,
    ConversationRelayEmbeddedConfig,
    ConversationRelayInterruptionSettings,
    ConversationRelayLanguage,
    CustomSipHeader,
    DialogflowConfig,
    SipHeader,
    SoundModifications,
    StreamBidirectionalCodec,
    StreamBidirectionalMode,
    StreamBidirectionalSamplingRate,
    StreamBidirectionalTargetLegs,
    StreamCodec,
    CallDialResponse,
    CallRetrieveStatusResponse,
)
```

Methods:

- <code title="post /calls">client.calls.<a href="./src/telnyx/resources/calls/calls.py">dial</a>(\*\*<a href="src/telnyx/types/call_dial_params.py">params</a>) -> <a href="./src/telnyx/types/call_dial_response.py">CallDialResponse</a></code>
- <code title="get /calls/{call_control_id}">client.calls.<a href="./src/telnyx/resources/calls/calls.py">retrieve_status</a>(call_control_id) -> <a href="./src/telnyx/types/call_retrieve_status_response.py">CallRetrieveStatusResponse</a></code>

## Actions

Types:

```python
from telnyx.types.calls import (
    AIAssistantJoinParticipant,
    AssistantMessage,
    AwsVoiceSettings,
    CallControlCommandResult,
    CallControlCommandResultWithConversationID,
    ConversationRelayBackgroundAudio,
    ConversationRelayInterruptible,
    ConversationRelayTranscriptionEngineConfig,
    DeepgramEnglishTranscriptionLanguage,
    DeepgramFluxConfig,
    DeepgramFluxMultiConfig,
    DeepgramNova2Config,
    DeepgramNova2SpecialtyConfig,
    DeepgramNova3Config,
    DeepgramNova3MedicalConfig,
    DeveloperMessage,
    ElevenLabsVoiceSettings,
    GoogleTranscriptionLanguage,
    InterruptionSettings,
    Loopcount,
    PayPromptValue,
    SonioxVoiceSettings,
    StopRecordingRequest,
    SystemMessage,
    TelnyxTranscriptionLanguage,
    TelnyxVoiceSettings,
    ToolMessage,
    TranscriptionConfig,
    TranscriptionEngineAConfig,
    TranscriptionEngineAssemblyaiConfig,
    TranscriptionEngineAzureConfig,
    TranscriptionEngineBConfig,
    TranscriptionEngineCohereConfig,
    TranscriptionEngineCommunityConfig,
    TranscriptionEngineDeepgramConfig,
    TranscriptionEngineFishAudioConfig,
    TranscriptionEngineGoogleConfig,
    TranscriptionEngineHumainConfig,
    TranscriptionEngineParakeetConfig,
    TranscriptionEngineReson8Config,
    TranscriptionEngineSonioxConfig,
    TranscriptionEngineSpeechmaticsConfig,
    TranscriptionEngineTelnyxConfig,
    TranscriptionEngineXaiConfig,
    TranscriptionStartRequest,
    UserMessage,
    ActionAddAIAssistantMessagesResponse,
    ActionAnswerResponse,
    ActionBridgeResponse,
    ActionEnqueueResponse,
    ActionGatherResponse,
    ActionGatherUsingAIResponse,
    ActionGatherUsingAudioResponse,
    ActionGatherUsingSpeakResponse,
    ActionHangupResponse,
    ActionJoinAIAssistantResponse,
    ActionLeaveQueueResponse,
    ActionPauseRecordingResponse,
    ActionPayResponse,
    ActionReferResponse,
    ActionRejectResponse,
    ActionResumeRecordingResponse,
    ActionSendDtmfResponse,
    ActionSendSipInfoResponse,
    ActionSpeakResponse,
    ActionStartAIAssistantResponse,
    ActionStartConversationRelayResponse,
    ActionStartForkingResponse,
    ActionStartNoiseSuppressionResponse,
    ActionStartPlaybackResponse,
    ActionStartRecordingResponse,
    ActionStartSiprecResponse,
    ActionStartStreamingResponse,
    ActionStartTranscriptionResponse,
    ActionStopAIAssistantResponse,
    ActionStopConversationRelayResponse,
    ActionStopForkingResponse,
    ActionStopGatherResponse,
    ActionStopNoiseSuppressionResponse,
    ActionStopPlaybackResponse,
    ActionStopRecordingResponse,
    ActionStopSiprecResponse,
    ActionStopStreamingResponse,
    ActionStopTranscriptionResponse,
    ActionSwitchSupervisorRoleResponse,
    ActionTransferResponse,
    ActionUpdateClientStateResponse,
)
```

Methods:

- <code title="post /calls/{call_control_id}/actions/ai_assistant_add_messages">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">add_ai_assistant_messages</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_add_ai_assistant_messages_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_add_ai_assistant_messages_response.py">ActionAddAIAssistantMessagesResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/answer">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">answer</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_answer_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_answer_response.py">ActionAnswerResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/bridge">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">bridge</a>(call_control_id_to_bridge, \*\*<a href="src/telnyx/types/calls/action_bridge_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_bridge_response.py">ActionBridgeResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/enqueue">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">enqueue</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_enqueue_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_enqueue_response.py">ActionEnqueueResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/gather">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">gather</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_gather_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_gather_response.py">ActionGatherResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/gather_using_ai">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">gather_using_ai</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_gather_using_ai_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_gather_using_ai_response.py">ActionGatherUsingAIResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/gather_using_audio">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">gather_using_audio</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_gather_using_audio_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_gather_using_audio_response.py">ActionGatherUsingAudioResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/gather_using_speak">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">gather_using_speak</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_gather_using_speak_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_gather_using_speak_response.py">ActionGatherUsingSpeakResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/hangup">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">hangup</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_hangup_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_hangup_response.py">ActionHangupResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/ai_assistant_join">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">join_ai_assistant</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_join_ai_assistant_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_join_ai_assistant_response.py">ActionJoinAIAssistantResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/leave_queue">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">leave_queue</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_leave_queue_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_leave_queue_response.py">ActionLeaveQueueResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/record_pause">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">pause_recording</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_pause_recording_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_pause_recording_response.py">ActionPauseRecordingResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/pay">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">pay</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_pay_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_pay_response.py">ActionPayResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/refer">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">refer</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_refer_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_refer_response.py">ActionReferResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/reject">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">reject</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_reject_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_reject_response.py">ActionRejectResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/record_resume">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">resume_recording</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_resume_recording_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_resume_recording_response.py">ActionResumeRecordingResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/send_dtmf">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">send_dtmf</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_send_dtmf_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_send_dtmf_response.py">ActionSendDtmfResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/send_sip_info">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">send_sip_info</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_send_sip_info_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_send_sip_info_response.py">ActionSendSipInfoResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/speak">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">speak</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_speak_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_speak_response.py">ActionSpeakResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/ai_assistant_start">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">start_ai_assistant</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_start_ai_assistant_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_start_ai_assistant_response.py">ActionStartAIAssistantResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/conversation_relay_start">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">start_conversation_relay</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_start_conversation_relay_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_start_conversation_relay_response.py">ActionStartConversationRelayResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/fork_start">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">start_forking</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_start_forking_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_start_forking_response.py">ActionStartForkingResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/suppression_start">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">start_noise_suppression</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_start_noise_suppression_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_start_noise_suppression_response.py">ActionStartNoiseSuppressionResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/playback_start">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">start_playback</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_start_playback_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_start_playback_response.py">ActionStartPlaybackResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/record_start">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">start_recording</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_start_recording_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_start_recording_response.py">ActionStartRecordingResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/siprec_start">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">start_siprec</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_start_siprec_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_start_siprec_response.py">ActionStartSiprecResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/streaming_start">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">start_streaming</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_start_streaming_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_start_streaming_response.py">ActionStartStreamingResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/transcription_start">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">start_transcription</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_start_transcription_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_start_transcription_response.py">ActionStartTranscriptionResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/ai_assistant_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_ai_assistant</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_ai_assistant_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_ai_assistant_response.py">ActionStopAIAssistantResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/conversation_relay_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_conversation_relay</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_conversation_relay_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_conversation_relay_response.py">ActionStopConversationRelayResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/fork_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_forking</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_forking_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_forking_response.py">ActionStopForkingResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/gather_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_gather</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_gather_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_gather_response.py">ActionStopGatherResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/suppression_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_noise_suppression</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_noise_suppression_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_noise_suppression_response.py">ActionStopNoiseSuppressionResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/playback_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_playback</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_playback_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_playback_response.py">ActionStopPlaybackResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/record_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_recording</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_recording_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_recording_response.py">ActionStopRecordingResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/siprec_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_siprec</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_siprec_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_siprec_response.py">ActionStopSiprecResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/streaming_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_streaming</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_streaming_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_streaming_response.py">ActionStopStreamingResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/transcription_stop">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">stop_transcription</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_stop_transcription_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_stop_transcription_response.py">ActionStopTranscriptionResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/switch_supervisor_role">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">switch_supervisor_role</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_switch_supervisor_role_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_switch_supervisor_role_response.py">ActionSwitchSupervisorRoleResponse</a></code>
- <code title="post /calls/{call_control_id}/actions/transfer">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">transfer</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_transfer_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_transfer_response.py">ActionTransferResponse</a></code>
- <code title="put /calls/{call_control_id}/actions/client_state_update">client.calls.actions.<a href="./src/telnyx/resources/calls/actions.py">update_client_state</a>(call_control_id, \*\*<a href="src/telnyx/types/calls/action_update_client_state_params.py">params</a>) -> <a href="./src/telnyx/types/calls/action_update_client_state_response.py">ActionUpdateClientStateResponse</a></code>

# ChannelZones

Types:

```python
from telnyx.types import GcbChannelZone
```

Methods:

- <code title="put /channel_zones/{channel_zone_id}">client.channel_zones.<a href="./src/telnyx/resources/channel_zones.py">update</a>(channel_zone_id, \*\*<a href="src/telnyx/types/channel_zone_update_params.py">params</a>) -> <a href="./src/telnyx/types/gcb_channel_zone.py">GcbChannelZone</a></code>
- <code title="get /channel_zones">client.channel_zones.<a href="./src/telnyx/resources/channel_zones.py">list</a>(\*\*<a href="src/telnyx/types/channel_zone_list_params.py">params</a>) -> <a href="./src/telnyx/types/gcb_channel_zone.py">SyncDefaultFlatPagination[GcbChannelZone]</a></code>

# ChargesBreakdown

Types:

```python
from telnyx.types import ChargesBreakdownRetrieveResponse
```

Methods:

- <code title="get /charges_breakdown">client.charges_breakdown.<a href="./src/telnyx/resources/charges_breakdown.py">retrieve</a>(\*\*<a href="src/telnyx/types/charges_breakdown_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/charges_breakdown_retrieve_response.py">ChargesBreakdownRetrieveResponse</a></code>

# ChargesSummary

Types:

```python
from telnyx.types import MonthDetail, ChargesSummaryRetrieveResponse
```

Methods:

- <code title="get /charges_summary">client.charges_summary.<a href="./src/telnyx/resources/charges_summary.py">retrieve</a>(\*\*<a href="src/telnyx/types/charges_summary_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/charges_summary_retrieve_response.py">ChargesSummaryRetrieveResponse</a></code>

# Comments

Types:

```python
from telnyx.types import (
    Comment,
    CommentCreateResponse,
    CommentRetrieveResponse,
    CommentListResponse,
    CommentMarkAsReadResponse,
)
```

Methods:

- <code title="post /comments">client.comments.<a href="./src/telnyx/resources/comments.py">create</a>(\*\*<a href="src/telnyx/types/comment_create_params.py">params</a>) -> <a href="./src/telnyx/types/comment_create_response.py">CommentCreateResponse</a></code>
- <code title="get /comments/{id}">client.comments.<a href="./src/telnyx/resources/comments.py">retrieve</a>(id) -> <a href="./src/telnyx/types/comment_retrieve_response.py">CommentRetrieveResponse</a></code>
- <code title="get /comments">client.comments.<a href="./src/telnyx/resources/comments.py">list</a>(\*\*<a href="src/telnyx/types/comment_list_params.py">params</a>) -> <a href="./src/telnyx/types/comment_list_response.py">CommentListResponse</a></code>
- <code title="patch /comments/{id}/read">client.comments.<a href="./src/telnyx/resources/comments.py">mark_as_read</a>(id) -> <a href="./src/telnyx/types/comment_mark_as_read_response.py">CommentMarkAsReadResponse</a></code>

# Conferences

Types:

```python
from telnyx.types import (
    Conference,
    ConferenceParticipant,
    ConferenceParticipantResource,
    ConferenceCreateResponse,
    ConferenceRetrieveResponse,
    ConferenceListParticipantsResponse,
)
```

Methods:

- <code title="post /conferences">client.conferences.<a href="./src/telnyx/resources/conferences/conferences.py">create</a>(\*\*<a href="src/telnyx/types/conference_create_params.py">params</a>) -> <a href="./src/telnyx/types/conference_create_response.py">ConferenceCreateResponse</a></code>
- <code title="get /conferences/{id}">client.conferences.<a href="./src/telnyx/resources/conferences/conferences.py">retrieve</a>(id, \*\*<a href="src/telnyx/types/conference_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/conference_retrieve_response.py">ConferenceRetrieveResponse</a></code>
- <code title="get /conferences">client.conferences.<a href="./src/telnyx/resources/conferences/conferences.py">list</a>(\*\*<a href="src/telnyx/types/conference_list_params.py">params</a>) -> <a href="./src/telnyx/types/conference.py">SyncDefaultFlatPagination[Conference]</a></code>
- <code title="get /conferences/{conference_id}/participants">client.conferences.<a href="./src/telnyx/resources/conferences/conferences.py">list_participants</a>(conference_id, \*\*<a href="src/telnyx/types/conference_list_participants_params.py">params</a>) -> <a href="./src/telnyx/types/conference_list_participants_response.py">SyncDefaultFlatPagination[ConferenceListParticipantsResponse]</a></code>
- <code title="get /conferences/{id}/participants/{participant_id}">client.conferences.<a href="./src/telnyx/resources/conferences/conferences.py">retrieve_participant</a>(participant_id, \*, id) -> <a href="./src/telnyx/types/conference_participant_resource.py">ConferenceParticipantResource</a></code>
- <code title="patch /conferences/{id}/participants/{participant_id}">client.conferences.<a href="./src/telnyx/resources/conferences/conferences.py">update_participant</a>(participant_id, \*, id, \*\*<a href="src/telnyx/types/conference_update_participant_params.py">params</a>) -> <a href="./src/telnyx/types/conference_participant_resource.py">ConferenceParticipantResource</a></code>

## Actions

Types:

```python
from telnyx.types.conferences import (
    ConferenceCommandResult,
    ConferenceRegion,
    UpdateConference,
    ActionUpdateResponse,
    ActionEndConferenceResponse,
    ActionGatherDtmfAudioResponse,
    ActionHoldResponse,
    ActionJoinResponse,
    ActionLeaveResponse,
    ActionMuteResponse,
    ActionPlayResponse,
    ActionRecordPauseResponse,
    ActionRecordResumeResponse,
    ActionRecordStartResponse,
    ActionRecordStopResponse,
    ActionSendDtmfResponse,
    ActionSpeakResponse,
    ActionStopResponse,
    ActionUnholdResponse,
    ActionUnmuteResponse,
)
```

Methods:

- <code title="post /conferences/{id}/actions/update">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">update</a>(id, \*\*<a href="src/telnyx/types/conferences/action_update_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_update_response.py">ActionUpdateResponse</a></code>
- <code title="post /conferences/{id}/actions/end">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">end_conference</a>(id, \*\*<a href="src/telnyx/types/conferences/action_end_conference_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_end_conference_response.py">ActionEndConferenceResponse</a></code>
- <code title="post /conferences/{id}/actions/gather_using_audio">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">gather_dtmf_audio</a>(id, \*\*<a href="src/telnyx/types/conferences/action_gather_dtmf_audio_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_gather_dtmf_audio_response.py">ActionGatherDtmfAudioResponse</a></code>
- <code title="post /conferences/{id}/actions/hold">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">hold</a>(id, \*\*<a href="src/telnyx/types/conferences/action_hold_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_hold_response.py">ActionHoldResponse</a></code>
- <code title="post /conferences/{id}/actions/join">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">join</a>(id, \*\*<a href="src/telnyx/types/conferences/action_join_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_join_response.py">ActionJoinResponse</a></code>
- <code title="post /conferences/{id}/actions/leave">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">leave</a>(id, \*\*<a href="src/telnyx/types/conferences/action_leave_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_leave_response.py">ActionLeaveResponse</a></code>
- <code title="post /conferences/{id}/actions/mute">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">mute</a>(id, \*\*<a href="src/telnyx/types/conferences/action_mute_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_mute_response.py">ActionMuteResponse</a></code>
- <code title="post /conferences/{id}/actions/play">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">play</a>(id, \*\*<a href="src/telnyx/types/conferences/action_play_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_play_response.py">ActionPlayResponse</a></code>
- <code title="post /conferences/{id}/actions/record_pause">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">record_pause</a>(id, \*\*<a href="src/telnyx/types/conferences/action_record_pause_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_record_pause_response.py">ActionRecordPauseResponse</a></code>
- <code title="post /conferences/{id}/actions/record_resume">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">record_resume</a>(id, \*\*<a href="src/telnyx/types/conferences/action_record_resume_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_record_resume_response.py">ActionRecordResumeResponse</a></code>
- <code title="post /conferences/{id}/actions/record_start">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">record_start</a>(id, \*\*<a href="src/telnyx/types/conferences/action_record_start_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_record_start_response.py">ActionRecordStartResponse</a></code>
- <code title="post /conferences/{id}/actions/record_stop">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">record_stop</a>(id, \*\*<a href="src/telnyx/types/conferences/action_record_stop_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_record_stop_response.py">ActionRecordStopResponse</a></code>
- <code title="post /conferences/{id}/actions/send_dtmf">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">send_dtmf</a>(id, \*\*<a href="src/telnyx/types/conferences/action_send_dtmf_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_send_dtmf_response.py">ActionSendDtmfResponse</a></code>
- <code title="post /conferences/{id}/actions/speak">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">speak</a>(id, \*\*<a href="src/telnyx/types/conferences/action_speak_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_speak_response.py">ActionSpeakResponse</a></code>
- <code title="post /conferences/{id}/actions/stop">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">stop</a>(id, \*\*<a href="src/telnyx/types/conferences/action_stop_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_stop_response.py">ActionStopResponse</a></code>
- <code title="post /conferences/{id}/actions/unhold">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">unhold</a>(id, \*\*<a href="src/telnyx/types/conferences/action_unhold_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_unhold_response.py">ActionUnholdResponse</a></code>
- <code title="post /conferences/{id}/actions/unmute">client.conferences.actions.<a href="./src/telnyx/resources/conferences/actions.py">unmute</a>(id, \*\*<a href="src/telnyx/types/conferences/action_unmute_params.py">params</a>) -> <a href="./src/telnyx/types/conferences/action_unmute_response.py">ActionUnmuteResponse</a></code>

# Connections

Types:

```python
from telnyx.types import (
    Connection,
    ConnectionRetrieveResponse,
    ConnectionListActiveCallsResponse,
    ConnectionRetrieveCountResponse,
)
```

Methods:

- <code title="get /connections/{id}">client.connections.<a href="./src/telnyx/resources/connections.py">retrieve</a>(id) -> <a href="./src/telnyx/types/connection_retrieve_response.py">ConnectionRetrieveResponse</a></code>
- <code title="get /connections">client.connections.<a href="./src/telnyx/resources/connections.py">list</a>(\*\*<a href="src/telnyx/types/connection_list_params.py">params</a>) -> <a href="./src/telnyx/types/connection.py">SyncDefaultFlatPagination[Connection]</a></code>
- <code title="get /connections/{connection_id}/active_calls">client.connections.<a href="./src/telnyx/resources/connections.py">list_active_calls</a>(connection_id, \*\*<a href="src/telnyx/types/connection_list_active_calls_params.py">params</a>) -> <a href="./src/telnyx/types/connection_list_active_calls_response.py">SyncDefaultFlatPagination[ConnectionListActiveCallsResponse]</a></code>
- <code title="get /connections/count">client.connections.<a href="./src/telnyx/resources/connections.py">retrieve_count</a>() -> <a href="./src/telnyx/types/connection_retrieve_count_response.py">ConnectionRetrieveCountResponse</a></code>

# CountryCoverage

Types:

```python
from telnyx.types import (
    CountryCoverage,
    CountryCoverageRetrieveResponse,
    CountryCoverageRetrieveCountryResponse,
)
```

Methods:

- <code title="get /country_coverage">client.country_coverage.<a href="./src/telnyx/resources/country_coverage.py">retrieve</a>() -> <a href="./src/telnyx/types/country_coverage_retrieve_response.py">CountryCoverageRetrieveResponse</a></code>
- <code title="get /country_coverage/countries/{country_code}">client.country_coverage.<a href="./src/telnyx/resources/country_coverage.py">retrieve_country</a>(country_code) -> <a href="./src/telnyx/types/country_coverage_retrieve_country_response.py">CountryCoverageRetrieveCountryResponse</a></code>

# CredentialConnections

Types:

```python
from telnyx.types import (
    AnchorsiteOverride,
    ConnectionNoiseSuppression,
    ConnectionRtcpSettings,
    CredentialConnection,
    CredentialInbound,
    CredentialOutbound,
    DtmfType,
    EncryptedMedia,
    CredentialConnectionCreateResponse,
    CredentialConnectionRetrieveResponse,
    CredentialConnectionUpdateResponse,
    CredentialConnectionDeleteResponse,
)
```

Methods:

- <code title="post /credential_connections">client.credential_connections.<a href="./src/telnyx/resources/credential_connections/credential_connections.py">create</a>(\*\*<a href="src/telnyx/types/credential_connection_create_params.py">params</a>) -> <a href="./src/telnyx/types/credential_connection_create_response.py">CredentialConnectionCreateResponse</a></code>
- <code title="get /credential_connections/{id}">client.credential_connections.<a href="./src/telnyx/resources/credential_connections/credential_connections.py">retrieve</a>(id) -> <a href="./src/telnyx/types/credential_connection_retrieve_response.py">CredentialConnectionRetrieveResponse</a></code>
- <code title="patch /credential_connections/{id}">client.credential_connections.<a href="./src/telnyx/resources/credential_connections/credential_connections.py">update</a>(id, \*\*<a href="src/telnyx/types/credential_connection_update_params.py">params</a>) -> <a href="./src/telnyx/types/credential_connection_update_response.py">CredentialConnectionUpdateResponse</a></code>
- <code title="get /credential_connections">client.credential_connections.<a href="./src/telnyx/resources/credential_connections/credential_connections.py">list</a>(\*\*<a href="src/telnyx/types/credential_connection_list_params.py">params</a>) -> <a href="./src/telnyx/types/credential_connection.py">SyncDefaultFlatPagination[CredentialConnection]</a></code>
- <code title="delete /credential_connections/{id}">client.credential_connections.<a href="./src/telnyx/resources/credential_connections/credential_connections.py">delete</a>(id) -> <a href="./src/telnyx/types/credential_connection_delete_response.py">CredentialConnectionDeleteResponse</a></code>

## Actions

Types:

```python
from telnyx.types.credential_connections import ActionCheckRegistrationStatusResponse
```

Methods:

- <code title="post /credential_connections/{id}/actions/check_registration_status">client.credential_connections.actions.<a href="./src/telnyx/resources/credential_connections/actions.py">check_registration_status</a>(id) -> <a href="./src/telnyx/types/credential_connections/action_check_registration_status_response.py">ActionCheckRegistrationStatusResponse</a></code>

# CustomStorageCredentials

Types:

```python
from telnyx.types import (
    AzureConfigurationData,
    CredentialsResponse,
    CustomStorageConfiguration,
    GcsConfigurationData,
    S3ConfigurationData,
    S3GenericConfigurationData,
)
```

Methods:

- <code title="post /custom_storage_credentials/{connection_id}">client.custom_storage_credentials.<a href="./src/telnyx/resources/custom_storage_credentials.py">create</a>(connection_id, \*\*<a href="src/telnyx/types/custom_storage_credential_create_params.py">params</a>) -> <a href="./src/telnyx/types/credentials_response.py">CredentialsResponse</a></code>
- <code title="get /custom_storage_credentials/{connection_id}">client.custom_storage_credentials.<a href="./src/telnyx/resources/custom_storage_credentials.py">retrieve</a>(connection_id) -> <a href="./src/telnyx/types/credentials_response.py">CredentialsResponse</a></code>
- <code title="put /custom_storage_credentials/{connection_id}">client.custom_storage_credentials.<a href="./src/telnyx/resources/custom_storage_credentials.py">update</a>(connection_id, \*\*<a href="src/telnyx/types/custom_storage_credential_update_params.py">params</a>) -> <a href="./src/telnyx/types/credentials_response.py">CredentialsResponse</a></code>
- <code title="delete /custom_storage_credentials/{connection_id}">client.custom_storage_credentials.<a href="./src/telnyx/resources/custom_storage_credentials.py">delete</a>(connection_id) -> None</code>

# CustomerServiceRecords

Types:

```python
from telnyx.types import (
    CustomerServiceRecord,
    CustomerServiceRecordCreateResponse,
    CustomerServiceRecordRetrieveResponse,
    CustomerServiceRecordVerifyPhoneNumberCoverageResponse,
)
```

Methods:

- <code title="post /porting/customer_service_records">client.customer_service_records.<a href="./src/telnyx/resources/customer_service_records.py">create</a>(\*\*<a href="src/telnyx/types/customer_service_record_create_params.py">params</a>) -> <a href="./src/telnyx/types/customer_service_record_create_response.py">CustomerServiceRecordCreateResponse</a></code>
- <code title="get /porting/customer_service_records/{customer_service_record_id}">client.customer_service_records.<a href="./src/telnyx/resources/customer_service_records.py">retrieve</a>(customer_service_record_id) -> <a href="./src/telnyx/types/customer_service_record_retrieve_response.py">CustomerServiceRecordRetrieveResponse</a></code>
- <code title="get /porting/customer_service_records">client.customer_service_records.<a href="./src/telnyx/resources/customer_service_records.py">list</a>(\*\*<a href="src/telnyx/types/customer_service_record_list_params.py">params</a>) -> <a href="./src/telnyx/types/customer_service_record.py">SyncDefaultFlatPagination[CustomerServiceRecord]</a></code>
- <code title="post /porting/customer_service_records/phone_number_coverages">client.customer_service_records.<a href="./src/telnyx/resources/customer_service_records.py">verify_phone_number_coverage</a>(\*\*<a href="src/telnyx/types/customer_service_record_verify_phone_number_coverage_params.py">params</a>) -> <a href="./src/telnyx/types/customer_service_record_verify_phone_number_coverage_response.py">CustomerServiceRecordVerifyPhoneNumberCoverageResponse</a></code>

# DetailRecords

Types:

```python
from telnyx.types import DetailRecordListResponse
```

Methods:

- <code title="get /detail_records">client.detail_records.<a href="./src/telnyx/resources/detail_records.py">list</a>(\*\*<a href="src/telnyx/types/detail_record_list_params.py">params</a>) -> <a href="./src/telnyx/types/detail_record_list_response.py">SyncDefaultFlatPagination[DetailRecordListResponse]</a></code>

# DialogflowConnections

Types:

```python
from telnyx.types import DialogflowConnectionResponse
```

Methods:

- <code title="post /dialogflow_connections/{connection_id}">client.dialogflow_connections.<a href="./src/telnyx/resources/dialogflow_connections.py">create</a>(connection_id, \*\*<a href="src/telnyx/types/dialogflow_connection_create_params.py">params</a>) -> <a href="./src/telnyx/types/dialogflow_connection_response.py">DialogflowConnectionResponse</a></code>
- <code title="get /dialogflow_connections/{connection_id}">client.dialogflow_connections.<a href="./src/telnyx/resources/dialogflow_connections.py">retrieve</a>(connection_id) -> <a href="./src/telnyx/types/dialogflow_connection_response.py">DialogflowConnectionResponse</a></code>
- <code title="put /dialogflow_connections/{connection_id}">client.dialogflow_connections.<a href="./src/telnyx/resources/dialogflow_connections.py">update</a>(connection_id, \*\*<a href="src/telnyx/types/dialogflow_connection_update_params.py">params</a>) -> <a href="./src/telnyx/types/dialogflow_connection_response.py">DialogflowConnectionResponse</a></code>
- <code title="delete /dialogflow_connections/{connection_id}">client.dialogflow_connections.<a href="./src/telnyx/resources/dialogflow_connections.py">delete</a>(connection_id) -> None</code>

# DocumentLinks

Types:

```python
from telnyx.types import DocumentLinkListResponse
```

Methods:

- <code title="get /document_links">client.document_links.<a href="./src/telnyx/resources/document_links.py">list</a>(\*\*<a href="src/telnyx/types/document_link_list_params.py">params</a>) -> <a href="./src/telnyx/types/document_link_list_response.py">SyncDefaultFlatPagination[DocumentLinkListResponse]</a></code>

# Documents

Types:

```python
from telnyx.types import (
    DocServiceDocument,
    DocServiceRecord,
    DocumentRetrieveResponse,
    DocumentUpdateResponse,
    DocumentDeleteResponse,
    DocumentGenerateDownloadLinkResponse,
    DocumentUploadResponse,
    DocumentUploadJsonResponse,
)
```

Methods:

- <code title="get /documents/{id}">client.documents.<a href="./src/telnyx/resources/documents.py">retrieve</a>(id) -> <a href="./src/telnyx/types/document_retrieve_response.py">DocumentRetrieveResponse</a></code>
- <code title="patch /documents/{id}">client.documents.<a href="./src/telnyx/resources/documents.py">update</a>(document_id, \*\*<a href="src/telnyx/types/document_update_params.py">params</a>) -> <a href="./src/telnyx/types/document_update_response.py">DocumentUpdateResponse</a></code>
- <code title="get /documents">client.documents.<a href="./src/telnyx/resources/documents.py">list</a>(\*\*<a href="src/telnyx/types/document_list_params.py">params</a>) -> <a href="./src/telnyx/types/doc_service_document.py">SyncDefaultFlatPagination[DocServiceDocument]</a></code>
- <code title="delete /documents/{id}">client.documents.<a href="./src/telnyx/resources/documents.py">delete</a>(id) -> <a href="./src/telnyx/types/document_delete_response.py">DocumentDeleteResponse</a></code>
- <code title="get /documents/{id}/download">client.documents.<a href="./src/telnyx/resources/documents.py">download</a>(id) -> BinaryAPIResponse</code>
- <code title="get /documents/{id}/download_link">client.documents.<a href="./src/telnyx/resources/documents.py">generate_download_link</a>(id) -> <a href="./src/telnyx/types/document_generate_download_link_response.py">DocumentGenerateDownloadLinkResponse</a></code>
- <code title="post /documents?content-type=multipart">client.documents.<a href="./src/telnyx/resources/documents.py">upload</a>(\*\*<a href="src/telnyx/types/document_upload_params.py">params</a>) -> <a href="./src/telnyx/types/document_upload_response.py">DocumentUploadResponse</a></code>
- <code title="post /documents">client.documents.<a href="./src/telnyx/resources/documents.py">upload_json</a>(\*\*<a href="src/telnyx/types/document_upload_json_params.py">params</a>) -> <a href="./src/telnyx/types/document_upload_json_response.py">DocumentUploadJsonResponse</a></code>

# DynamicEmergencyAddresses

Types:

```python
from telnyx.types import (
    DynamicEmergencyAddress,
    DynamicEmergencyAddressCreateResponse,
    DynamicEmergencyAddressRetrieveResponse,
    DynamicEmergencyAddressDeleteResponse,
)
```

Methods:

- <code title="post /dynamic_emergency_addresses">client.dynamic_emergency_addresses.<a href="./src/telnyx/resources/dynamic_emergency_addresses.py">create</a>(\*\*<a href="src/telnyx/types/dynamic_emergency_address_create_params.py">params</a>) -> <a href="./src/telnyx/types/dynamic_emergency_address_create_response.py">DynamicEmergencyAddressCreateResponse</a></code>
- <code title="get /dynamic_emergency_addresses/{id}">client.dynamic_emergency_addresses.<a href="./src/telnyx/resources/dynamic_emergency_addresses.py">retrieve</a>(id) -> <a href="./src/telnyx/types/dynamic_emergency_address_retrieve_response.py">DynamicEmergencyAddressRetrieveResponse</a></code>
- <code title="get /dynamic_emergency_addresses">client.dynamic_emergency_addresses.<a href="./src/telnyx/resources/dynamic_emergency_addresses.py">list</a>(\*\*<a href="src/telnyx/types/dynamic_emergency_address_list_params.py">params</a>) -> <a href="./src/telnyx/types/dynamic_emergency_address.py">SyncDefaultFlatPagination[DynamicEmergencyAddress]</a></code>
- <code title="delete /dynamic_emergency_addresses/{id}">client.dynamic_emergency_addresses.<a href="./src/telnyx/resources/dynamic_emergency_addresses.py">delete</a>(id) -> <a href="./src/telnyx/types/dynamic_emergency_address_delete_response.py">DynamicEmergencyAddressDeleteResponse</a></code>

# DynamicEmergencyEndpoints

Types:

```python
from telnyx.types import (
    DynamicEmergencyEndpoint,
    DynamicEmergencyEndpointCreateResponse,
    DynamicEmergencyEndpointRetrieveResponse,
    DynamicEmergencyEndpointDeleteResponse,
)
```

Methods:

- <code title="post /dynamic_emergency_endpoints">client.dynamic_emergency_endpoints.<a href="./src/telnyx/resources/dynamic_emergency_endpoints.py">create</a>(\*\*<a href="src/telnyx/types/dynamic_emergency_endpoint_create_params.py">params</a>) -> <a href="./src/telnyx/types/dynamic_emergency_endpoint_create_response.py">DynamicEmergencyEndpointCreateResponse</a></code>
- <code title="get /dynamic_emergency_endpoints/{id}">client.dynamic_emergency_endpoints.<a href="./src/telnyx/resources/dynamic_emergency_endpoints.py">retrieve</a>(id) -> <a href="./src/telnyx/types/dynamic_emergency_endpoint_retrieve_response.py">DynamicEmergencyEndpointRetrieveResponse</a></code>
- <code title="get /dynamic_emergency_endpoints">client.dynamic_emergency_endpoints.<a href="./src/telnyx/resources/dynamic_emergency_endpoints.py">list</a>(\*\*<a href="src/telnyx/types/dynamic_emergency_endpoint_list_params.py">params</a>) -> <a href="./src/telnyx/types/dynamic_emergency_endpoint.py">SyncDefaultFlatPagination[DynamicEmergencyEndpoint]</a></code>
- <code title="delete /dynamic_emergency_endpoints/{id}">client.dynamic_emergency_endpoints.<a href="./src/telnyx/resources/dynamic_emergency_endpoints.py">delete</a>(id) -> <a href="./src/telnyx/types/dynamic_emergency_endpoint_delete_response.py">DynamicEmergencyEndpointDeleteResponse</a></code>

# ExternalConnections

Types:

```python
from telnyx.types import (
    ExternalConnection,
    ExternalVoiceIntegrationsPaginationMeta,
    ExternalConnectionCreateResponse,
    ExternalConnectionRetrieveResponse,
    ExternalConnectionUpdateResponse,
    ExternalConnectionDeleteResponse,
    ExternalConnectionUpdateLocationResponse,
)
```

Methods:

- <code title="post /external_connections">client.external_connections.<a href="./src/telnyx/resources/external_connections/external_connections.py">create</a>(\*\*<a href="src/telnyx/types/external_connection_create_params.py">params</a>) -> <a href="./src/telnyx/types/external_connection_create_response.py">ExternalConnectionCreateResponse</a></code>
- <code title="get /external_connections/{id}">client.external_connections.<a href="./src/telnyx/resources/external_connections/external_connections.py">retrieve</a>(id) -> <a href="./src/telnyx/types/external_connection_retrieve_response.py">ExternalConnectionRetrieveResponse</a></code>
- <code title="patch /external_connections/{id}">client.external_connections.<a href="./src/telnyx/resources/external_connections/external_connections.py">update</a>(id, \*\*<a href="src/telnyx/types/external_connection_update_params.py">params</a>) -> <a href="./src/telnyx/types/external_connection_update_response.py">ExternalConnectionUpdateResponse</a></code>
- <code title="get /external_connections">client.external_connections.<a href="./src/telnyx/resources/external_connections/external_connections.py">list</a>(\*\*<a href="src/telnyx/types/external_connection_list_params.py">params</a>) -> <a href="./src/telnyx/types/external_connection.py">SyncDefaultFlatPagination[ExternalConnection]</a></code>
- <code title="delete /external_connections/{id}">client.external_connections.<a href="./src/telnyx/resources/external_connections/external_connections.py">delete</a>(id) -> <a href="./src/telnyx/types/external_connection_delete_response.py">ExternalConnectionDeleteResponse</a></code>
- <code title="patch /external_connections/{id}/locations/{location_id}">client.external_connections.<a href="./src/telnyx/resources/external_connections/external_connections.py">update_location</a>(location_id, \*, id, \*\*<a href="src/telnyx/types/external_connection_update_location_params.py">params</a>) -> <a href="./src/telnyx/types/external_connection_update_location_response.py">ExternalConnectionUpdateLocationResponse</a></code>

## LogMessages

Types:

```python
from telnyx.types.external_connections import (
    LogMessage,
    LogMessageRetrieveResponse,
    LogMessageDismissResponse,
)
```

Methods:

- <code title="get /external_connections/log_messages/{id}">client.external_connections.log_messages.<a href="./src/telnyx/resources/external_connections/log_messages.py">retrieve</a>(id) -> <a href="./src/telnyx/types/external_connections/log_message_retrieve_response.py">LogMessageRetrieveResponse</a></code>
- <code title="get /external_connections/log_messages">client.external_connections.log_messages.<a href="./src/telnyx/resources/external_connections/log_messages.py">list</a>(\*\*<a href="src/telnyx/types/external_connections/log_message_list_params.py">params</a>) -> <a href="./src/telnyx/types/external_connections/log_message.py">SyncDefaultPaginationForLogMessages[LogMessage]</a></code>
- <code title="delete /external_connections/log_messages/{id}">client.external_connections.log_messages.<a href="./src/telnyx/resources/external_connections/log_messages.py">dismiss</a>(id) -> <a href="./src/telnyx/types/external_connections/log_message_dismiss_response.py">LogMessageDismissResponse</a></code>

## CivicAddresses

Types:

```python
from telnyx.types.external_connections import (
    CivicAddress,
    Location,
    CivicAddressRetrieveResponse,
    CivicAddressListResponse,
)
```

Methods:

- <code title="get /external_connections/{id}/civic_addresses/{address_id}">client.external_connections.civic_addresses.<a href="./src/telnyx/resources/external_connections/civic_addresses.py">retrieve</a>(address_id, \*, id) -> <a href="./src/telnyx/types/external_connections/civic_address_retrieve_response.py">CivicAddressRetrieveResponse</a></code>
- <code title="get /external_connections/{id}/civic_addresses">client.external_connections.civic_addresses.<a href="./src/telnyx/resources/external_connections/civic_addresses.py">list</a>(id, \*\*<a href="src/telnyx/types/external_connections/civic_address_list_params.py">params</a>) -> <a href="./src/telnyx/types/external_connections/civic_address_list_response.py">CivicAddressListResponse</a></code>

## PhoneNumbers

Types:

```python
from telnyx.types.external_connections import (
    ExternalConnectionPhoneNumber,
    PhoneNumberRetrieveResponse,
    PhoneNumberUpdateResponse,
)
```

Methods:

- <code title="get /external_connections/{id}/phone_numbers/{phone_number_id}">client.external_connections.phone_numbers.<a href="./src/telnyx/resources/external_connections/phone_numbers.py">retrieve</a>(phone_number_id, \*, id) -> <a href="./src/telnyx/types/external_connections/phone_number_retrieve_response.py">PhoneNumberRetrieveResponse</a></code>
- <code title="patch /external_connections/{id}/phone_numbers/{phone_number_id}">client.external_connections.phone_numbers.<a href="./src/telnyx/resources/external_connections/phone_numbers.py">update</a>(phone_number_id, \*, id, \*\*<a href="src/telnyx/types/external_connections/phone_number_update_params.py">params</a>) -> <a href="./src/telnyx/types/external_connections/phone_number_update_response.py">PhoneNumberUpdateResponse</a></code>
- <code title="get /external_connections/{id}/phone_numbers">client.external_connections.phone_numbers.<a href="./src/telnyx/resources/external_connections/phone_numbers.py">list</a>(id, \*\*<a href="src/telnyx/types/external_connections/phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/external_connections/external_connection_phone_number.py">SyncDefaultFlatPagination[ExternalConnectionPhoneNumber]</a></code>

## Releases

Types:

```python
from telnyx.types.external_connections import Release, TnReleaseEntry, ReleaseRetrieveResponse
```

Methods:

- <code title="get /external_connections/{id}/releases/{release_id}">client.external_connections.releases.<a href="./src/telnyx/resources/external_connections/releases.py">retrieve</a>(release_id, \*, id) -> <a href="./src/telnyx/types/external_connections/release_retrieve_response.py">ReleaseRetrieveResponse</a></code>
- <code title="get /external_connections/{id}/releases">client.external_connections.releases.<a href="./src/telnyx/resources/external_connections/releases.py">list</a>(id, \*\*<a href="src/telnyx/types/external_connections/release_list_params.py">params</a>) -> <a href="./src/telnyx/types/external_connections/release.py">SyncDefaultFlatPagination[Release]</a></code>

## Uploads

Types:

```python
from telnyx.types.external_connections import (
    TnUploadEntry,
    Upload,
    UploadCreateResponse,
    UploadRetrieveResponse,
    UploadPendingCountResponse,
    UploadRefreshStatusResponse,
    UploadRetryResponse,
)
```

Methods:

- <code title="post /external_connections/{id}/uploads">client.external_connections.uploads.<a href="./src/telnyx/resources/external_connections/uploads.py">create</a>(id, \*\*<a href="src/telnyx/types/external_connections/upload_create_params.py">params</a>) -> <a href="./src/telnyx/types/external_connections/upload_create_response.py">UploadCreateResponse</a></code>
- <code title="get /external_connections/{id}/uploads/{ticket_id}">client.external_connections.uploads.<a href="./src/telnyx/resources/external_connections/uploads.py">retrieve</a>(ticket_id, \*, id) -> <a href="./src/telnyx/types/external_connections/upload_retrieve_response.py">UploadRetrieveResponse</a></code>
- <code title="get /external_connections/{id}/uploads">client.external_connections.uploads.<a href="./src/telnyx/resources/external_connections/uploads.py">list</a>(id, \*\*<a href="src/telnyx/types/external_connections/upload_list_params.py">params</a>) -> <a href="./src/telnyx/types/external_connections/upload.py">SyncDefaultFlatPagination[Upload]</a></code>
- <code title="get /external_connections/{id}/uploads/status">client.external_connections.uploads.<a href="./src/telnyx/resources/external_connections/uploads.py">pending_count</a>(id) -> <a href="./src/telnyx/types/external_connections/upload_pending_count_response.py">UploadPendingCountResponse</a></code>
- <code title="post /external_connections/{id}/uploads/refresh">client.external_connections.uploads.<a href="./src/telnyx/resources/external_connections/uploads.py">refresh_status</a>(id) -> <a href="./src/telnyx/types/external_connections/upload_refresh_status_response.py">UploadRefreshStatusResponse</a></code>
- <code title="post /external_connections/{id}/uploads/{ticket_id}/retry">client.external_connections.uploads.<a href="./src/telnyx/resources/external_connections/uploads.py">retry</a>(ticket_id, \*, id) -> <a href="./src/telnyx/types/external_connections/upload_retry_response.py">UploadRetryResponse</a></code>

# FaxApplications

Types:

```python
from telnyx.types import (
    FaxApplication,
    FaxApplicationCreateResponse,
    FaxApplicationRetrieveResponse,
    FaxApplicationUpdateResponse,
    FaxApplicationDeleteResponse,
)
```

Methods:

- <code title="post /fax_applications">client.fax_applications.<a href="./src/telnyx/resources/fax_applications.py">create</a>(\*\*<a href="src/telnyx/types/fax_application_create_params.py">params</a>) -> <a href="./src/telnyx/types/fax_application_create_response.py">FaxApplicationCreateResponse</a></code>
- <code title="get /fax_applications/{id}">client.fax_applications.<a href="./src/telnyx/resources/fax_applications.py">retrieve</a>(id) -> <a href="./src/telnyx/types/fax_application_retrieve_response.py">FaxApplicationRetrieveResponse</a></code>
- <code title="patch /fax_applications/{id}">client.fax_applications.<a href="./src/telnyx/resources/fax_applications.py">update</a>(id, \*\*<a href="src/telnyx/types/fax_application_update_params.py">params</a>) -> <a href="./src/telnyx/types/fax_application_update_response.py">FaxApplicationUpdateResponse</a></code>
- <code title="get /fax_applications">client.fax_applications.<a href="./src/telnyx/resources/fax_applications.py">list</a>(\*\*<a href="src/telnyx/types/fax_application_list_params.py">params</a>) -> <a href="./src/telnyx/types/fax_application.py">SyncDefaultFlatPagination[FaxApplication]</a></code>
- <code title="delete /fax_applications/{id}">client.fax_applications.<a href="./src/telnyx/resources/fax_applications.py">delete</a>(id) -> <a href="./src/telnyx/types/fax_application_delete_response.py">FaxApplicationDeleteResponse</a></code>

# Faxes

Types:

```python
from telnyx.types import Fax, Quality, FaxCreateResponse, FaxRetrieveResponse
```

Methods:

- <code title="post /faxes">client.faxes.<a href="./src/telnyx/resources/faxes/faxes.py">create</a>(\*\*<a href="src/telnyx/types/fax_create_params.py">params</a>) -> <a href="./src/telnyx/types/fax_create_response.py">FaxCreateResponse</a></code>
- <code title="get /faxes/{id}">client.faxes.<a href="./src/telnyx/resources/faxes/faxes.py">retrieve</a>(id) -> <a href="./src/telnyx/types/fax_retrieve_response.py">FaxRetrieveResponse</a></code>
- <code title="get /faxes">client.faxes.<a href="./src/telnyx/resources/faxes/faxes.py">list</a>(\*\*<a href="src/telnyx/types/fax_list_params.py">params</a>) -> <a href="./src/telnyx/types/fax.py">SyncDefaultFlatPagination[Fax]</a></code>
- <code title="delete /faxes/{id}">client.faxes.<a href="./src/telnyx/resources/faxes/faxes.py">delete</a>(id) -> None</code>

## Actions

Types:

```python
from telnyx.types.faxes import ActionCancelResponse, ActionRefreshResponse
```

Methods:

- <code title="post /faxes/{id}/actions/cancel">client.faxes.actions.<a href="./src/telnyx/resources/faxes/actions.py">cancel</a>(id) -> <a href="./src/telnyx/types/faxes/action_cancel_response.py">ActionCancelResponse</a></code>
- <code title="post /faxes/{id}/actions/refresh">client.faxes.actions.<a href="./src/telnyx/resources/faxes/actions.py">refresh</a>(id) -> <a href="./src/telnyx/types/faxes/action_refresh_response.py">ActionRefreshResponse</a></code>

# FqdnConnections

Types:

```python
from telnyx.types import (
    FqdnConnection,
    InboundFqdn,
    OutboundFqdn,
    TransportProtocol,
    WebhookAPIVersion,
    FqdnConnectionCreateResponse,
    FqdnConnectionRetrieveResponse,
    FqdnConnectionUpdateResponse,
    FqdnConnectionDeleteResponse,
)
```

Methods:

- <code title="post /fqdn_connections">client.fqdn_connections.<a href="./src/telnyx/resources/fqdn_connections/fqdn_connections.py">create</a>(\*\*<a href="src/telnyx/types/fqdn_connection_create_params.py">params</a>) -> <a href="./src/telnyx/types/fqdn_connection_create_response.py">FqdnConnectionCreateResponse</a></code>
- <code title="get /fqdn_connections/{id}">client.fqdn_connections.<a href="./src/telnyx/resources/fqdn_connections/fqdn_connections.py">retrieve</a>(id) -> <a href="./src/telnyx/types/fqdn_connection_retrieve_response.py">FqdnConnectionRetrieveResponse</a></code>
- <code title="patch /fqdn_connections/{id}">client.fqdn_connections.<a href="./src/telnyx/resources/fqdn_connections/fqdn_connections.py">update</a>(id, \*\*<a href="src/telnyx/types/fqdn_connection_update_params.py">params</a>) -> <a href="./src/telnyx/types/fqdn_connection_update_response.py">FqdnConnectionUpdateResponse</a></code>
- <code title="get /fqdn_connections">client.fqdn_connections.<a href="./src/telnyx/resources/fqdn_connections/fqdn_connections.py">list</a>(\*\*<a href="src/telnyx/types/fqdn_connection_list_params.py">params</a>) -> <a href="./src/telnyx/types/fqdn_connection.py">SyncDefaultFlatPagination[FqdnConnection]</a></code>
- <code title="delete /fqdn_connections/{id}">client.fqdn_connections.<a href="./src/telnyx/resources/fqdn_connections/fqdn_connections.py">delete</a>(id) -> <a href="./src/telnyx/types/fqdn_connection_delete_response.py">FqdnConnectionDeleteResponse</a></code>

## FqdnAuthentication

Types:

```python
from telnyx.types.fqdn_connections import (
    FqdnAuthentication,
    FqdnAuthenticationListResponse,
    FqdnAuthenticationPatchAllResponse,
)
```

Methods:

- <code title="get /fqdn_connections/{fqdn_connection_id}/fqdn_authentication">client.fqdn_connections.fqdn_authentication.<a href="./src/telnyx/resources/fqdn_connections/fqdn_authentication.py">list</a>(fqdn_connection_id) -> <a href="./src/telnyx/types/fqdn_connections/fqdn_authentication_list_response.py">FqdnAuthenticationListResponse</a></code>
- <code title="patch /fqdn_connections/{fqdn_connection_id}/fqdn_authentication">client.fqdn_connections.fqdn_authentication.<a href="./src/telnyx/resources/fqdn_connections/fqdn_authentication.py">patch_all</a>(fqdn_connection_id, \*\*<a href="src/telnyx/types/fqdn_connections/fqdn_authentication_patch_all_params.py">params</a>) -> <a href="./src/telnyx/types/fqdn_connections/fqdn_authentication_patch_all_response.py">FqdnAuthenticationPatchAllResponse</a></code>

# Fqdns

Types:

```python
from telnyx.types import (
    Fqdn,
    FqdnCreateResponse,
    FqdnRetrieveResponse,
    FqdnUpdateResponse,
    FqdnDeleteResponse,
)
```

Methods:

- <code title="post /fqdns">client.fqdns.<a href="./src/telnyx/resources/fqdns.py">create</a>(\*\*<a href="src/telnyx/types/fqdn_create_params.py">params</a>) -> <a href="./src/telnyx/types/fqdn_create_response.py">FqdnCreateResponse</a></code>
- <code title="get /fqdns/{id}">client.fqdns.<a href="./src/telnyx/resources/fqdns.py">retrieve</a>(id) -> <a href="./src/telnyx/types/fqdn_retrieve_response.py">FqdnRetrieveResponse</a></code>
- <code title="patch /fqdns/{id}">client.fqdns.<a href="./src/telnyx/resources/fqdns.py">update</a>(id, \*\*<a href="src/telnyx/types/fqdn_update_params.py">params</a>) -> <a href="./src/telnyx/types/fqdn_update_response.py">FqdnUpdateResponse</a></code>
- <code title="get /fqdns">client.fqdns.<a href="./src/telnyx/resources/fqdns.py">list</a>(\*\*<a href="src/telnyx/types/fqdn_list_params.py">params</a>) -> <a href="./src/telnyx/types/fqdn.py">SyncDefaultFlatPagination[Fqdn]</a></code>
- <code title="delete /fqdns/{id}">client.fqdns.<a href="./src/telnyx/resources/fqdns.py">delete</a>(id) -> <a href="./src/telnyx/types/fqdn_delete_response.py">FqdnDeleteResponse</a></code>

# GlobalIPAllowedPorts

Types:

```python
from telnyx.types import GlobalIPAllowedPortListResponse
```

Methods:

- <code title="get /global_ip_allowed_ports">client.global_ip_allowed_ports.<a href="./src/telnyx/resources/global_ip_allowed_ports.py">list</a>() -> <a href="./src/telnyx/types/global_ip_allowed_port_list_response.py">GlobalIPAllowedPortListResponse</a></code>

# GlobalIPAssignments

Types:

```python
from telnyx.types import (
    GlobalIPAssignment,
    Record,
    GlobalIPAssignmentCreateResponse,
    GlobalIPAssignmentRetrieveResponse,
    GlobalIPAssignmentUpdateResponse,
    GlobalIPAssignmentDeleteResponse,
)
```

Methods:

- <code title="post /global_ip_assignments">client.global_ip_assignments.<a href="./src/telnyx/resources/global_ip_assignments.py">create</a>() -> <a href="./src/telnyx/types/global_ip_assignment_create_response.py">GlobalIPAssignmentCreateResponse</a></code>
- <code title="get /global_ip_assignments/{id}">client.global_ip_assignments.<a href="./src/telnyx/resources/global_ip_assignments.py">retrieve</a>(id) -> <a href="./src/telnyx/types/global_ip_assignment_retrieve_response.py">GlobalIPAssignmentRetrieveResponse</a></code>
- <code title="patch /global_ip_assignments/{id}">client.global_ip_assignments.<a href="./src/telnyx/resources/global_ip_assignments.py">update</a>(global_ip_assignment_id, \*\*<a href="src/telnyx/types/global_ip_assignment_update_params.py">params</a>) -> <a href="./src/telnyx/types/global_ip_assignment_update_response.py">GlobalIPAssignmentUpdateResponse</a></code>
- <code title="get /global_ip_assignments">client.global_ip_assignments.<a href="./src/telnyx/resources/global_ip_assignments.py">list</a>(\*\*<a href="src/telnyx/types/global_ip_assignment_list_params.py">params</a>) -> <a href="./src/telnyx/types/global_ip_assignment.py">SyncDefaultFlatPagination[GlobalIPAssignment]</a></code>
- <code title="delete /global_ip_assignments/{id}">client.global_ip_assignments.<a href="./src/telnyx/resources/global_ip_assignments.py">delete</a>(id) -> <a href="./src/telnyx/types/global_ip_assignment_delete_response.py">GlobalIPAssignmentDeleteResponse</a></code>

# GlobalIPAssignmentsUsage

Types:

```python
from telnyx.types import GlobalIPAssignmentsUsageRetrieveResponse
```

Methods:

- <code title="get /global_ip_assignments/usage">client.global_ip_assignments_usage.<a href="./src/telnyx/resources/global_ip_assignments_usage.py">retrieve</a>(\*\*<a href="src/telnyx/types/global_ip_assignments_usage_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/global_ip_assignments_usage_retrieve_response.py">GlobalIPAssignmentsUsageRetrieveResponse</a></code>

# GlobalIPHealthCheckTypes

Types:

```python
from telnyx.types import GlobalIPHealthCheckTypeListResponse
```

Methods:

- <code title="get /global_ip_health_check_types">client.global_ip_health_check_types.<a href="./src/telnyx/resources/global_ip_health_check_types.py">list</a>() -> <a href="./src/telnyx/types/global_ip_health_check_type_list_response.py">GlobalIPHealthCheckTypeListResponse</a></code>

# GlobalIPHealthChecks

Types:

```python
from telnyx.types import (
    GlobalIPHealthCheck,
    GlobalIPHealthCheckCreateResponse,
    GlobalIPHealthCheckRetrieveResponse,
    GlobalIPHealthCheckDeleteResponse,
)
```

Methods:

- <code title="post /global_ip_health_checks">client.global_ip_health_checks.<a href="./src/telnyx/resources/global_ip_health_checks.py">create</a>(\*\*<a href="src/telnyx/types/global_ip_health_check_create_params.py">params</a>) -> <a href="./src/telnyx/types/global_ip_health_check_create_response.py">GlobalIPHealthCheckCreateResponse</a></code>
- <code title="get /global_ip_health_checks/{id}">client.global_ip_health_checks.<a href="./src/telnyx/resources/global_ip_health_checks.py">retrieve</a>(id) -> <a href="./src/telnyx/types/global_ip_health_check_retrieve_response.py">GlobalIPHealthCheckRetrieveResponse</a></code>
- <code title="get /global_ip_health_checks">client.global_ip_health_checks.<a href="./src/telnyx/resources/global_ip_health_checks.py">list</a>(\*\*<a href="src/telnyx/types/global_ip_health_check_list_params.py">params</a>) -> <a href="./src/telnyx/types/global_ip_health_check.py">SyncDefaultFlatPagination[GlobalIPHealthCheck]</a></code>
- <code title="delete /global_ip_health_checks/{id}">client.global_ip_health_checks.<a href="./src/telnyx/resources/global_ip_health_checks.py">delete</a>(id) -> <a href="./src/telnyx/types/global_ip_health_check_delete_response.py">GlobalIPHealthCheckDeleteResponse</a></code>

# GlobalIPLatency

Types:

```python
from telnyx.types import GlobalIPLatencyRetrieveResponse
```

Methods:

- <code title="get /global_ip_latency">client.global_ip_latency.<a href="./src/telnyx/resources/global_ip_latency.py">retrieve</a>(\*\*<a href="src/telnyx/types/global_ip_latency_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/global_ip_latency_retrieve_response.py">GlobalIPLatencyRetrieveResponse</a></code>

# GlobalIPProtocols

Types:

```python
from telnyx.types import GlobalIPProtocolListResponse
```

Methods:

- <code title="get /global_ip_protocols">client.global_ip_protocols.<a href="./src/telnyx/resources/global_ip_protocols.py">list</a>() -> <a href="./src/telnyx/types/global_ip_protocol_list_response.py">GlobalIPProtocolListResponse</a></code>

# GlobalIPs

Types:

```python
from telnyx.types import (
    GlobalIP,
    GlobalIPCreateResponse,
    GlobalIPRetrieveResponse,
    GlobalIPDeleteResponse,
)
```

Methods:

- <code title="post /global_ips">client.global_ips.<a href="./src/telnyx/resources/global_ips.py">create</a>(\*\*<a href="src/telnyx/types/global_ip_create_params.py">params</a>) -> <a href="./src/telnyx/types/global_ip_create_response.py">GlobalIPCreateResponse</a></code>
- <code title="get /global_ips/{id}">client.global_ips.<a href="./src/telnyx/resources/global_ips.py">retrieve</a>(id) -> <a href="./src/telnyx/types/global_ip_retrieve_response.py">GlobalIPRetrieveResponse</a></code>
- <code title="get /global_ips">client.global_ips.<a href="./src/telnyx/resources/global_ips.py">list</a>(\*\*<a href="src/telnyx/types/global_ip_list_params.py">params</a>) -> <a href="./src/telnyx/types/global_ip.py">SyncDefaultFlatPagination[GlobalIP]</a></code>
- <code title="delete /global_ips/{id}">client.global_ips.<a href="./src/telnyx/resources/global_ips.py">delete</a>(id) -> <a href="./src/telnyx/types/global_ip_delete_response.py">GlobalIPDeleteResponse</a></code>

# InboundChannels

Types:

```python
from telnyx.types import InboundChannelUpdateResponse, InboundChannelListResponse
```

Methods:

- <code title="patch /inbound_channels">client.inbound_channels.<a href="./src/telnyx/resources/inbound_channels.py">update</a>(\*\*<a href="src/telnyx/types/inbound_channel_update_params.py">params</a>) -> <a href="./src/telnyx/types/inbound_channel_update_response.py">InboundChannelUpdateResponse</a></code>
- <code title="get /inbound_channels">client.inbound_channels.<a href="./src/telnyx/resources/inbound_channels.py">list</a>() -> <a href="./src/telnyx/types/inbound_channel_list_response.py">InboundChannelListResponse</a></code>

# IntegrationSecrets

Types:

```python
from telnyx.types import IntegrationSecret, IntegrationSecretCreateResponse
```

Methods:

- <code title="post /integration_secrets">client.integration_secrets.<a href="./src/telnyx/resources/integration_secrets.py">create</a>(\*\*<a href="src/telnyx/types/integration_secret_create_params.py">params</a>) -> <a href="./src/telnyx/types/integration_secret_create_response.py">IntegrationSecretCreateResponse</a></code>
- <code title="get /integration_secrets">client.integration_secrets.<a href="./src/telnyx/resources/integration_secrets.py">list</a>(\*\*<a href="src/telnyx/types/integration_secret_list_params.py">params</a>) -> <a href="./src/telnyx/types/integration_secret.py">SyncDefaultFlatPagination[IntegrationSecret]</a></code>
- <code title="delete /integration_secrets/{id}">client.integration_secrets.<a href="./src/telnyx/resources/integration_secrets.py">delete</a>(id) -> None</code>

# InventoryCoverage

Types:

```python
from telnyx.types import InventoryCoverageListResponse
```

Methods:

- <code title="get /inventory_coverage">client.inventory_coverage.<a href="./src/telnyx/resources/inventory_coverage.py">list</a>(\*\*<a href="src/telnyx/types/inventory_coverage_list_params.py">params</a>) -> <a href="./src/telnyx/types/inventory_coverage_list_response.py">InventoryCoverageListResponse</a></code>

# Invoices

Types:

```python
from telnyx.types import InvoiceRetrieveResponse, InvoiceListResponse
```

Methods:

- <code title="get /invoices/{id}">client.invoices.<a href="./src/telnyx/resources/invoices.py">retrieve</a>(id, \*\*<a href="src/telnyx/types/invoice_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/invoice_retrieve_response.py">InvoiceRetrieveResponse</a></code>
- <code title="get /invoices">client.invoices.<a href="./src/telnyx/resources/invoices.py">list</a>(\*\*<a href="src/telnyx/types/invoice_list_params.py">params</a>) -> <a href="./src/telnyx/types/invoice_list_response.py">SyncDefaultFlatPagination[InvoiceListResponse]</a></code>

# IPConnections

Types:

```python
from telnyx.types import (
    InboundIP,
    IPConnection,
    OutboundIP,
    IPConnectionCreateResponse,
    IPConnectionRetrieveResponse,
    IPConnectionUpdateResponse,
    IPConnectionDeleteResponse,
)
```

Methods:

- <code title="post /ip_connections">client.ip_connections.<a href="./src/telnyx/resources/ip_connections.py">create</a>(\*\*<a href="src/telnyx/types/ip_connection_create_params.py">params</a>) -> <a href="./src/telnyx/types/ip_connection_create_response.py">IPConnectionCreateResponse</a></code>
- <code title="get /ip_connections/{id}">client.ip_connections.<a href="./src/telnyx/resources/ip_connections.py">retrieve</a>(id) -> <a href="./src/telnyx/types/ip_connection_retrieve_response.py">IPConnectionRetrieveResponse</a></code>
- <code title="patch /ip_connections/{id}">client.ip_connections.<a href="./src/telnyx/resources/ip_connections.py">update</a>(id, \*\*<a href="src/telnyx/types/ip_connection_update_params.py">params</a>) -> <a href="./src/telnyx/types/ip_connection_update_response.py">IPConnectionUpdateResponse</a></code>
- <code title="get /ip_connections">client.ip_connections.<a href="./src/telnyx/resources/ip_connections.py">list</a>(\*\*<a href="src/telnyx/types/ip_connection_list_params.py">params</a>) -> <a href="./src/telnyx/types/ip_connection.py">SyncDefaultFlatPagination[IPConnection]</a></code>
- <code title="delete /ip_connections/{id}">client.ip_connections.<a href="./src/telnyx/resources/ip_connections.py">delete</a>(id) -> <a href="./src/telnyx/types/ip_connection_delete_response.py">IPConnectionDeleteResponse</a></code>

# IPs

Types:

```python
from telnyx.types import (
    IP,
    IPCreateResponse,
    IPRetrieveResponse,
    IPUpdateResponse,
    IPDeleteResponse,
)
```

Methods:

- <code title="post /ips">client.ips.<a href="./src/telnyx/resources/ips.py">create</a>(\*\*<a href="src/telnyx/types/ip_create_params.py">params</a>) -> <a href="./src/telnyx/types/ip_create_response.py">IPCreateResponse</a></code>
- <code title="get /ips/{id}">client.ips.<a href="./src/telnyx/resources/ips.py">retrieve</a>(id) -> <a href="./src/telnyx/types/ip_retrieve_response.py">IPRetrieveResponse</a></code>
- <code title="patch /ips/{id}">client.ips.<a href="./src/telnyx/resources/ips.py">update</a>(id, \*\*<a href="src/telnyx/types/ip_update_params.py">params</a>) -> <a href="./src/telnyx/types/ip_update_response.py">IPUpdateResponse</a></code>
- <code title="get /ips">client.ips.<a href="./src/telnyx/resources/ips.py">list</a>(\*\*<a href="src/telnyx/types/ip_list_params.py">params</a>) -> <a href="./src/telnyx/types/ip.py">SyncDefaultFlatPagination[IP]</a></code>
- <code title="delete /ips/{id}">client.ips.<a href="./src/telnyx/resources/ips.py">delete</a>(id) -> <a href="./src/telnyx/types/ip_delete_response.py">IPDeleteResponse</a></code>

# LedgerBillingGroupReports

Types:

```python
from telnyx.types import (
    LedgerBillingGroupReport,
    LedgerBillingGroupReportCreateResponse,
    LedgerBillingGroupReportRetrieveResponse,
)
```

Methods:

- <code title="post /ledger_billing_group_reports">client.ledger_billing_group_reports.<a href="./src/telnyx/resources/ledger_billing_group_reports.py">create</a>(\*\*<a href="src/telnyx/types/ledger_billing_group_report_create_params.py">params</a>) -> <a href="./src/telnyx/types/ledger_billing_group_report_create_response.py">LedgerBillingGroupReportCreateResponse</a></code>
- <code title="get /ledger_billing_group_reports/{id}">client.ledger_billing_group_reports.<a href="./src/telnyx/resources/ledger_billing_group_reports.py">retrieve</a>(id) -> <a href="./src/telnyx/types/ledger_billing_group_report_retrieve_response.py">LedgerBillingGroupReportRetrieveResponse</a></code>

# List

Types:

```python
from telnyx.types import ListRetrieveAllResponse, ListRetrieveByZoneResponse
```

Methods:

- <code title="get /list">client.list.<a href="./src/telnyx/resources/list.py">retrieve_all</a>() -> <a href="./src/telnyx/types/list_retrieve_all_response.py">ListRetrieveAllResponse</a></code>
- <code title="get /list/{channel_zone_id}">client.list.<a href="./src/telnyx/resources/list.py">retrieve_by_zone</a>(channel_zone_id) -> <a href="./src/telnyx/types/list_retrieve_by_zone_response.py">ListRetrieveByZoneResponse</a></code>

# ManagedAccounts

Types:

```python
from telnyx.types import (
    ManagedAccount,
    ManagedAccountBalance,
    ManagedAccountCreateResponse,
    ManagedAccountRetrieveResponse,
    ManagedAccountUpdateResponse,
    ManagedAccountListResponse,
    ManagedAccountGetAllocatableGlobalOutboundChannelsResponse,
    ManagedAccountUpdateGlobalChannelLimitResponse,
)
```

Methods:

- <code title="post /managed_accounts">client.managed_accounts.<a href="./src/telnyx/resources/managed_accounts/managed_accounts.py">create</a>(\*\*<a href="src/telnyx/types/managed_account_create_params.py">params</a>) -> <a href="./src/telnyx/types/managed_account_create_response.py">ManagedAccountCreateResponse</a></code>
- <code title="get /managed_accounts/{id}">client.managed_accounts.<a href="./src/telnyx/resources/managed_accounts/managed_accounts.py">retrieve</a>(id) -> <a href="./src/telnyx/types/managed_account_retrieve_response.py">ManagedAccountRetrieveResponse</a></code>
- <code title="patch /managed_accounts/{id}">client.managed_accounts.<a href="./src/telnyx/resources/managed_accounts/managed_accounts.py">update</a>(id, \*\*<a href="src/telnyx/types/managed_account_update_params.py">params</a>) -> <a href="./src/telnyx/types/managed_account_update_response.py">ManagedAccountUpdateResponse</a></code>
- <code title="get /managed_accounts">client.managed_accounts.<a href="./src/telnyx/resources/managed_accounts/managed_accounts.py">list</a>(\*\*<a href="src/telnyx/types/managed_account_list_params.py">params</a>) -> <a href="./src/telnyx/types/managed_account_list_response.py">SyncDefaultFlatPagination[ManagedAccountListResponse]</a></code>
- <code title="get /managed_accounts/allocatable_global_outbound_channels">client.managed_accounts.<a href="./src/telnyx/resources/managed_accounts/managed_accounts.py">get_allocatable_global_outbound_channels</a>() -> <a href="./src/telnyx/types/managed_account_get_allocatable_global_outbound_channels_response.py">ManagedAccountGetAllocatableGlobalOutboundChannelsResponse</a></code>
- <code title="patch /managed_accounts/{id}/update_global_channel_limit">client.managed_accounts.<a href="./src/telnyx/resources/managed_accounts/managed_accounts.py">update_global_channel_limit</a>(id, \*\*<a href="src/telnyx/types/managed_account_update_global_channel_limit_params.py">params</a>) -> <a href="./src/telnyx/types/managed_account_update_global_channel_limit_response.py">ManagedAccountUpdateGlobalChannelLimitResponse</a></code>

## Actions

Types:

```python
from telnyx.types.managed_accounts import ActionDisableResponse, ActionEnableResponse
```

Methods:

- <code title="post /managed_accounts/{id}/actions/disable">client.managed_accounts.actions.<a href="./src/telnyx/resources/managed_accounts/actions.py">disable</a>(id) -> <a href="./src/telnyx/types/managed_accounts/action_disable_response.py">ActionDisableResponse</a></code>
- <code title="post /managed_accounts/{id}/actions/enable">client.managed_accounts.actions.<a href="./src/telnyx/resources/managed_accounts/actions.py">enable</a>(id, \*\*<a href="src/telnyx/types/managed_accounts/action_enable_params.py">params</a>) -> <a href="./src/telnyx/types/managed_accounts/action_enable_response.py">ActionEnableResponse</a></code>

# Media

Types:

```python
from telnyx.types import (
    MediaResource,
    MediaRetrieveResponse,
    MediaUpdateResponse,
    MediaListResponse,
    MediaUploadResponse,
)
```

Methods:

- <code title="get /media/{media_name}">client.media.<a href="./src/telnyx/resources/media.py">retrieve</a>(media_name) -> <a href="./src/telnyx/types/media_retrieve_response.py">MediaRetrieveResponse</a></code>
- <code title="put /media/{media_name}">client.media.<a href="./src/telnyx/resources/media.py">update</a>(media_name, \*\*<a href="src/telnyx/types/media_update_params.py">params</a>) -> <a href="./src/telnyx/types/media_update_response.py">MediaUpdateResponse</a></code>
- <code title="get /media">client.media.<a href="./src/telnyx/resources/media.py">list</a>(\*\*<a href="src/telnyx/types/media_list_params.py">params</a>) -> <a href="./src/telnyx/types/media_list_response.py">MediaListResponse</a></code>
- <code title="delete /media/{media_name}">client.media.<a href="./src/telnyx/resources/media.py">delete</a>(media_name) -> None</code>
- <code title="get /media/{media_name}/download">client.media.<a href="./src/telnyx/resources/media.py">download</a>(media_name) -> BinaryAPIResponse</code>
- <code title="post /media">client.media.<a href="./src/telnyx/resources/media.py">upload</a>(\*\*<a href="src/telnyx/types/media_upload_params.py">params</a>) -> <a href="./src/telnyx/types/media_upload_response.py">MediaUploadResponse</a></code>

# Messages

Types:

```python
from telnyx.types import (
    MessagingError0b38e7044b,
    MessagingInboundMessagePayload,
    MessagingOutboundMessagePayload,
    OutboundMessagePayload,
    RcsAgentMessage,
    RcsCardContent,
    RcsContentInfo,
    RcsSuggestion,
    RcsToItem,
    WhatsappContact,
    WhatsappInteractive,
    WhatsappLocation,
    WhatsappMedia,
    WhatsappMessageContent,
    WhatsappReaction,
    MessageRetrieveResponse,
    MessageCancelScheduledResponse,
    MessageRetrieveGroupMessagesResponse,
    MessageSendResponse,
    MessageSendGroupMmsResponse,
    MessageSendLongCodeResponse,
    MessageSendNumberPoolResponse,
    MessageSendShortCodeResponse,
    MessageSendWithAlphanumericSenderResponse,
    MessageWhatsappResponse,
)
```

Methods:

- <code title="get /messages/{id}">client.messages.<a href="./src/telnyx/resources/messages/messages.py">retrieve</a>(id) -> <a href="./src/telnyx/types/message_retrieve_response.py">MessageRetrieveResponse</a></code>
- <code title="delete /messages/{id}">client.messages.<a href="./src/telnyx/resources/messages/messages.py">cancel_scheduled</a>(id) -> <a href="./src/telnyx/types/message_cancel_scheduled_response.py">MessageCancelScheduledResponse</a></code>
- <code title="get /messages/group/{message_id}">client.messages.<a href="./src/telnyx/resources/messages/messages.py">retrieve_group_messages</a>(message_id) -> <a href="./src/telnyx/types/message_retrieve_group_messages_response.py">MessageRetrieveGroupMessagesResponse</a></code>
- <code title="post /messages">client.messages.<a href="./src/telnyx/resources/messages/messages.py">send</a>(\*\*<a href="src/telnyx/types/message_send_params.py">params</a>) -> <a href="./src/telnyx/types/message_send_response.py">MessageSendResponse</a></code>
- <code title="post /messages/group_mms">client.messages.<a href="./src/telnyx/resources/messages/messages.py">send_group_mms</a>(\*\*<a href="src/telnyx/types/message_send_group_mms_params.py">params</a>) -> <a href="./src/telnyx/types/message_send_group_mms_response.py">MessageSendGroupMmsResponse</a></code>
- <code title="post /messages/long_code">client.messages.<a href="./src/telnyx/resources/messages/messages.py">send_long_code</a>(\*\*<a href="src/telnyx/types/message_send_long_code_params.py">params</a>) -> <a href="./src/telnyx/types/message_send_long_code_response.py">MessageSendLongCodeResponse</a></code>
- <code title="post /messages/number_pool">client.messages.<a href="./src/telnyx/resources/messages/messages.py">send_number_pool</a>(\*\*<a href="src/telnyx/types/message_send_number_pool_params.py">params</a>) -> <a href="./src/telnyx/types/message_send_number_pool_response.py">MessageSendNumberPoolResponse</a></code>
- <code title="post /messages/short_code">client.messages.<a href="./src/telnyx/resources/messages/messages.py">send_short_code</a>(\*\*<a href="src/telnyx/types/message_send_short_code_params.py">params</a>) -> <a href="./src/telnyx/types/message_send_short_code_response.py">MessageSendShortCodeResponse</a></code>
- <code title="post /messages/alphanumeric_sender_id">client.messages.<a href="./src/telnyx/resources/messages/messages.py">send_with_alphanumeric_sender</a>(\*\*<a href="src/telnyx/types/message_send_with_alphanumeric_sender_params.py">params</a>) -> <a href="./src/telnyx/types/message_send_with_alphanumeric_sender_response.py">MessageSendWithAlphanumericSenderResponse</a></code>
- <code title="post /messages/whatsapp">client.messages.<a href="./src/telnyx/resources/messages/messages.py">whatsapp</a>(\*\*<a href="src/telnyx/types/message_whatsapp_params.py">params</a>) -> <a href="./src/telnyx/types/message_whatsapp_response.py">MessageWhatsappResponse</a></code>

## Rcs

Types:

```python
from telnyx.types.messages import RcGenerateDeeplinkResponse, RcSendResponse
```

Methods:

- <code title="get /messages/rcs/deeplinks/{agent_id}">client.messages.rcs.<a href="./src/telnyx/resources/messages/rcs.py">generate_deeplink</a>(agent_id, \*\*<a href="src/telnyx/types/messages/rc_generate_deeplink_params.py">params</a>) -> <a href="./src/telnyx/types/messages/rc_generate_deeplink_response.py">RcGenerateDeeplinkResponse</a></code>
- <code title="post /messages/rcs">client.messages.rcs.<a href="./src/telnyx/resources/messages/rcs.py">send</a>(\*\*<a href="src/telnyx/types/messages/rc_send_params.py">params</a>) -> <a href="./src/telnyx/types/messages/rc_send_response.py">RcSendResponse</a></code>

# Messaging

## Rcs

Types:

```python
from telnyx.types.messaging import (
    RcsCapabilities,
    RcInviteTestNumberResponse,
    RcListBulkCapabilitiesResponse,
    RcRetrieveCapabilitiesResponse,
)
```

Methods:

- <code title="put /messaging/rcs/test_number_invite/{id}/{phone_number}">client.messaging.rcs.<a href="./src/telnyx/resources/messaging/rcs/rcs.py">invite_test_number</a>(phone_number, \*, id) -> <a href="./src/telnyx/types/messaging/rc_invite_test_number_response.py">RcInviteTestNumberResponse</a></code>
- <code title="post /messaging/rcs/bulk_capabilities">client.messaging.rcs.<a href="./src/telnyx/resources/messaging/rcs/rcs.py">list_bulk_capabilities</a>(\*\*<a href="src/telnyx/types/messaging/rc_list_bulk_capabilities_params.py">params</a>) -> <a href="./src/telnyx/types/messaging/rc_list_bulk_capabilities_response.py">RcListBulkCapabilitiesResponse</a></code>
- <code title="get /messaging/rcs/capabilities/{agent_id}/{phone_number}">client.messaging.rcs.<a href="./src/telnyx/resources/messaging/rcs/rcs.py">retrieve_capabilities</a>(phone_number, \*, agent_id) -> <a href="./src/telnyx/types/messaging/rc_retrieve_capabilities_response.py">RcRetrieveCapabilitiesResponse</a></code>

### Agents

Methods:

- <code title="get /messaging/rcs/agents/{id}">client.messaging.rcs.agents.<a href="./src/telnyx/resources/messaging/rcs/agents.py">retrieve</a>(id) -> <a href="./src/telnyx/types/rcs/rcs_agent_response.py">RcsAgentResponse</a></code>
- <code title="patch /messaging/rcs/agents/{id}">client.messaging.rcs.agents.<a href="./src/telnyx/resources/messaging/rcs/agents.py">update</a>(id, \*\*<a href="src/telnyx/types/messaging/rcs/agent_update_params.py">params</a>) -> <a href="./src/telnyx/types/rcs/rcs_agent_response.py">RcsAgentResponse</a></code>
- <code title="get /messaging/rcs/agents">client.messaging.rcs.agents.<a href="./src/telnyx/resources/messaging/rcs/agents.py">list</a>(\*\*<a href="src/telnyx/types/messaging/rcs/agent_list_params.py">params</a>) -> <a href="./src/telnyx/types/rcs/rcs_agent.py">SyncDefaultFlatPagination[RcsAgent]</a></code>

# MessagingHostedNumberOrders

Types:

```python
from telnyx.types import (
    MessagingHostedNumberOrderCreateResponse,
    MessagingHostedNumberOrderRetrieveResponse,
    MessagingHostedNumberOrderDeleteResponse,
    MessagingHostedNumberOrderCheckEligibilityResponse,
    MessagingHostedNumberOrderCreateVerificationCodesResponse,
    MessagingHostedNumberOrderValidateCodesResponse,
)
```

Methods:

- <code title="post /messaging_hosted_number_orders">client.messaging_hosted_number_orders.<a href="./src/telnyx/resources/messaging_hosted_number_orders/messaging_hosted_number_orders.py">create</a>(\*\*<a href="src/telnyx/types/messaging_hosted_number_order_create_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_hosted_number_order_create_response.py">MessagingHostedNumberOrderCreateResponse</a></code>
- <code title="get /messaging_hosted_number_orders/{id}">client.messaging_hosted_number_orders.<a href="./src/telnyx/resources/messaging_hosted_number_orders/messaging_hosted_number_orders.py">retrieve</a>(id) -> <a href="./src/telnyx/types/messaging_hosted_number_order_retrieve_response.py">MessagingHostedNumberOrderRetrieveResponse</a></code>
- <code title="get /messaging_hosted_number_orders">client.messaging_hosted_number_orders.<a href="./src/telnyx/resources/messaging_hosted_number_orders/messaging_hosted_number_orders.py">list</a>(\*\*<a href="src/telnyx/types/messaging_hosted_number_order_list_params.py">params</a>) -> <a href="./src/telnyx/types/shared/messaging_hosted_number_order.py">SyncDefaultFlatPagination[MessagingHostedNumberOrder]</a></code>
- <code title="delete /messaging_hosted_number_orders/{id}">client.messaging_hosted_number_orders.<a href="./src/telnyx/resources/messaging_hosted_number_orders/messaging_hosted_number_orders.py">delete</a>(id) -> <a href="./src/telnyx/types/messaging_hosted_number_order_delete_response.py">MessagingHostedNumberOrderDeleteResponse</a></code>
- <code title="post /messaging_hosted_number_orders/eligibility_numbers_check">client.messaging_hosted_number_orders.<a href="./src/telnyx/resources/messaging_hosted_number_orders/messaging_hosted_number_orders.py">check_eligibility</a>(\*\*<a href="src/telnyx/types/messaging_hosted_number_order_check_eligibility_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_hosted_number_order_check_eligibility_response.py">MessagingHostedNumberOrderCheckEligibilityResponse</a></code>
- <code title="post /messaging_hosted_number_orders/{id}/verification_codes">client.messaging_hosted_number_orders.<a href="./src/telnyx/resources/messaging_hosted_number_orders/messaging_hosted_number_orders.py">create_verification_codes</a>(id, \*\*<a href="src/telnyx/types/messaging_hosted_number_order_create_verification_codes_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_hosted_number_order_create_verification_codes_response.py">MessagingHostedNumberOrderCreateVerificationCodesResponse</a></code>
- <code title="post /messaging_hosted_number_orders/{id}/validation_codes">client.messaging_hosted_number_orders.<a href="./src/telnyx/resources/messaging_hosted_number_orders/messaging_hosted_number_orders.py">validate_codes</a>(id, \*\*<a href="src/telnyx/types/messaging_hosted_number_order_validate_codes_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_hosted_number_order_validate_codes_response.py">MessagingHostedNumberOrderValidateCodesResponse</a></code>

## Actions

Types:

```python
from telnyx.types.messaging_hosted_number_orders import ActionUploadFileResponse
```

Methods:

- <code title="post /messaging_hosted_number_orders/{id}/actions/file_upload">client.messaging_hosted_number_orders.actions.<a href="./src/telnyx/resources/messaging_hosted_number_orders/actions.py">upload_file</a>(id, \*\*<a href="src/telnyx/types/messaging_hosted_number_orders/action_upload_file_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_hosted_number_orders/action_upload_file_response.py">ActionUploadFileResponse</a></code>

# MessagingHostedNumbers

Types:

```python
from telnyx.types import (
    UpdatePhoneNumberMessagingSettingsRequest,
    MessagingHostedNumberRetrieveResponse,
    MessagingHostedNumberUpdateResponse,
    MessagingHostedNumberDeleteResponse,
)
```

Methods:

- <code title="get /messaging_hosted_numbers/{id}">client.messaging_hosted_numbers.<a href="./src/telnyx/resources/messaging_hosted_numbers.py">retrieve</a>(id) -> <a href="./src/telnyx/types/messaging_hosted_number_retrieve_response.py">MessagingHostedNumberRetrieveResponse</a></code>
- <code title="patch /messaging_hosted_numbers/{id}">client.messaging_hosted_numbers.<a href="./src/telnyx/resources/messaging_hosted_numbers.py">update</a>(id, \*\*<a href="src/telnyx/types/messaging_hosted_number_update_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_hosted_number_update_response.py">MessagingHostedNumberUpdateResponse</a></code>
- <code title="get /messaging_hosted_numbers">client.messaging_hosted_numbers.<a href="./src/telnyx/resources/messaging_hosted_numbers.py">list</a>(\*\*<a href="src/telnyx/types/messaging_hosted_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/shared/phone_number_with_messaging_settings.py">SyncDefaultFlatPagination[PhoneNumberWithMessagingSettings]</a></code>
- <code title="delete /messaging_hosted_numbers/{id}">client.messaging_hosted_numbers.<a href="./src/telnyx/resources/messaging_hosted_numbers.py">delete</a>(id) -> <a href="./src/telnyx/types/messaging_hosted_number_delete_response.py">MessagingHostedNumberDeleteResponse</a></code>

# MessagingNumbersBulkUpdates

Types:

```python
from telnyx.types import (
    BulkMessagingSettingsUpdatePhoneNumbers,
    MessagingNumbersBulkUpdateCreateResponse,
    MessagingNumbersBulkUpdateRetrieveResponse,
)
```

Methods:

- <code title="post /messaging_numbers_bulk_updates">client.messaging_numbers_bulk_updates.<a href="./src/telnyx/resources/messaging_numbers_bulk_updates.py">create</a>(\*\*<a href="src/telnyx/types/messaging_numbers_bulk_update_create_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_numbers_bulk_update_create_response.py">MessagingNumbersBulkUpdateCreateResponse</a></code>
- <code title="get /messaging_numbers_bulk_updates/{order_id}">client.messaging_numbers_bulk_updates.<a href="./src/telnyx/resources/messaging_numbers_bulk_updates.py">retrieve</a>(order_id) -> <a href="./src/telnyx/types/messaging_numbers_bulk_update_retrieve_response.py">MessagingNumbersBulkUpdateRetrieveResponse</a></code>

# MessagingOptouts

Types:

```python
from telnyx.types import MessagingOptoutListResponse
```

Methods:

- <code title="get /messaging_optouts">client.messaging_optouts.<a href="./src/telnyx/resources/messaging_optouts.py">list</a>(\*\*<a href="src/telnyx/types/messaging_optout_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_optout_list_response.py">SyncDefaultFlatPagination[MessagingOptoutListResponse]</a></code>

# MessagingProfiles

Types:

```python
from telnyx.types import (
    MessagingProfile,
    MessagingProfileFeatures,
    Mm7Metadata,
    NumberPoolSettings,
    URLShortenerSettings,
    MessagingProfileCreateResponse,
    MessagingProfileRetrieveResponse,
    MessagingProfileUpdateResponse,
    MessagingProfileDeleteResponse,
    MessagingProfileRetrieveMetricsResponse,
)
```

Methods:

- <code title="post /messaging_profiles">client.messaging_profiles.<a href="./src/telnyx/resources/messaging_profiles/messaging_profiles.py">create</a>(\*\*<a href="src/telnyx/types/messaging_profile_create_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_profile_create_response.py">MessagingProfileCreateResponse</a></code>
- <code title="get /messaging_profiles/{id}">client.messaging_profiles.<a href="./src/telnyx/resources/messaging_profiles/messaging_profiles.py">retrieve</a>(messaging_profile_id) -> <a href="./src/telnyx/types/messaging_profile_retrieve_response.py">MessagingProfileRetrieveResponse</a></code>
- <code title="patch /messaging_profiles/{id}">client.messaging_profiles.<a href="./src/telnyx/resources/messaging_profiles/messaging_profiles.py">update</a>(messaging_profile_id, \*\*<a href="src/telnyx/types/messaging_profile_update_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_profile_update_response.py">MessagingProfileUpdateResponse</a></code>
- <code title="get /messaging_profiles">client.messaging_profiles.<a href="./src/telnyx/resources/messaging_profiles/messaging_profiles.py">list</a>(\*\*<a href="src/telnyx/types/messaging_profile_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_profile.py">SyncDefaultFlatPagination[MessagingProfile]</a></code>
- <code title="delete /messaging_profiles/{id}">client.messaging_profiles.<a href="./src/telnyx/resources/messaging_profiles/messaging_profiles.py">delete</a>(messaging_profile_id) -> <a href="./src/telnyx/types/messaging_profile_delete_response.py">MessagingProfileDeleteResponse</a></code>
- <code title="get /messaging_profiles/{id}/alphanumeric_sender_ids">client.messaging_profiles.<a href="./src/telnyx/resources/messaging_profiles/messaging_profiles.py">list_alphanumeric_sender_ids</a>(id, \*\*<a href="src/telnyx/types/messaging_profile_list_alphanumeric_sender_ids_params.py">params</a>) -> <a href="./src/telnyx/types/alphanumeric_sender_id.py">SyncDefaultFlatPagination[AlphanumericSenderID]</a></code>
- <code title="get /messaging_profiles/{id}/phone_numbers">client.messaging_profiles.<a href="./src/telnyx/resources/messaging_profiles/messaging_profiles.py">list_phone_numbers</a>(messaging_profile_id, \*\*<a href="src/telnyx/types/messaging_profile_list_phone_numbers_params.py">params</a>) -> <a href="./src/telnyx/types/shared/phone_number_with_messaging_settings.py">SyncDefaultFlatPagination[PhoneNumberWithMessagingSettings]</a></code>
- <code title="get /messaging_profiles/{id}/short_codes">client.messaging_profiles.<a href="./src/telnyx/resources/messaging_profiles/messaging_profiles.py">list_short_codes</a>(messaging_profile_id, \*\*<a href="src/telnyx/types/messaging_profile_list_short_codes_params.py">params</a>) -> <a href="./src/telnyx/types/shared/short_code.py">SyncDefaultFlatPagination[ShortCode]</a></code>
- <code title="get /messaging_profiles/{id}/metrics">client.messaging_profiles.<a href="./src/telnyx/resources/messaging_profiles/messaging_profiles.py">retrieve_metrics</a>(id, \*\*<a href="src/telnyx/types/messaging_profile_retrieve_metrics_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_profile_retrieve_metrics_response.py">MessagingProfileRetrieveMetricsResponse</a></code>

## AutorespConfigs

Types:

```python
from telnyx.types.messaging_profiles import (
    AutoRespConfig,
    AutoRespConfigCreate,
    AutoRespConfigResponse,
    AutorespConfigListResponse,
    AutorespConfigDeleteResponse,
)
```

Methods:

- <code title="post /messaging_profiles/{profile_id}/autoresp_configs">client.messaging_profiles.autoresp_configs.<a href="./src/telnyx/resources/messaging_profiles/autoresp_configs.py">create</a>(profile_id, \*\*<a href="src/telnyx/types/messaging_profiles/autoresp_config_create_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_profiles/auto_resp_config_response.py">AutoRespConfigResponse</a></code>
- <code title="get /messaging_profiles/{profile_id}/autoresp_configs/{autoresp_cfg_id}">client.messaging_profiles.autoresp_configs.<a href="./src/telnyx/resources/messaging_profiles/autoresp_configs.py">retrieve</a>(autoresp_cfg_id, \*, profile_id) -> <a href="./src/telnyx/types/messaging_profiles/auto_resp_config_response.py">AutoRespConfigResponse</a></code>
- <code title="put /messaging_profiles/{profile_id}/autoresp_configs/{autoresp_cfg_id}">client.messaging_profiles.autoresp_configs.<a href="./src/telnyx/resources/messaging_profiles/autoresp_configs.py">update</a>(autoresp_cfg_id, \*, profile_id, \*\*<a href="src/telnyx/types/messaging_profiles/autoresp_config_update_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_profiles/auto_resp_config_response.py">AutoRespConfigResponse</a></code>
- <code title="get /messaging_profiles/{profile_id}/autoresp_configs">client.messaging_profiles.autoresp_configs.<a href="./src/telnyx/resources/messaging_profiles/autoresp_configs.py">list</a>(profile_id, \*\*<a href="src/telnyx/types/messaging_profiles/autoresp_config_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_profiles/autoresp_config_list_response.py">AutorespConfigListResponse</a></code>
- <code title="delete /messaging_profiles/{profile_id}/autoresp_configs/{autoresp_cfg_id}">client.messaging_profiles.autoresp_configs.<a href="./src/telnyx/resources/messaging_profiles/autoresp_configs.py">delete</a>(autoresp_cfg_id, \*, profile_id) -> str</code>

## Actions

Types:

```python
from telnyx.types.messaging_profiles import ActionRegenerateSecretResponse
```

Methods:

- <code title="post /messaging_profiles/{id}/actions/regenerate_secret">client.messaging_profiles.actions.<a href="./src/telnyx/resources/messaging_profiles/actions.py">regenerate_secret</a>(id) -> <a href="./src/telnyx/types/messaging_profiles/action_regenerate_secret_response.py">ActionRegenerateSecretResponse</a></code>

# MessagingTollfree

## Verification

### Requests

Types:

```python
from telnyx.types.messaging_tollfree.verification import (
    TfPhoneNumber,
    TfVerificationRequest,
    TfVerificationStatus,
    TollFreeVerificationEntityType,
    URL,
    UseCaseCategories,
    VerificationRequestEgress,
    VerificationRequestStatus,
    Volume,
)
```

Methods:

- <code title="post /messaging_tollfree/verification/requests">client.messaging_tollfree.verification.requests.<a href="./src/telnyx/resources/messaging_tollfree/verification/requests.py">create</a>(\*\*<a href="src/telnyx/types/messaging_tollfree/verification/request_create_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_tollfree/verification/verification_request_egress.py">VerificationRequestEgress</a></code>
- <code title="get /messaging_tollfree/verification/requests/{id}">client.messaging_tollfree.verification.requests.<a href="./src/telnyx/resources/messaging_tollfree/verification/requests.py">retrieve</a>(id) -> <a href="./src/telnyx/types/messaging_tollfree/verification/verification_request_status.py">VerificationRequestStatus</a></code>
- <code title="patch /messaging_tollfree/verification/requests/{id}">client.messaging_tollfree.verification.requests.<a href="./src/telnyx/resources/messaging_tollfree/verification/requests.py">update</a>(id, \*\*<a href="src/telnyx/types/messaging_tollfree/verification/request_update_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_tollfree/verification/verification_request_egress.py">VerificationRequestEgress</a></code>
- <code title="get /messaging_tollfree/verification/requests">client.messaging_tollfree.verification.requests.<a href="./src/telnyx/resources/messaging_tollfree/verification/requests.py">list</a>(\*\*<a href="src/telnyx/types/messaging_tollfree/verification/request_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_tollfree/verification/verification_request_status.py">SyncDefaultPaginationForMessagingTollfree[VerificationRequestStatus]</a></code>
- <code title="delete /messaging_tollfree/verification/requests/{id}">client.messaging_tollfree.verification.requests.<a href="./src/telnyx/resources/messaging_tollfree/verification/requests.py">delete</a>(id) -> None</code>

# MessagingURLDomains

Types:

```python
from telnyx.types import MessagingURLDomainListResponse
```

Methods:

- <code title="get /messaging_url_domains">client.messaging_url_domains.<a href="./src/telnyx/resources/messaging_url_domains.py">list</a>(\*\*<a href="src/telnyx/types/messaging_url_domain_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_url_domain_list_response.py">SyncDefaultFlatPagination[MessagingURLDomainListResponse]</a></code>

# MobileNetworkOperators

Types:

```python
from telnyx.types import MobileNetworkOperatorListResponse
```

Methods:

- <code title="get /mobile_network_operators">client.mobile_network_operators.<a href="./src/telnyx/resources/mobile_network_operators.py">list</a>(\*\*<a href="src/telnyx/types/mobile_network_operator_list_params.py">params</a>) -> <a href="./src/telnyx/types/mobile_network_operator_list_response.py">SyncDefaultFlatPagination[MobileNetworkOperatorListResponse]</a></code>

# MobilePushCredentials

Types:

```python
from telnyx.types import PushCredential, PushCredentialResponse
```

Methods:

- <code title="post /mobile_push_credentials">client.mobile_push_credentials.<a href="./src/telnyx/resources/mobile_push_credentials.py">create</a>(\*\*<a href="src/telnyx/types/mobile_push_credential_create_params.py">params</a>) -> <a href="./src/telnyx/types/push_credential_response.py">PushCredentialResponse</a></code>
- <code title="get /mobile_push_credentials/{push_credential_id}">client.mobile_push_credentials.<a href="./src/telnyx/resources/mobile_push_credentials.py">retrieve</a>(push_credential_id) -> <a href="./src/telnyx/types/push_credential_response.py">PushCredentialResponse</a></code>
- <code title="get /mobile_push_credentials">client.mobile_push_credentials.<a href="./src/telnyx/resources/mobile_push_credentials.py">list</a>(\*\*<a href="src/telnyx/types/mobile_push_credential_list_params.py">params</a>) -> <a href="./src/telnyx/types/push_credential.py">SyncDefaultFlatPagination[PushCredential]</a></code>
- <code title="delete /mobile_push_credentials/{push_credential_id}">client.mobile_push_credentials.<a href="./src/telnyx/resources/mobile_push_credentials.py">delete</a>(push_credential_id) -> None</code>

# NetworkCoverage

Types:

```python
from telnyx.types import AvailableService, NetappsLocation17904fcfbc, NetworkCoverageListResponse
```

Methods:

- <code title="get /network_coverage">client.network_coverage.<a href="./src/telnyx/resources/network_coverage.py">list</a>(\*\*<a href="src/telnyx/types/network_coverage_list_params.py">params</a>) -> <a href="./src/telnyx/types/network_coverage_list_response.py">SyncDefaultFlatPagination[NetworkCoverageListResponse]</a></code>

# Networks

Types:

```python
from telnyx.types import (
    InterfaceStatus,
    Network,
    NetworkCreate,
    NetworkCreateResponse,
    NetworkRetrieveResponse,
    NetworkUpdateResponse,
    NetworkDeleteResponse,
    NetworkListInterfacesResponse,
)
```

Methods:

- <code title="post /networks">client.networks.<a href="./src/telnyx/resources/networks/networks.py">create</a>(\*\*<a href="src/telnyx/types/network_create_params.py">params</a>) -> <a href="./src/telnyx/types/network_create_response.py">NetworkCreateResponse</a></code>
- <code title="get /networks/{id}">client.networks.<a href="./src/telnyx/resources/networks/networks.py">retrieve</a>(id) -> <a href="./src/telnyx/types/network_retrieve_response.py">NetworkRetrieveResponse</a></code>
- <code title="patch /networks/{id}">client.networks.<a href="./src/telnyx/resources/networks/networks.py">update</a>(network_id, \*\*<a href="src/telnyx/types/network_update_params.py">params</a>) -> <a href="./src/telnyx/types/network_update_response.py">NetworkUpdateResponse</a></code>
- <code title="get /networks">client.networks.<a href="./src/telnyx/resources/networks/networks.py">list</a>(\*\*<a href="src/telnyx/types/network_list_params.py">params</a>) -> <a href="./src/telnyx/types/network.py">SyncDefaultFlatPagination[Network]</a></code>
- <code title="delete /networks/{id}">client.networks.<a href="./src/telnyx/resources/networks/networks.py">delete</a>(id) -> <a href="./src/telnyx/types/network_delete_response.py">NetworkDeleteResponse</a></code>
- <code title="get /networks/{id}/network_interfaces">client.networks.<a href="./src/telnyx/resources/networks/networks.py">list_interfaces</a>(id, \*\*<a href="src/telnyx/types/network_list_interfaces_params.py">params</a>) -> <a href="./src/telnyx/types/network_list_interfaces_response.py">SyncDefaultFlatPagination[NetworkListInterfacesResponse]</a></code>

## DefaultGateway

Types:

```python
from telnyx.types.networks import (
    DefaultGateway,
    DefaultGatewayCreateResponse,
    DefaultGatewayRetrieveResponse,
    DefaultGatewayDeleteResponse,
)
```

Methods:

- <code title="post /networks/{id}/default_gateway">client.networks.default_gateway.<a href="./src/telnyx/resources/networks/default_gateway.py">create</a>(network_identifier, \*\*<a href="src/telnyx/types/networks/default_gateway_create_params.py">params</a>) -> <a href="./src/telnyx/types/networks/default_gateway_create_response.py">DefaultGatewayCreateResponse</a></code>
- <code title="get /networks/{id}/default_gateway">client.networks.default_gateway.<a href="./src/telnyx/resources/networks/default_gateway.py">retrieve</a>(id) -> <a href="./src/telnyx/types/networks/default_gateway_retrieve_response.py">DefaultGatewayRetrieveResponse</a></code>
- <code title="delete /networks/{id}/default_gateway">client.networks.default_gateway.<a href="./src/telnyx/resources/networks/default_gateway.py">delete</a>(id) -> <a href="./src/telnyx/types/networks/default_gateway_delete_response.py">DefaultGatewayDeleteResponse</a></code>

# NotificationChannels

Types:

```python
from telnyx.types import (
    NotificationChannel,
    NotificationChannelCreateResponse,
    NotificationChannelRetrieveResponse,
    NotificationChannelDeleteResponse,
)
```

Methods:

- <code title="post /notification_channels">client.notification_channels.<a href="./src/telnyx/resources/notification_channels.py">create</a>(\*\*<a href="src/telnyx/types/notification_channel_create_params.py">params</a>) -> <a href="./src/telnyx/types/notification_channel_create_response.py">NotificationChannelCreateResponse</a></code>
- <code title="get /notification_channels/{id}">client.notification_channels.<a href="./src/telnyx/resources/notification_channels.py">retrieve</a>(id) -> <a href="./src/telnyx/types/notification_channel_retrieve_response.py">NotificationChannelRetrieveResponse</a></code>
- <code title="get /notification_channels">client.notification_channels.<a href="./src/telnyx/resources/notification_channels.py">list</a>(\*\*<a href="src/telnyx/types/notification_channel_list_params.py">params</a>) -> <a href="./src/telnyx/types/notification_channel.py">SyncDefaultFlatPagination[NotificationChannel]</a></code>
- <code title="delete /notification_channels/{id}">client.notification_channels.<a href="./src/telnyx/resources/notification_channels.py">delete</a>(id) -> <a href="./src/telnyx/types/notification_channel_delete_response.py">NotificationChannelDeleteResponse</a></code>

# NotificationEventConditions

Types:

```python
from telnyx.types import NotificationEventConditionListResponse
```

Methods:

- <code title="get /notification_event_conditions">client.notification_event_conditions.<a href="./src/telnyx/resources/notification_event_conditions.py">list</a>(\*\*<a href="src/telnyx/types/notification_event_condition_list_params.py">params</a>) -> <a href="./src/telnyx/types/notification_event_condition_list_response.py">SyncDefaultFlatPagination[NotificationEventConditionListResponse]</a></code>

# NotificationEvents

Types:

```python
from telnyx.types import NotificationEventListResponse
```

Methods:

- <code title="get /notification_events">client.notification_events.<a href="./src/telnyx/resources/notification_events.py">list</a>(\*\*<a href="src/telnyx/types/notification_event_list_params.py">params</a>) -> <a href="./src/telnyx/types/notification_event_list_response.py">SyncDefaultFlatPagination[NotificationEventListResponse]</a></code>

# NotificationProfiles

Types:

```python
from telnyx.types import (
    NotificationProfile,
    NotificationProfileCreateResponse,
    NotificationProfileRetrieveResponse,
    NotificationProfileUpdateResponse,
    NotificationProfileDeleteResponse,
)
```

Methods:

- <code title="post /notification_profiles">client.notification_profiles.<a href="./src/telnyx/resources/notification_profiles.py">create</a>(\*\*<a href="src/telnyx/types/notification_profile_create_params.py">params</a>) -> <a href="./src/telnyx/types/notification_profile_create_response.py">NotificationProfileCreateResponse</a></code>
- <code title="get /notification_profiles/{id}">client.notification_profiles.<a href="./src/telnyx/resources/notification_profiles.py">retrieve</a>(id) -> <a href="./src/telnyx/types/notification_profile_retrieve_response.py">NotificationProfileRetrieveResponse</a></code>
- <code title="patch /notification_profiles/{id}">client.notification_profiles.<a href="./src/telnyx/resources/notification_profiles.py">update</a>(notification_profile_id, \*\*<a href="src/telnyx/types/notification_profile_update_params.py">params</a>) -> <a href="./src/telnyx/types/notification_profile_update_response.py">NotificationProfileUpdateResponse</a></code>
- <code title="get /notification_profiles">client.notification_profiles.<a href="./src/telnyx/resources/notification_profiles.py">list</a>(\*\*<a href="src/telnyx/types/notification_profile_list_params.py">params</a>) -> <a href="./src/telnyx/types/notification_profile.py">SyncDefaultFlatPagination[NotificationProfile]</a></code>
- <code title="delete /notification_profiles/{id}">client.notification_profiles.<a href="./src/telnyx/resources/notification_profiles.py">delete</a>(id) -> <a href="./src/telnyx/types/notification_profile_delete_response.py">NotificationProfileDeleteResponse</a></code>

# NotificationSettings

Types:

```python
from telnyx.types import (
    NotificationSetting,
    NotificationSettingCreateResponse,
    NotificationSettingRetrieveResponse,
    NotificationSettingDeleteResponse,
)
```

Methods:

- <code title="post /notification_settings">client.notification_settings.<a href="./src/telnyx/resources/notification_settings.py">create</a>(\*\*<a href="src/telnyx/types/notification_setting_create_params.py">params</a>) -> <a href="./src/telnyx/types/notification_setting_create_response.py">NotificationSettingCreateResponse</a></code>
- <code title="get /notification_settings/{id}">client.notification_settings.<a href="./src/telnyx/resources/notification_settings.py">retrieve</a>(id) -> <a href="./src/telnyx/types/notification_setting_retrieve_response.py">NotificationSettingRetrieveResponse</a></code>
- <code title="get /notification_settings">client.notification_settings.<a href="./src/telnyx/resources/notification_settings.py">list</a>(\*\*<a href="src/telnyx/types/notification_setting_list_params.py">params</a>) -> <a href="./src/telnyx/types/notification_setting.py">SyncDefaultFlatPagination[NotificationSetting]</a></code>
- <code title="delete /notification_settings/{id}">client.notification_settings.<a href="./src/telnyx/resources/notification_settings.py">delete</a>(id) -> <a href="./src/telnyx/types/notification_setting_delete_response.py">NotificationSettingDeleteResponse</a></code>

# NumberBlockOrders

Types:

```python
from telnyx.types import (
    NumberBlockOrder,
    NumberBlockOrderCreateResponse,
    NumberBlockOrderRetrieveResponse,
)
```

Methods:

- <code title="post /number_block_orders">client.number_block_orders.<a href="./src/telnyx/resources/number_block_orders.py">create</a>(\*\*<a href="src/telnyx/types/number_block_order_create_params.py">params</a>) -> <a href="./src/telnyx/types/number_block_order_create_response.py">NumberBlockOrderCreateResponse</a></code>
- <code title="get /number_block_orders/{number_block_order_id}">client.number_block_orders.<a href="./src/telnyx/resources/number_block_orders.py">retrieve</a>(number_block_order_id) -> <a href="./src/telnyx/types/number_block_order_retrieve_response.py">NumberBlockOrderRetrieveResponse</a></code>
- <code title="get /number_block_orders">client.number_block_orders.<a href="./src/telnyx/resources/number_block_orders.py">list</a>(\*\*<a href="src/telnyx/types/number_block_order_list_params.py">params</a>) -> <a href="./src/telnyx/types/number_block_order.py">SyncDefaultFlatPagination[NumberBlockOrder]</a></code>

# NumberLookup

Types:

```python
from telnyx.types import NumberLookupRetrieveResponse
```

Methods:

- <code title="get /number_lookup/{phone_number}">client.number_lookup.<a href="./src/telnyx/resources/number_lookup.py">retrieve</a>(phone_number, \*\*<a href="src/telnyx/types/number_lookup_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/number_lookup_retrieve_response.py">NumberLookupRetrieveResponse</a></code>

# NumberOrderPhoneNumbers

Types:

```python
from telnyx.types import (
    NumberOrderPhoneNumber,
    UpdateRegulatoryRequirement,
    NumberOrderPhoneNumberRetrieveResponse,
    NumberOrderPhoneNumberListResponse,
    NumberOrderPhoneNumberUpdateRequirementGroupResponse,
    NumberOrderPhoneNumberUpdateRequirementsResponse,
)
```

Methods:

- <code title="get /number_order_phone_numbers/{number_order_phone_number_id}">client.number_order_phone_numbers.<a href="./src/telnyx/resources/number_order_phone_numbers.py">retrieve</a>(number_order_phone_number_id) -> <a href="./src/telnyx/types/number_order_phone_number_retrieve_response.py">NumberOrderPhoneNumberRetrieveResponse</a></code>
- <code title="get /number_order_phone_numbers">client.number_order_phone_numbers.<a href="./src/telnyx/resources/number_order_phone_numbers.py">list</a>(\*\*<a href="src/telnyx/types/number_order_phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/number_order_phone_number_list_response.py">NumberOrderPhoneNumberListResponse</a></code>
- <code title="post /number_order_phone_numbers/{id}/requirement_group">client.number_order_phone_numbers.<a href="./src/telnyx/resources/number_order_phone_numbers.py">update_requirement_group</a>(id, \*\*<a href="src/telnyx/types/number_order_phone_number_update_requirement_group_params.py">params</a>) -> <a href="./src/telnyx/types/number_order_phone_number_update_requirement_group_response.py">NumberOrderPhoneNumberUpdateRequirementGroupResponse</a></code>
- <code title="patch /number_order_phone_numbers/{number_order_phone_number_id}">client.number_order_phone_numbers.<a href="./src/telnyx/resources/number_order_phone_numbers.py">update_requirements</a>(number_order_phone_number_id, \*\*<a href="src/telnyx/types/number_order_phone_number_update_requirements_params.py">params</a>) -> <a href="./src/telnyx/types/number_order_phone_number_update_requirements_response.py">NumberOrderPhoneNumberUpdateRequirementsResponse</a></code>

# NumberOrders

Types:

```python
from telnyx.types import (
    NumberOrderWithPhoneNumbers,
    PhoneNumber,
    NumberOrderCreateResponse,
    NumberOrderRetrieveResponse,
    NumberOrderUpdateResponse,
    NumberOrderListResponse,
)
```

Methods:

- <code title="post /number_orders">client.number_orders.<a href="./src/telnyx/resources/number_orders.py">create</a>(\*\*<a href="src/telnyx/types/number_order_create_params.py">params</a>) -> <a href="./src/telnyx/types/number_order_create_response.py">NumberOrderCreateResponse</a></code>
- <code title="get /number_orders/{number_order_id}">client.number_orders.<a href="./src/telnyx/resources/number_orders.py">retrieve</a>(number_order_id) -> <a href="./src/telnyx/types/number_order_retrieve_response.py">NumberOrderRetrieveResponse</a></code>
- <code title="patch /number_orders/{number_order_id}">client.number_orders.<a href="./src/telnyx/resources/number_orders.py">update</a>(number_order_id, \*\*<a href="src/telnyx/types/number_order_update_params.py">params</a>) -> <a href="./src/telnyx/types/number_order_update_response.py">NumberOrderUpdateResponse</a></code>
- <code title="get /number_orders">client.number_orders.<a href="./src/telnyx/resources/number_orders.py">list</a>(\*\*<a href="src/telnyx/types/number_order_list_params.py">params</a>) -> <a href="./src/telnyx/types/number_order_list_response.py">SyncDefaultFlatPagination[NumberOrderListResponse]</a></code>

# NumberReservations

Types:

```python
from telnyx.types import (
    NumberReservation,
    ReservedPhoneNumber,
    NumberReservationCreateResponse,
    NumberReservationRetrieveResponse,
)
```

Methods:

- <code title="post /number_reservations">client.number_reservations.<a href="./src/telnyx/resources/number_reservations/number_reservations.py">create</a>(\*\*<a href="src/telnyx/types/number_reservation_create_params.py">params</a>) -> <a href="./src/telnyx/types/number_reservation_create_response.py">NumberReservationCreateResponse</a></code>
- <code title="get /number_reservations/{number_reservation_id}">client.number_reservations.<a href="./src/telnyx/resources/number_reservations/number_reservations.py">retrieve</a>(number_reservation_id) -> <a href="./src/telnyx/types/number_reservation_retrieve_response.py">NumberReservationRetrieveResponse</a></code>
- <code title="get /number_reservations">client.number_reservations.<a href="./src/telnyx/resources/number_reservations/number_reservations.py">list</a>(\*\*<a href="src/telnyx/types/number_reservation_list_params.py">params</a>) -> <a href="./src/telnyx/types/number_reservation.py">SyncDefaultFlatPagination[NumberReservation]</a></code>

## Actions

Types:

```python
from telnyx.types.number_reservations import ActionExtendResponse
```

Methods:

- <code title="post /number_reservations/{number_reservation_id}/actions/extend">client.number_reservations.actions.<a href="./src/telnyx/resources/number_reservations/actions.py">extend</a>(number_reservation_id) -> <a href="./src/telnyx/types/number_reservations/action_extend_response.py">ActionExtendResponse</a></code>

# NumbersFeatures

Types:

```python
from telnyx.types import NumbersFeatureCreateResponse
```

Methods:

- <code title="post /numbers_features">client.numbers_features.<a href="./src/telnyx/resources/numbers_features.py">create</a>(\*\*<a href="src/telnyx/types/numbers_feature_create_params.py">params</a>) -> <a href="./src/telnyx/types/numbers_feature_create_response.py">NumbersFeatureCreateResponse</a></code>

# OperatorConnect

## Actions

Types:

```python
from telnyx.types.operator_connect import ActionRefreshResponse
```

Methods:

- <code title="post /operator_connect/actions/refresh">client.operator_connect.actions.<a href="./src/telnyx/resources/operator_connect/actions.py">refresh</a>() -> <a href="./src/telnyx/types/operator_connect/action_refresh_response.py">ActionRefreshResponse</a></code>

# OtaUpdates

Types:

```python
from telnyx.types import OtaUpdateRetrieveResponse, OtaUpdateListResponse
```

Methods:

- <code title="get /ota_updates/{id}">client.ota_updates.<a href="./src/telnyx/resources/ota_updates.py">retrieve</a>(id) -> <a href="./src/telnyx/types/ota_update_retrieve_response.py">OtaUpdateRetrieveResponse</a></code>
- <code title="get /ota_updates">client.ota_updates.<a href="./src/telnyx/resources/ota_updates.py">list</a>(\*\*<a href="src/telnyx/types/ota_update_list_params.py">params</a>) -> <a href="./src/telnyx/types/ota_update_list_response.py">SyncDefaultFlatPagination[OtaUpdateListResponse]</a></code>

# OutboundVoiceProfiles

Types:

```python
from telnyx.types import (
    OutboundCallRecording,
    OutboundVoiceProfile,
    ServicePlan,
    TrafficType,
    UsagePaymentMethod,
    OutboundVoiceProfileCreateResponse,
    OutboundVoiceProfileRetrieveResponse,
    OutboundVoiceProfileUpdateResponse,
    OutboundVoiceProfileDeleteResponse,
)
```

Methods:

- <code title="post /outbound_voice_profiles">client.outbound_voice_profiles.<a href="./src/telnyx/resources/outbound_voice_profiles.py">create</a>(\*\*<a href="src/telnyx/types/outbound_voice_profile_create_params.py">params</a>) -> <a href="./src/telnyx/types/outbound_voice_profile_create_response.py">OutboundVoiceProfileCreateResponse</a></code>
- <code title="get /outbound_voice_profiles/{id}">client.outbound_voice_profiles.<a href="./src/telnyx/resources/outbound_voice_profiles.py">retrieve</a>(id) -> <a href="./src/telnyx/types/outbound_voice_profile_retrieve_response.py">OutboundVoiceProfileRetrieveResponse</a></code>
- <code title="patch /outbound_voice_profiles/{id}">client.outbound_voice_profiles.<a href="./src/telnyx/resources/outbound_voice_profiles.py">update</a>(id, \*\*<a href="src/telnyx/types/outbound_voice_profile_update_params.py">params</a>) -> <a href="./src/telnyx/types/outbound_voice_profile_update_response.py">OutboundVoiceProfileUpdateResponse</a></code>
- <code title="get /outbound_voice_profiles">client.outbound_voice_profiles.<a href="./src/telnyx/resources/outbound_voice_profiles.py">list</a>(\*\*<a href="src/telnyx/types/outbound_voice_profile_list_params.py">params</a>) -> <a href="./src/telnyx/types/outbound_voice_profile.py">SyncDefaultFlatPagination[OutboundVoiceProfile]</a></code>
- <code title="delete /outbound_voice_profiles/{id}">client.outbound_voice_profiles.<a href="./src/telnyx/resources/outbound_voice_profiles.py">delete</a>(id) -> <a href="./src/telnyx/types/outbound_voice_profile_delete_response.py">OutboundVoiceProfileDeleteResponse</a></code>

# Payment

Types:

```python
from telnyx.types import PaymentCreateStoredPaymentTransactionResponse
```

Methods:

- <code title="post /payment/stored_payment_transactions">client.payment.<a href="./src/telnyx/resources/payment/payment.py">create_stored_payment_transaction</a>(\*\*<a href="src/telnyx/types/payment_create_stored_payment_transaction_params.py">params</a>) -> <a href="./src/telnyx/types/payment_create_stored_payment_transaction_response.py">PaymentCreateStoredPaymentTransactionResponse</a></code>

## AutoRechargePrefs

Types:

```python
from telnyx.types.payment import (
    AutoRechargePref,
    AutoRechargePrefUpdateResponse,
    AutoRechargePrefListResponse,
)
```

Methods:

- <code title="patch /payment/auto_recharge_prefs">client.payment.auto_recharge_prefs.<a href="./src/telnyx/resources/payment/auto_recharge_prefs.py">update</a>(\*\*<a href="src/telnyx/types/payment/auto_recharge_pref_update_params.py">params</a>) -> <a href="./src/telnyx/types/payment/auto_recharge_pref_update_response.py">AutoRechargePrefUpdateResponse</a></code>
- <code title="get /payment/auto_recharge_prefs">client.payment.auto_recharge_prefs.<a href="./src/telnyx/resources/payment/auto_recharge_prefs.py">list</a>() -> <a href="./src/telnyx/types/payment/auto_recharge_pref_list_response.py">AutoRechargePrefListResponse</a></code>

# PhoneNumberBlocks

## Jobs

Types:

```python
from telnyx.types.phone_number_blocks import (
    Job,
    JobError,
    JobRetrieveResponse,
    JobDeletePhoneNumberBlockResponse,
)
```

Methods:

- <code title="get /phone_number_blocks/jobs/{id}">client.phone_number_blocks.jobs.<a href="./src/telnyx/resources/phone_number_blocks/jobs.py">retrieve</a>(id) -> <a href="./src/telnyx/types/phone_number_blocks/job_retrieve_response.py">JobRetrieveResponse</a></code>
- <code title="get /phone_number_blocks/jobs">client.phone_number_blocks.jobs.<a href="./src/telnyx/resources/phone_number_blocks/jobs.py">list</a>(\*\*<a href="src/telnyx/types/phone_number_blocks/job_list_params.py">params</a>) -> <a href="./src/telnyx/types/phone_number_blocks/job.py">SyncDefaultFlatPagination[Job]</a></code>
- <code title="post /phone_number_blocks/jobs/delete_phone_number_block">client.phone_number_blocks.jobs.<a href="./src/telnyx/resources/phone_number_blocks/jobs.py">delete_phone_number_block</a>(\*\*<a href="src/telnyx/types/phone_number_blocks/job_delete_phone_number_block_params.py">params</a>) -> <a href="./src/telnyx/types/phone_number_blocks/job_delete_phone_number_block_response.py">JobDeletePhoneNumberBlockResponse</a></code>

# PhoneNumbers

Types:

```python
from telnyx.types import (
    NumbersError73c9788e53,
    NumbersPhoneNumberDetailed,
    PhoneNumberDetailed,
    PhoneNumberRetrieveResponse,
    PhoneNumberUpdateResponse,
    PhoneNumberDeleteResponse,
    PhoneNumberSlimListResponse,
)
```

Methods:

- <code title="get /phone_numbers/{id}">client.phone_numbers.<a href="./src/telnyx/resources/phone_numbers/phone_numbers.py">retrieve</a>(id) -> <a href="./src/telnyx/types/phone_number_retrieve_response.py">PhoneNumberRetrieveResponse</a></code>
- <code title="patch /phone_numbers/{id}">client.phone_numbers.<a href="./src/telnyx/resources/phone_numbers/phone_numbers.py">update</a>(phone_number_id, \*\*<a href="src/telnyx/types/phone_number_update_params.py">params</a>) -> <a href="./src/telnyx/types/phone_number_update_response.py">PhoneNumberUpdateResponse</a></code>
- <code title="get /phone_numbers">client.phone_numbers.<a href="./src/telnyx/resources/phone_numbers/phone_numbers.py">list</a>(\*\*<a href="src/telnyx/types/phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/numbers_phone_number_detailed.py">SyncDefaultFlatPagination[NumbersPhoneNumberDetailed]</a></code>
- <code title="delete /phone_numbers/{id}">client.phone_numbers.<a href="./src/telnyx/resources/phone_numbers/phone_numbers.py">delete</a>(id) -> <a href="./src/telnyx/types/phone_number_delete_response.py">PhoneNumberDeleteResponse</a></code>
- <code title="get /phone_numbers/slim">client.phone_numbers.<a href="./src/telnyx/resources/phone_numbers/phone_numbers.py">slim_list</a>(\*\*<a href="src/telnyx/types/phone_number_slim_list_params.py">params</a>) -> <a href="./src/telnyx/types/phone_number_slim_list_response.py">SyncDefaultFlatPagination[PhoneNumberSlimListResponse]</a></code>

## Actions

Types:

```python
from telnyx.types.phone_numbers import (
    EmergencySettings,
    NumbersPhoneNumberWithVoiceSettings,
    PhoneNumberWithEmbeddedVoiceSettings,
    PhoneNumberWithVoiceSettings,
    ActionChangeBundleStatusResponse,
    ActionEnableEmergencyResponse,
    ActionUpdateDisablePidfloMimeResponse,
    ActionUpdateEnablePidfloMimeResponse,
    ActionVerifyOwnershipResponse,
)
```

Methods:

- <code title="patch /phone_numbers/{id}/actions/bundle_status_change">client.phone_numbers.actions.<a href="./src/telnyx/resources/phone_numbers/actions.py">change_bundle_status</a>(id, \*\*<a href="src/telnyx/types/phone_numbers/action_change_bundle_status_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/action_change_bundle_status_response.py">ActionChangeBundleStatusResponse</a></code>
- <code title="post /phone_numbers/{id}/actions/enable_emergency">client.phone_numbers.actions.<a href="./src/telnyx/resources/phone_numbers/actions.py">enable_emergency</a>(id, \*\*<a href="src/telnyx/types/phone_numbers/action_enable_emergency_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/action_enable_emergency_response.py">ActionEnableEmergencyResponse</a></code>
- <code title="patch /phone_numbers/{id}/actions/disable_pidflo_mime">client.phone_numbers.actions.<a href="./src/telnyx/resources/phone_numbers/actions.py">update_disable_pidflo_mime</a>(id) -> <a href="./src/telnyx/types/phone_numbers/action_update_disable_pidflo_mime_response.py">ActionUpdateDisablePidfloMimeResponse</a></code>
- <code title="patch /phone_numbers/{id}/actions/enable_pidflo_mime">client.phone_numbers.actions.<a href="./src/telnyx/resources/phone_numbers/actions.py">update_enable_pidflo_mime</a>(id) -> <a href="./src/telnyx/types/phone_numbers/action_update_enable_pidflo_mime_response.py">ActionUpdateEnablePidfloMimeResponse</a></code>
- <code title="post /phone_numbers/actions/verify_ownership">client.phone_numbers.actions.<a href="./src/telnyx/resources/phone_numbers/actions.py">verify_ownership</a>(\*\*<a href="src/telnyx/types/phone_numbers/action_verify_ownership_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/action_verify_ownership_response.py">ActionVerifyOwnershipResponse</a></code>

## CsvDownloads

Types:

```python
from telnyx.types.phone_numbers import (
    CsvDownload,
    CsvDownloadCreateResponse,
    CsvDownloadRetrieveResponse,
)
```

Methods:

- <code title="post /phone_numbers/csv_downloads">client.phone_numbers.csv_downloads.<a href="./src/telnyx/resources/phone_numbers/csv_downloads.py">create</a>(\*\*<a href="src/telnyx/types/phone_numbers/csv_download_create_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/csv_download_create_response.py">CsvDownloadCreateResponse</a></code>
- <code title="get /phone_numbers/csv_downloads/{id}">client.phone_numbers.csv_downloads.<a href="./src/telnyx/resources/phone_numbers/csv_downloads.py">retrieve</a>(id) -> <a href="./src/telnyx/types/phone_numbers/csv_download_retrieve_response.py">CsvDownloadRetrieveResponse</a></code>
- <code title="get /phone_numbers/csv_downloads">client.phone_numbers.csv_downloads.<a href="./src/telnyx/resources/phone_numbers/csv_downloads.py">list</a>(\*\*<a href="src/telnyx/types/phone_numbers/csv_download_list_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/csv_download.py">SyncDefaultFlatPagination[CsvDownload]</a></code>

## Jobs

Types:

```python
from telnyx.types.phone_numbers import (
    NumbersPhoneNumbersJob,
    PhoneNumbersJob,
    PhoneNumbersJobPendingOperation,
    PhoneNumbersJobSuccessfulOperation,
    JobRetrieveResponse,
    JobDeleteBatchResponse,
    JobUpdateBatchResponse,
    JobUpdateEmergencySettingsBatchResponse,
)
```

Methods:

- <code title="get /phone_numbers/jobs/{id}">client.phone_numbers.jobs.<a href="./src/telnyx/resources/phone_numbers/jobs.py">retrieve</a>(id) -> <a href="./src/telnyx/types/phone_numbers/job_retrieve_response.py">JobRetrieveResponse</a></code>
- <code title="get /phone_numbers/jobs">client.phone_numbers.jobs.<a href="./src/telnyx/resources/phone_numbers/jobs.py">list</a>(\*\*<a href="src/telnyx/types/phone_numbers/job_list_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/numbers_phone_numbers_job.py">SyncDefaultFlatPagination[NumbersPhoneNumbersJob]</a></code>
- <code title="post /phone_numbers/jobs/delete_phone_numbers">client.phone_numbers.jobs.<a href="./src/telnyx/resources/phone_numbers/jobs.py">delete_batch</a>(\*\*<a href="src/telnyx/types/phone_numbers/job_delete_batch_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/job_delete_batch_response.py">JobDeleteBatchResponse</a></code>
- <code title="post /phone_numbers/jobs/update_phone_numbers">client.phone_numbers.jobs.<a href="./src/telnyx/resources/phone_numbers/jobs.py">update_batch</a>(\*\*<a href="src/telnyx/types/phone_numbers/job_update_batch_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/job_update_batch_response.py">JobUpdateBatchResponse</a></code>
- <code title="post /phone_numbers/jobs/update_emergency_settings">client.phone_numbers.jobs.<a href="./src/telnyx/resources/phone_numbers/jobs.py">update_emergency_settings_batch</a>(\*\*<a href="src/telnyx/types/phone_numbers/job_update_emergency_settings_batch_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/job_update_emergency_settings_batch_response.py">JobUpdateEmergencySettingsBatchResponse</a></code>

## Messaging

Types:

```python
from telnyx.types.phone_numbers import MessagingRetrieveResponse, MessagingUpdateResponse
```

Methods:

- <code title="get /phone_numbers/{id}/messaging">client.phone_numbers.messaging.<a href="./src/telnyx/resources/phone_numbers/messaging.py">retrieve</a>(id) -> <a href="./src/telnyx/types/phone_numbers/messaging_retrieve_response.py">MessagingRetrieveResponse</a></code>
- <code title="patch /phone_numbers/{id}/messaging">client.phone_numbers.messaging.<a href="./src/telnyx/resources/phone_numbers/messaging.py">update</a>(id, \*\*<a href="src/telnyx/types/phone_numbers/messaging_update_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/messaging_update_response.py">MessagingUpdateResponse</a></code>
- <code title="get /phone_numbers/messaging">client.phone_numbers.messaging.<a href="./src/telnyx/resources/phone_numbers/messaging.py">list</a>(\*\*<a href="src/telnyx/types/phone_numbers/messaging_list_params.py">params</a>) -> <a href="./src/telnyx/types/shared/phone_number_with_messaging_settings.py">SyncDefaultFlatPagination[PhoneNumberWithMessagingSettings]</a></code>

## Voice

Types:

```python
from telnyx.types.phone_numbers import (
    CallForwarding,
    CallRecording,
    CnamListing,
    MediaFeatures,
    NumbersCnamListing,
    NumbersUpdatePhoneNumberVoiceSettingsRequest,
    UpdateVoiceSettings,
    VoiceRetrieveResponse,
    VoiceUpdateResponse,
)
```

Methods:

- <code title="get /phone_numbers/{id}/voice">client.phone_numbers.voice.<a href="./src/telnyx/resources/phone_numbers/voice.py">retrieve</a>(id) -> <a href="./src/telnyx/types/phone_numbers/voice_retrieve_response.py">VoiceRetrieveResponse</a></code>
- <code title="patch /phone_numbers/{id}/voice">client.phone_numbers.voice.<a href="./src/telnyx/resources/phone_numbers/voice.py">update</a>(id, \*\*<a href="src/telnyx/types/phone_numbers/voice_update_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/voice_update_response.py">VoiceUpdateResponse</a></code>
- <code title="get /phone_numbers/voice">client.phone_numbers.voice.<a href="./src/telnyx/resources/phone_numbers/voice.py">list</a>(\*\*<a href="src/telnyx/types/phone_numbers/voice_list_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/numbers_phone_number_with_voice_settings.py">SyncDefaultFlatPagination[NumbersPhoneNumberWithVoiceSettings]</a></code>

## Voicemail

Types:

```python
from telnyx.types.phone_numbers import (
    VoicemailPrefResponse,
    VoicemailRequest,
    VoicemailCreateResponse,
    VoicemailRetrieveResponse,
    VoicemailUpdateResponse,
)
```

Methods:

- <code title="post /phone_numbers/{phone_number_id}/voicemail">client.phone_numbers.voicemail.<a href="./src/telnyx/resources/phone_numbers/voicemail.py">create</a>(phone_number_id, \*\*<a href="src/telnyx/types/phone_numbers/voicemail_create_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/voicemail_create_response.py">VoicemailCreateResponse</a></code>
- <code title="get /phone_numbers/{phone_number_id}/voicemail">client.phone_numbers.voicemail.<a href="./src/telnyx/resources/phone_numbers/voicemail.py">retrieve</a>(phone_number_id) -> <a href="./src/telnyx/types/phone_numbers/voicemail_retrieve_response.py">VoicemailRetrieveResponse</a></code>
- <code title="patch /phone_numbers/{phone_number_id}/voicemail">client.phone_numbers.voicemail.<a href="./src/telnyx/resources/phone_numbers/voicemail.py">update</a>(phone_number_id, \*\*<a href="src/telnyx/types/phone_numbers/voicemail_update_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers/voicemail_update_response.py">VoicemailUpdateResponse</a></code>

# PhoneNumbersRegulatoryRequirements

Types:

```python
from telnyx.types import PhoneNumbersRegulatoryRequirementRetrieveResponse
```

Methods:

- <code title="get /phone_numbers_regulatory_requirements">client.phone_numbers_regulatory_requirements.<a href="./src/telnyx/resources/phone_numbers_regulatory_requirements.py">retrieve</a>(\*\*<a href="src/telnyx/types/phone_numbers_regulatory_requirement_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/phone_numbers_regulatory_requirement_retrieve_response.py">PhoneNumbersRegulatoryRequirementRetrieveResponse</a></code>

# PortabilityChecks

Types:

```python
from telnyx.types import PortabilityCheckRunResponse
```

Methods:

- <code title="post /portability_checks">client.portability_checks.<a href="./src/telnyx/resources/portability_checks.py">run</a>(\*\*<a href="src/telnyx/types/portability_check_run_params.py">params</a>) -> <a href="./src/telnyx/types/portability_check_run_response.py">PortabilityCheckRunResponse</a></code>

# Porting

Types:

```python
from telnyx.types import PortingListUkCarriersResponse
```

Methods:

- <code title="get /porting/uk_carriers">client.porting.<a href="./src/telnyx/resources/porting/porting.py">list_uk_carriers</a>() -> <a href="./src/telnyx/types/porting_list_uk_carriers_response.py">PortingListUkCarriersResponse</a></code>

## Events

Types:

```python
from telnyx.types.porting import (
    PortingEvent,
    PortingEventDeletedPayload,
    PortingEventMessagingChangedPayload,
    PortingEventNewCommentEvent,
    PortingEventSplitEvent,
    PortingEventStatusChangedEvent,
    PortingEventWithoutWebhook,
    EventRetrieveResponse,
)
```

Methods:

- <code title="get /porting/events/{id}">client.porting.events.<a href="./src/telnyx/resources/porting/events.py">retrieve</a>(id) -> <a href="./src/telnyx/types/porting/event_retrieve_response.py">EventRetrieveResponse</a></code>
- <code title="get /porting/events">client.porting.events.<a href="./src/telnyx/resources/porting/events.py">list</a>(\*\*<a href="src/telnyx/types/porting/event_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting/porting_event.py">SyncDefaultFlatPagination[PortingEvent]</a></code>
- <code title="post /porting/events/{id}/republish">client.porting.events.<a href="./src/telnyx/resources/porting/events.py">republish</a>(id) -> None</code>

## Reports

Types:

```python
from telnyx.types.porting import (
    ExportPortingOrdersCsvReport,
    PortingReport,
    ReportCreateResponse,
    ReportRetrieveResponse,
)
```

Methods:

- <code title="post /porting/reports">client.porting.reports.<a href="./src/telnyx/resources/porting/reports.py">create</a>(\*\*<a href="src/telnyx/types/porting/report_create_params.py">params</a>) -> <a href="./src/telnyx/types/porting/report_create_response.py">ReportCreateResponse</a></code>
- <code title="get /porting/reports/{id}">client.porting.reports.<a href="./src/telnyx/resources/porting/reports.py">retrieve</a>(id) -> <a href="./src/telnyx/types/porting/report_retrieve_response.py">ReportRetrieveResponse</a></code>
- <code title="get /porting/reports">client.porting.reports.<a href="./src/telnyx/resources/porting/reports.py">list</a>(\*\*<a href="src/telnyx/types/porting/report_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting/porting_report.py">SyncDefaultFlatPagination[PortingReport]</a></code>

## LoaConfigurations

Types:

```python
from telnyx.types.porting import (
    PortingLoaConfiguration,
    LoaConfigurationCreateResponse,
    LoaConfigurationRetrieveResponse,
    LoaConfigurationUpdateResponse,
)
```

Methods:

- <code title="post /porting/loa_configurations">client.porting.loa_configurations.<a href="./src/telnyx/resources/porting/loa_configurations.py">create</a>(\*\*<a href="src/telnyx/types/porting/loa_configuration_create_params.py">params</a>) -> <a href="./src/telnyx/types/porting/loa_configuration_create_response.py">LoaConfigurationCreateResponse</a></code>
- <code title="get /porting/loa_configurations/{id}">client.porting.loa_configurations.<a href="./src/telnyx/resources/porting/loa_configurations.py">retrieve</a>(id) -> <a href="./src/telnyx/types/porting/loa_configuration_retrieve_response.py">LoaConfigurationRetrieveResponse</a></code>
- <code title="patch /porting/loa_configurations/{id}">client.porting.loa_configurations.<a href="./src/telnyx/resources/porting/loa_configurations.py">update</a>(id, \*\*<a href="src/telnyx/types/porting/loa_configuration_update_params.py">params</a>) -> <a href="./src/telnyx/types/porting/loa_configuration_update_response.py">LoaConfigurationUpdateResponse</a></code>
- <code title="get /porting/loa_configurations">client.porting.loa_configurations.<a href="./src/telnyx/resources/porting/loa_configurations.py">list</a>(\*\*<a href="src/telnyx/types/porting/loa_configuration_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting/porting_loa_configuration.py">SyncDefaultFlatPagination[PortingLoaConfiguration]</a></code>
- <code title="delete /porting/loa_configurations/{id}">client.porting.loa_configurations.<a href="./src/telnyx/resources/porting/loa_configurations.py">delete</a>(id) -> None</code>
- <code title="post /porting/loa_configurations/preview">client.porting.loa_configurations.<a href="./src/telnyx/resources/porting/loa_configurations.py">preview</a>(\*\*<a href="src/telnyx/types/porting/loa_configuration_preview_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="post /porting/loa_configurations/preview">client.porting.loa_configurations.<a href="./src/telnyx/resources/porting/loa_configurations.py">preview_0</a>(\*\*<a href="src/telnyx/types/porting/loa_configuration_preview_0_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /porting/loa_configurations/{id}/preview">client.porting.loa_configurations.<a href="./src/telnyx/resources/porting/loa_configurations.py">preview_1</a>(id) -> BinaryAPIResponse</code>

# PortingOrders

Types:

```python
from telnyx.types import (
    PortingOrder,
    PortingOrderActivationSettings,
    PortingOrderDocuments,
    PortingOrderEndUser,
    PortingOrderEndUserAdmin,
    PortingOrderEndUserLocation,
    PortingOrderMessaging,
    PortingOrderMisc,
    PortingOrderPhoneNumberConfiguration,
    PortingOrderRequirement,
    PortingOrderType,
    PortingOrderUserFeedback,
    PortingOrdersActivationJob,
    PortingOrderCreateResponse,
    PortingOrderRetrieveResponse,
    PortingOrderUpdateResponse,
    PortingOrderRetrieveAllowedFocWindowsResponse,
    PortingOrderRetrieveExceptionTypesResponse,
    PortingOrderRetrieveRequirementsResponse,
    PortingOrderRetrieveSubRequestResponse,
)
```

Methods:

- <code title="post /porting_orders">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">create</a>(\*\*<a href="src/telnyx/types/porting_order_create_params.py">params</a>) -> <a href="./src/telnyx/types/porting_order_create_response.py">PortingOrderCreateResponse</a></code>
- <code title="get /porting_orders/{id}">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">retrieve</a>(id, \*\*<a href="src/telnyx/types/porting_order_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/porting_order_retrieve_response.py">PortingOrderRetrieveResponse</a></code>
- <code title="patch /porting_orders/{id}">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">update</a>(id, \*\*<a href="src/telnyx/types/porting_order_update_params.py">params</a>) -> <a href="./src/telnyx/types/porting_order_update_response.py">PortingOrderUpdateResponse</a></code>
- <code title="get /porting_orders">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">list</a>(\*\*<a href="src/telnyx/types/porting_order_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_order.py">SyncDefaultFlatPagination[PortingOrder]</a></code>
- <code title="delete /porting_orders/{id}">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">delete</a>(id) -> None</code>
- <code title="get /porting_orders/{id}/allowed_foc_windows">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">retrieve_allowed_foc_windows</a>(id) -> <a href="./src/telnyx/types/porting_order_retrieve_allowed_foc_windows_response.py">PortingOrderRetrieveAllowedFocWindowsResponse</a></code>
- <code title="get /porting_orders/exception_types">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">retrieve_exception_types</a>() -> <a href="./src/telnyx/types/porting_order_retrieve_exception_types_response.py">PortingOrderRetrieveExceptionTypesResponse</a></code>
- <code title="get /porting_orders/{id}/loa_template">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">retrieve_loa_template</a>(id, \*\*<a href="src/telnyx/types/porting_order_retrieve_loa_template_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /porting_orders/{id}/requirements">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">retrieve_requirements</a>(id, \*\*<a href="src/telnyx/types/porting_order_retrieve_requirements_params.py">params</a>) -> <a href="./src/telnyx/types/porting_order_retrieve_requirements_response.py">PortingOrderRetrieveRequirementsResponse</a></code>
- <code title="get /porting_orders/{id}/sub_request">client.porting_orders.<a href="./src/telnyx/resources/porting_orders/porting_orders.py">retrieve_sub_request</a>(id) -> <a href="./src/telnyx/types/porting_order_retrieve_sub_request_response.py">PortingOrderRetrieveSubRequestResponse</a></code>

## PhoneNumberConfigurations

Types:

```python
from telnyx.types.porting_orders import (
    PortingPhoneNumberConfiguration,
    PhoneNumberConfigurationCreateResponse,
)
```

Methods:

- <code title="post /porting_orders/phone_number_configurations">client.porting_orders.phone_number_configurations.<a href="./src/telnyx/resources/porting_orders/phone_number_configurations.py">create</a>(\*\*<a href="src/telnyx/types/porting_orders/phone_number_configuration_create_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/phone_number_configuration_create_response.py">PhoneNumberConfigurationCreateResponse</a></code>
- <code title="get /porting_orders/phone_number_configurations">client.porting_orders.phone_number_configurations.<a href="./src/telnyx/resources/porting_orders/phone_number_configurations.py">list</a>(\*\*<a href="src/telnyx/types/porting_orders/phone_number_configuration_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/porting_phone_number_configuration.py">SyncDefaultFlatPagination[PortingPhoneNumberConfiguration]</a></code>

## Actions

Types:

```python
from telnyx.types.porting_orders import (
    ActionActivateResponse,
    ActionCancelResponse,
    ActionConfirmResponse,
    ActionShareResponse,
)
```

Methods:

- <code title="post /porting_orders/{id}/actions/activate">client.porting_orders.actions.<a href="./src/telnyx/resources/porting_orders/actions.py">activate</a>(id) -> <a href="./src/telnyx/types/porting_orders/action_activate_response.py">ActionActivateResponse</a></code>
- <code title="post /porting_orders/{id}/actions/cancel">client.porting_orders.actions.<a href="./src/telnyx/resources/porting_orders/actions.py">cancel</a>(id) -> <a href="./src/telnyx/types/porting_orders/action_cancel_response.py">ActionCancelResponse</a></code>
- <code title="post /porting_orders/{id}/actions/confirm">client.porting_orders.actions.<a href="./src/telnyx/resources/porting_orders/actions.py">confirm</a>(id) -> <a href="./src/telnyx/types/porting_orders/action_confirm_response.py">ActionConfirmResponse</a></code>
- <code title="post /porting_orders/{id}/actions/share">client.porting_orders.actions.<a href="./src/telnyx/resources/porting_orders/actions.py">share</a>(id, \*\*<a href="src/telnyx/types/porting_orders/action_share_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/action_share_response.py">ActionShareResponse</a></code>

## ActivationJobs

Types:

```python
from telnyx.types.porting_orders import ActivationJobRetrieveResponse, ActivationJobUpdateResponse
```

Methods:

- <code title="get /porting_orders/{id}/activation_jobs/{activationJobId}">client.porting_orders.activation_jobs.<a href="./src/telnyx/resources/porting_orders/activation_jobs.py">retrieve</a>(activation_job_id, \*, id) -> <a href="./src/telnyx/types/porting_orders/activation_job_retrieve_response.py">ActivationJobRetrieveResponse</a></code>
- <code title="patch /porting_orders/{id}/activation_jobs/{activationJobId}">client.porting_orders.activation_jobs.<a href="./src/telnyx/resources/porting_orders/activation_jobs.py">update</a>(activation_job_id, \*, id, \*\*<a href="src/telnyx/types/porting_orders/activation_job_update_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/activation_job_update_response.py">ActivationJobUpdateResponse</a></code>
- <code title="get /porting_orders/{id}/activation_jobs">client.porting_orders.activation_jobs.<a href="./src/telnyx/resources/porting_orders/activation_jobs.py">list</a>(id, \*\*<a href="src/telnyx/types/porting_orders/activation_job_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders_activation_job.py">SyncDefaultFlatPagination[PortingOrdersActivationJob]</a></code>

## AdditionalDocuments

Types:

```python
from telnyx.types.porting_orders import PortingAdditionalDocument, AdditionalDocumentCreateResponse
```

Methods:

- <code title="post /porting_orders/{id}/additional_documents">client.porting_orders.additional_documents.<a href="./src/telnyx/resources/porting_orders/additional_documents.py">create</a>(id, \*\*<a href="src/telnyx/types/porting_orders/additional_document_create_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/additional_document_create_response.py">AdditionalDocumentCreateResponse</a></code>
- <code title="get /porting_orders/{id}/additional_documents">client.porting_orders.additional_documents.<a href="./src/telnyx/resources/porting_orders/additional_documents.py">list</a>(id, \*\*<a href="src/telnyx/types/porting_orders/additional_document_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/porting_additional_document.py">SyncDefaultFlatPagination[PortingAdditionalDocument]</a></code>
- <code title="delete /porting_orders/{id}/additional_documents/{additional_document_id}">client.porting_orders.additional_documents.<a href="./src/telnyx/resources/porting_orders/additional_documents.py">delete</a>(additional_document_id, \*, id) -> None</code>

## Comments

Types:

```python
from telnyx.types.porting_orders import PortingOrdersComment, CommentCreateResponse
```

Methods:

- <code title="post /porting_orders/{id}/comments">client.porting_orders.comments.<a href="./src/telnyx/resources/porting_orders/comments.py">create</a>(id, \*\*<a href="src/telnyx/types/porting_orders/comment_create_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/comment_create_response.py">CommentCreateResponse</a></code>
- <code title="get /porting_orders/{id}/comments">client.porting_orders.comments.<a href="./src/telnyx/resources/porting_orders/comments.py">list</a>(id, \*\*<a href="src/telnyx/types/porting_orders/comment_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/porting_orders_comment.py">SyncDefaultFlatPagination[PortingOrdersComment]</a></code>

## VerificationCodes

Types:

```python
from telnyx.types.porting_orders import PortingVerificationCode, VerificationCodeVerifyResponse
```

Methods:

- <code title="get /porting_orders/{id}/verification_codes">client.porting_orders.verification_codes.<a href="./src/telnyx/resources/porting_orders/verification_codes.py">list</a>(id, \*\*<a href="src/telnyx/types/porting_orders/verification_code_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/porting_verification_code.py">SyncDefaultFlatPagination[PortingVerificationCode]</a></code>
- <code title="post /porting_orders/{id}/verification_codes/send">client.porting_orders.verification_codes.<a href="./src/telnyx/resources/porting_orders/verification_codes.py">send</a>(id, \*\*<a href="src/telnyx/types/porting_orders/verification_code_send_params.py">params</a>) -> None</code>
- <code title="post /porting_orders/{id}/verification_codes/verify">client.porting_orders.verification_codes.<a href="./src/telnyx/resources/porting_orders/verification_codes.py">verify</a>(id, \*\*<a href="src/telnyx/types/porting_orders/verification_code_verify_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/verification_code_verify_response.py">VerificationCodeVerifyResponse</a></code>

## ActionRequirements

Types:

```python
from telnyx.types.porting_orders import PortingActionRequirement, ActionRequirementInitiateResponse
```

Methods:

- <code title="get /porting_orders/{porting_order_id}/action_requirements">client.porting_orders.action_requirements.<a href="./src/telnyx/resources/porting_orders/action_requirements.py">list</a>(porting_order_id, \*\*<a href="src/telnyx/types/porting_orders/action_requirement_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/porting_action_requirement.py">SyncDefaultFlatPagination[PortingActionRequirement]</a></code>
- <code title="post /porting_orders/{porting_order_id}/action_requirements/{id}/initiate">client.porting_orders.action_requirements.<a href="./src/telnyx/resources/porting_orders/action_requirements.py">initiate</a>(id, \*, porting_order_id, \*\*<a href="src/telnyx/types/porting_orders/action_requirement_initiate_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/action_requirement_initiate_response.py">ActionRequirementInitiateResponse</a></code>

## AssociatedPhoneNumbers

Types:

```python
from telnyx.types.porting_orders import (
    PortingAssociatedPhoneNumber,
    AssociatedPhoneNumberCreateResponse,
    AssociatedPhoneNumberDeleteResponse,
)
```

Methods:

- <code title="post /porting_orders/{porting_order_id}/associated_phone_numbers">client.porting_orders.associated_phone_numbers.<a href="./src/telnyx/resources/porting_orders/associated_phone_numbers.py">create</a>(porting_order_id, \*\*<a href="src/telnyx/types/porting_orders/associated_phone_number_create_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/associated_phone_number_create_response.py">AssociatedPhoneNumberCreateResponse</a></code>
- <code title="get /porting_orders/{porting_order_id}/associated_phone_numbers">client.porting_orders.associated_phone_numbers.<a href="./src/telnyx/resources/porting_orders/associated_phone_numbers.py">list</a>(porting_order_id, \*\*<a href="src/telnyx/types/porting_orders/associated_phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/porting_associated_phone_number.py">SyncDefaultFlatPagination[PortingAssociatedPhoneNumber]</a></code>
- <code title="delete /porting_orders/{porting_order_id}/associated_phone_numbers/{id}">client.porting_orders.associated_phone_numbers.<a href="./src/telnyx/resources/porting_orders/associated_phone_numbers.py">delete</a>(id, \*, porting_order_id) -> <a href="./src/telnyx/types/porting_orders/associated_phone_number_delete_response.py">AssociatedPhoneNumberDeleteResponse</a></code>

## PhoneNumberBlocks

Types:

```python
from telnyx.types.porting_orders import (
    PortingPhoneNumberBlock,
    PhoneNumberBlockCreateResponse,
    PhoneNumberBlockDeleteResponse,
)
```

Methods:

- <code title="post /porting_orders/{porting_order_id}/phone_number_blocks">client.porting_orders.phone_number_blocks.<a href="./src/telnyx/resources/porting_orders/phone_number_blocks.py">create</a>(porting_order_id, \*\*<a href="src/telnyx/types/porting_orders/phone_number_block_create_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/phone_number_block_create_response.py">PhoneNumberBlockCreateResponse</a></code>
- <code title="get /porting_orders/{porting_order_id}/phone_number_blocks">client.porting_orders.phone_number_blocks.<a href="./src/telnyx/resources/porting_orders/phone_number_blocks.py">list</a>(porting_order_id, \*\*<a href="src/telnyx/types/porting_orders/phone_number_block_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/porting_phone_number_block.py">SyncDefaultFlatPagination[PortingPhoneNumberBlock]</a></code>
- <code title="delete /porting_orders/{porting_order_id}/phone_number_blocks/{id}">client.porting_orders.phone_number_blocks.<a href="./src/telnyx/resources/porting_orders/phone_number_blocks.py">delete</a>(id, \*, porting_order_id) -> <a href="./src/telnyx/types/porting_orders/phone_number_block_delete_response.py">PhoneNumberBlockDeleteResponse</a></code>

## PhoneNumberExtensions

Types:

```python
from telnyx.types.porting_orders import (
    PortingPhoneNumberExtension,
    PhoneNumberExtensionCreateResponse,
    PhoneNumberExtensionDeleteResponse,
)
```

Methods:

- <code title="post /porting_orders/{porting_order_id}/phone_number_extensions">client.porting_orders.phone_number_extensions.<a href="./src/telnyx/resources/porting_orders/phone_number_extensions.py">create</a>(porting_order_id, \*\*<a href="src/telnyx/types/porting_orders/phone_number_extension_create_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/phone_number_extension_create_response.py">PhoneNumberExtensionCreateResponse</a></code>
- <code title="get /porting_orders/{porting_order_id}/phone_number_extensions">client.porting_orders.phone_number_extensions.<a href="./src/telnyx/resources/porting_orders/phone_number_extensions.py">list</a>(porting_order_id, \*\*<a href="src/telnyx/types/porting_orders/phone_number_extension_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_orders/porting_phone_number_extension.py">SyncDefaultFlatPagination[PortingPhoneNumberExtension]</a></code>
- <code title="delete /porting_orders/{porting_order_id}/phone_number_extensions/{id}">client.porting_orders.phone_number_extensions.<a href="./src/telnyx/resources/porting_orders/phone_number_extensions.py">delete</a>(id, \*, porting_order_id) -> <a href="./src/telnyx/types/porting_orders/phone_number_extension_delete_response.py">PhoneNumberExtensionDeleteResponse</a></code>

# PortingPhoneNumbers

Types:

```python
from telnyx.types import PortingOrderActivationStatus, PortingPhoneNumber
```

Methods:

- <code title="get /porting_phone_numbers">client.porting_phone_numbers.<a href="./src/telnyx/resources/porting_phone_numbers.py">list</a>(\*\*<a href="src/telnyx/types/porting_phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/porting_phone_number.py">SyncDefaultFlatPagination[PortingPhoneNumber]</a></code>

# Portouts

Types:

```python
from telnyx.types import (
    PortoutDetails,
    PortoutRetrieveResponse,
    PortoutListRejectionCodesResponse,
    PortoutUpdateStatusResponse,
)
```

Methods:

- <code title="get /portouts/{id}">client.portouts.<a href="./src/telnyx/resources/portouts/portouts.py">retrieve</a>(id) -> <a href="./src/telnyx/types/portout_retrieve_response.py">PortoutRetrieveResponse</a></code>
- <code title="get /portouts">client.portouts.<a href="./src/telnyx/resources/portouts/portouts.py">list</a>(\*\*<a href="src/telnyx/types/portout_list_params.py">params</a>) -> <a href="./src/telnyx/types/portout_details.py">SyncDefaultFlatPagination[PortoutDetails]</a></code>
- <code title="get /portouts/rejections/{portout_id}">client.portouts.<a href="./src/telnyx/resources/portouts/portouts.py">list_rejection_codes</a>(portout_id, \*\*<a href="src/telnyx/types/portout_list_rejection_codes_params.py">params</a>) -> <a href="./src/telnyx/types/portout_list_rejection_codes_response.py">PortoutListRejectionCodesResponse</a></code>
- <code title="patch /portouts/{id}/{status}">client.portouts.<a href="./src/telnyx/resources/portouts/portouts.py">update_status</a>(status, \*, id, \*\*<a href="src/telnyx/types/portout_update_status_params.py">params</a>) -> <a href="./src/telnyx/types/portout_update_status_response.py">PortoutUpdateStatusResponse</a></code>

## Events

Types:

```python
from telnyx.types.portouts import (
    PortoutEvent,
    WebhookPortoutFocDateChanged,
    WebhookPortoutNewComment,
    WebhookPortoutStatusChanged,
    EventRetrieveResponse,
)
```

Methods:

- <code title="get /portouts/events/{id}">client.portouts.events.<a href="./src/telnyx/resources/portouts/events.py">retrieve</a>(id) -> <a href="./src/telnyx/types/portouts/event_retrieve_response.py">EventRetrieveResponse</a></code>
- <code title="get /portouts/events">client.portouts.events.<a href="./src/telnyx/resources/portouts/events.py">list</a>(\*\*<a href="src/telnyx/types/portouts/event_list_params.py">params</a>) -> <a href="./src/telnyx/types/portouts/portout_event.py">SyncDefaultFlatPagination[PortoutEvent]</a></code>
- <code title="post /portouts/events/{id}/republish">client.portouts.events.<a href="./src/telnyx/resources/portouts/events.py">republish</a>(id) -> None</code>

## Reports

Types:

```python
from telnyx.types.portouts import (
    ExportPortoutsCsvReport,
    PortoutReport,
    ReportCreateResponse,
    ReportRetrieveResponse,
)
```

Methods:

- <code title="post /portouts/reports">client.portouts.reports.<a href="./src/telnyx/resources/portouts/reports.py">create</a>(\*\*<a href="src/telnyx/types/portouts/report_create_params.py">params</a>) -> <a href="./src/telnyx/types/portouts/report_create_response.py">ReportCreateResponse</a></code>
- <code title="get /portouts/reports/{id}">client.portouts.reports.<a href="./src/telnyx/resources/portouts/reports.py">retrieve</a>(id) -> <a href="./src/telnyx/types/portouts/report_retrieve_response.py">ReportRetrieveResponse</a></code>
- <code title="get /portouts/reports">client.portouts.reports.<a href="./src/telnyx/resources/portouts/reports.py">list</a>(\*\*<a href="src/telnyx/types/portouts/report_list_params.py">params</a>) -> <a href="./src/telnyx/types/portouts/portout_report.py">SyncDefaultFlatPagination[PortoutReport]</a></code>

## Comments

Types:

```python
from telnyx.types.portouts import PortoutComment, CommentCreateResponse, CommentListResponse
```

Methods:

- <code title="post /portouts/{id}/comments">client.portouts.comments.<a href="./src/telnyx/resources/portouts/comments.py">create</a>(id, \*\*<a href="src/telnyx/types/portouts/comment_create_params.py">params</a>) -> <a href="./src/telnyx/types/portouts/comment_create_response.py">CommentCreateResponse</a></code>
- <code title="get /portouts/{id}/comments">client.portouts.comments.<a href="./src/telnyx/resources/portouts/comments.py">list</a>(id) -> <a href="./src/telnyx/types/portouts/comment_list_response.py">CommentListResponse</a></code>

## SupportingDocuments

Types:

```python
from telnyx.types.portouts import (
    PortOutSupportingDocument,
    SupportingDocumentCreateResponse,
    SupportingDocumentListResponse,
)
```

Methods:

- <code title="post /portouts/{id}/supporting_documents">client.portouts.supporting_documents.<a href="./src/telnyx/resources/portouts/supporting_documents.py">create</a>(id, \*\*<a href="src/telnyx/types/portouts/supporting_document_create_params.py">params</a>) -> <a href="./src/telnyx/types/portouts/supporting_document_create_response.py">SupportingDocumentCreateResponse</a></code>
- <code title="get /portouts/{id}/supporting_documents">client.portouts.supporting_documents.<a href="./src/telnyx/resources/portouts/supporting_documents.py">list</a>(id) -> <a href="./src/telnyx/types/portouts/supporting_document_list_response.py">SupportingDocumentListResponse</a></code>

# PrivateWirelessGateways

Types:

```python
from telnyx.types import (
    PrivateWirelessGateway,
    PrivateWirelessGatewayStatus,
    PwgAssignedResourcesSummary,
    WirelessPrivateWirelessGateway,
    PrivateWirelessGatewayCreateResponse,
    PrivateWirelessGatewayRetrieveResponse,
    PrivateWirelessGatewayDeleteResponse,
)
```

Methods:

- <code title="post /private_wireless_gateways">client.private_wireless_gateways.<a href="./src/telnyx/resources/private_wireless_gateways.py">create</a>(\*\*<a href="src/telnyx/types/private_wireless_gateway_create_params.py">params</a>) -> <a href="./src/telnyx/types/private_wireless_gateway_create_response.py">PrivateWirelessGatewayCreateResponse</a></code>
- <code title="get /private_wireless_gateways/{id}">client.private_wireless_gateways.<a href="./src/telnyx/resources/private_wireless_gateways.py">retrieve</a>(id) -> <a href="./src/telnyx/types/private_wireless_gateway_retrieve_response.py">PrivateWirelessGatewayRetrieveResponse</a></code>
- <code title="get /private_wireless_gateways">client.private_wireless_gateways.<a href="./src/telnyx/resources/private_wireless_gateways.py">list</a>(\*\*<a href="src/telnyx/types/private_wireless_gateway_list_params.py">params</a>) -> <a href="./src/telnyx/types/wireless_private_wireless_gateway.py">SyncDefaultFlatPagination[WirelessPrivateWirelessGateway]</a></code>
- <code title="delete /private_wireless_gateways/{id}">client.private_wireless_gateways.<a href="./src/telnyx/resources/private_wireless_gateways.py">delete</a>(id) -> <a href="./src/telnyx/types/private_wireless_gateway_delete_response.py">PrivateWirelessGatewayDeleteResponse</a></code>

# PublicInternetGateways

Types:

```python
from telnyx.types import (
    NetworkInterface,
    NetworkInterfaceRegion,
    PublicInternetGateway,
    PublicInternetGatewayRead,
    PublicInternetGatewayCreateResponse,
    PublicInternetGatewayRetrieveResponse,
    PublicInternetGatewayDeleteResponse,
)
```

Methods:

- <code title="post /public_internet_gateways">client.public_internet_gateways.<a href="./src/telnyx/resources/public_internet_gateways.py">create</a>(\*\*<a href="src/telnyx/types/public_internet_gateway_create_params.py">params</a>) -> <a href="./src/telnyx/types/public_internet_gateway_create_response.py">PublicInternetGatewayCreateResponse</a></code>
- <code title="get /public_internet_gateways/{id}">client.public_internet_gateways.<a href="./src/telnyx/resources/public_internet_gateways.py">retrieve</a>(id) -> <a href="./src/telnyx/types/public_internet_gateway_retrieve_response.py">PublicInternetGatewayRetrieveResponse</a></code>
- <code title="get /public_internet_gateways">client.public_internet_gateways.<a href="./src/telnyx/resources/public_internet_gateways.py">list</a>(\*\*<a href="src/telnyx/types/public_internet_gateway_list_params.py">params</a>) -> <a href="./src/telnyx/types/public_internet_gateway_read.py">SyncDefaultFlatPagination[PublicInternetGatewayRead]</a></code>
- <code title="delete /public_internet_gateways/{id}">client.public_internet_gateways.<a href="./src/telnyx/resources/public_internet_gateways.py">delete</a>(id) -> <a href="./src/telnyx/types/public_internet_gateway_delete_response.py">PublicInternetGatewayDeleteResponse</a></code>

# Queues

Types:

```python
from telnyx.types import Queue, QueueCreateResponse, QueueRetrieveResponse, QueueUpdateResponse
```

Methods:

- <code title="post /queues">client.queues.<a href="./src/telnyx/resources/queues/queues.py">create</a>(\*\*<a href="src/telnyx/types/queue_create_params.py">params</a>) -> <a href="./src/telnyx/types/queue_create_response.py">QueueCreateResponse</a></code>
- <code title="get /queues/{queue_name}">client.queues.<a href="./src/telnyx/resources/queues/queues.py">retrieve</a>(queue_name) -> <a href="./src/telnyx/types/queue_retrieve_response.py">QueueRetrieveResponse</a></code>
- <code title="post /queues/{queue_name}">client.queues.<a href="./src/telnyx/resources/queues/queues.py">update</a>(queue_name, \*\*<a href="src/telnyx/types/queue_update_params.py">params</a>) -> <a href="./src/telnyx/types/queue_update_response.py">QueueUpdateResponse</a></code>
- <code title="get /queues">client.queues.<a href="./src/telnyx/resources/queues/queues.py">list</a>(\*\*<a href="src/telnyx/types/queue_list_params.py">params</a>) -> <a href="./src/telnyx/types/queue.py">SyncDefaultFlatPagination[Queue]</a></code>
- <code title="delete /queues/{queue_name}">client.queues.<a href="./src/telnyx/resources/queues/queues.py">delete</a>(queue_name) -> None</code>

## Calls

Types:

```python
from telnyx.types.queues import QueueCall, CallRetrieveResponse
```

Methods:

- <code title="get /queues/{queue_name}/calls/{call_control_id}">client.queues.calls.<a href="./src/telnyx/resources/queues/calls.py">retrieve</a>(call_control_id, \*, queue_name) -> <a href="./src/telnyx/types/queues/call_retrieve_response.py">CallRetrieveResponse</a></code>
- <code title="patch /queues/{queue_name}/calls/{call_control_id}">client.queues.calls.<a href="./src/telnyx/resources/queues/calls.py">update</a>(call_control_id, \*, queue_name, \*\*<a href="src/telnyx/types/queues/call_update_params.py">params</a>) -> None</code>
- <code title="get /queues/{queue_name}/calls">client.queues.calls.<a href="./src/telnyx/resources/queues/calls.py">list</a>(queue_name, \*\*<a href="src/telnyx/types/queues/call_list_params.py">params</a>) -> <a href="./src/telnyx/types/queues/queue_call.py">SyncDefaultFlatPagination[QueueCall]</a></code>
- <code title="delete /queues/{queue_name}/calls/{call_control_id}">client.queues.calls.<a href="./src/telnyx/resources/queues/calls.py">remove</a>(call_control_id, \*, queue_name) -> None</code>

# Rcs

## Agents

Types:

```python
from telnyx.types.rcs import (
    AgentCampaignConfiguration,
    AgentConfiguration,
    AgentConsentConfiguration,
    AgentEmailContact,
    AgentInteraction,
    AgentPhoneContact,
    AgentResponse,
    AgentSubmissionStatus,
    AgentTestingConfiguration,
    AgentUseCase,
    AgentWebsiteContact,
    CapabilitiesResponse,
    CarrierApprovalResponse,
    RcsAgent,
    RcsAgentResponse,
    AgentListResponse,
    AgentRetrieveCarrierApprovalsResponse,
)
```

Methods:

- <code title="post /rcs/agents">client.rcs.agents.<a href="./src/telnyx/resources/rcs/agents/agents.py">create</a>(\*\*<a href="src/telnyx/types/rcs/agent_create_params.py">params</a>) -> <a href="./src/telnyx/types/rcs/agent_response.py">AgentResponse</a></code>
- <code title="get /rcs/agents/{id}">client.rcs.agents.<a href="./src/telnyx/resources/rcs/agents/agents.py">retrieve</a>(id) -> <a href="./src/telnyx/types/rcs/agent_response.py">AgentResponse</a></code>
- <code title="patch /rcs/agents/{id}">client.rcs.agents.<a href="./src/telnyx/resources/rcs/agents/agents.py">update</a>(id, \*\*<a href="src/telnyx/types/rcs/agent_update_params.py">params</a>) -> <a href="./src/telnyx/types/rcs/agent_response.py">AgentResponse</a></code>
- <code title="get /rcs/agents">client.rcs.agents.<a href="./src/telnyx/resources/rcs/agents/agents.py">list</a>(\*\*<a href="src/telnyx/types/rcs/agent_list_params.py">params</a>) -> <a href="./src/telnyx/types/rcs/agent_list_response.py">AgentListResponse</a></code>
- <code title="post /rcs/agents/{id}/launch">client.rcs.agents.<a href="./src/telnyx/resources/rcs/agents/agents.py">launch</a>(id, \*\*<a href="src/telnyx/types/rcs/agent_launch_params.py">params</a>) -> <a href="./src/telnyx/types/rcs/agent_response.py">AgentResponse</a></code>
- <code title="get /rcs/agents/{id}/carrier_approvals">client.rcs.agents.<a href="./src/telnyx/resources/rcs/agents/agents.py">retrieve_carrier_approvals</a>(id) -> <a href="./src/telnyx/types/rcs/agent_retrieve_carrier_approvals_response.py">AgentRetrieveCarrierApprovalsResponse</a></code>
- <code title="post /rcs/agents/{id}/submit">client.rcs.agents.<a href="./src/telnyx/resources/rcs/agents/agents.py">submit</a>(id) -> <a href="./src/telnyx/types/rcs/agent_response.py">AgentResponse</a></code>

### TestDevices

Types:

```python
from telnyx.types.rcs.agents import TestDeviceResponse, TestDeviceListResponse
```

Methods:

- <code title="post /rcs/agents/{id}/test_devices">client.rcs.agents.test_devices.<a href="./src/telnyx/resources/rcs/agents/test_devices.py">create</a>(id, \*\*<a href="src/telnyx/types/rcs/agents/test_device_create_params.py">params</a>) -> <a href="./src/telnyx/types/rcs/agents/test_device_response.py">TestDeviceResponse</a></code>
- <code title="get /rcs/agents/{id}/test_devices">client.rcs.agents.test_devices.<a href="./src/telnyx/resources/rcs/agents/test_devices.py">list</a>(id) -> <a href="./src/telnyx/types/rcs/agents/test_device_list_response.py">TestDeviceListResponse</a></code>
- <code title="delete /rcs/agents/{id}/test_devices/{test_device_id}">client.rcs.agents.test_devices.<a href="./src/telnyx/resources/rcs/agents/test_devices.py">delete</a>(test_device_id, \*, id) -> None</code>

## Brands

Types:

```python
from telnyx.types.rcs import (
    BrandAddress,
    BrandContact,
    BrandIdentifier,
    BrandLegalEntityType,
    BrandOrganizationType,
    BrandResponse,
    EinBrandIdentifier,
    StockSymbolBrandIdentifier,
    BrandListResponse,
)
```

Methods:

- <code title="post /rcs/brands">client.rcs.brands.<a href="./src/telnyx/resources/rcs/brands.py">create</a>(\*\*<a href="src/telnyx/types/rcs/brand_create_params.py">params</a>) -> <a href="./src/telnyx/types/rcs/brand_response.py">BrandResponse</a></code>
- <code title="get /rcs/brands/{id}">client.rcs.brands.<a href="./src/telnyx/resources/rcs/brands.py">retrieve</a>(id) -> <a href="./src/telnyx/types/rcs/brand_response.py">BrandResponse</a></code>
- <code title="patch /rcs/brands/{id}">client.rcs.brands.<a href="./src/telnyx/resources/rcs/brands.py">update</a>(id, \*\*<a href="src/telnyx/types/rcs/brand_update_params.py">params</a>) -> <a href="./src/telnyx/types/rcs/brand_response.py">BrandResponse</a></code>
- <code title="get /rcs/brands">client.rcs.brands.<a href="./src/telnyx/resources/rcs/brands.py">list</a>() -> <a href="./src/telnyx/types/rcs/brand_list_response.py">BrandListResponse</a></code>
- <code title="post /rcs/brands/{id}/submit">client.rcs.brands.<a href="./src/telnyx/resources/rcs/brands.py">submit</a>(id) -> <a href="./src/telnyx/types/rcs/brand_response.py">BrandResponse</a></code>

# RecordingTranscriptions

Types:

```python
from telnyx.types import (
    RecordingTranscription,
    RecordingTranscriptionRetrieveResponse,
    RecordingTranscriptionDeleteResponse,
)
```

Methods:

- <code title="get /recording_transcriptions/{recording_transcription_id}">client.recording_transcriptions.<a href="./src/telnyx/resources/recording_transcriptions.py">retrieve</a>(recording_transcription_id) -> <a href="./src/telnyx/types/recording_transcription_retrieve_response.py">RecordingTranscriptionRetrieveResponse</a></code>
- <code title="get /recording_transcriptions">client.recording_transcriptions.<a href="./src/telnyx/resources/recording_transcriptions.py">list</a>(\*\*<a href="src/telnyx/types/recording_transcription_list_params.py">params</a>) -> <a href="./src/telnyx/types/recording_transcription.py">SyncDefaultFlatPagination[RecordingTranscription]</a></code>
- <code title="delete /recording_transcriptions/{recording_transcription_id}">client.recording_transcriptions.<a href="./src/telnyx/resources/recording_transcriptions.py">delete</a>(recording_transcription_id) -> <a href="./src/telnyx/types/recording_transcription_delete_response.py">RecordingTranscriptionDeleteResponse</a></code>

# Recordings

Types:

```python
from telnyx.types import RecordingResponse, RecordingResponseData
```

Methods:

- <code title="get /recordings/{recording_id}">client.recordings.<a href="./src/telnyx/resources/recordings/recordings.py">retrieve</a>(recording_id) -> <a href="./src/telnyx/types/recording_response.py">RecordingResponse</a></code>
- <code title="get /recordings">client.recordings.<a href="./src/telnyx/resources/recordings/recordings.py">list</a>(\*\*<a href="src/telnyx/types/recording_list_params.py">params</a>) -> <a href="./src/telnyx/types/recording_response_data.py">SyncDefaultFlatPagination[RecordingResponseData]</a></code>
- <code title="delete /recordings/{recording_id}">client.recordings.<a href="./src/telnyx/resources/recordings/recordings.py">delete</a>(recording_id) -> <a href="./src/telnyx/types/recording_response.py">RecordingResponse</a></code>

## Actions

Types:

```python
from telnyx.types.recordings import ActionDeleteResponse
```

Methods:

- <code title="post /recordings/actions/delete">client.recordings.actions.<a href="./src/telnyx/resources/recordings/actions.py">delete</a>(\*\*<a href="src/telnyx/types/recordings/action_delete_params.py">params</a>) -> <a href="./src/telnyx/types/recordings/action_delete_response.py">ActionDeleteResponse</a></code>

# Regions

Types:

```python
from telnyx.types import RegionListResponse
```

Methods:

- <code title="get /regions">client.regions.<a href="./src/telnyx/resources/regions.py">list</a>() -> <a href="./src/telnyx/types/region_list_response.py">RegionListResponse</a></code>

# RegulatoryRequirements

Types:

```python
from telnyx.types import RegulatoryRequirementRetrieveResponse
```

Methods:

- <code title="get /regulatory_requirements">client.regulatory_requirements.<a href="./src/telnyx/resources/regulatory_requirements.py">retrieve</a>(\*\*<a href="src/telnyx/types/regulatory_requirement_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/regulatory_requirement_retrieve_response.py">RegulatoryRequirementRetrieveResponse</a></code>

# Reports

## CdrUsageReports

Types:

```python
from telnyx.types.reports import CdrUsageReportFetchSyncResponse
```

Methods:

- <code title="get /reports/cdr_usage_reports/sync">client.reports.cdr_usage_reports.<a href="./src/telnyx/resources/reports/cdr_usage_reports.py">fetch_sync</a>(\*\*<a href="src/telnyx/types/reports/cdr_usage_report_fetch_sync_params.py">params</a>) -> <a href="./src/telnyx/types/reports/cdr_usage_report_fetch_sync_response.py">CdrUsageReportFetchSyncResponse</a></code>

## MdrUsageReports

Types:

```python
from telnyx.types.reports import (
    MdrUsageReport,
    PaginationMetaReporting,
    ReportingPaginationMeta77109e5d17,
    MdrUsageReportCreateResponse,
    MdrUsageReportRetrieveResponse,
    MdrUsageReportDeleteResponse,
    MdrUsageReportFetchSyncResponse,
)
```

Methods:

- <code title="post /reports/mdr_usage_reports">client.reports.mdr_usage_reports.<a href="./src/telnyx/resources/reports/mdr_usage_reports.py">create</a>(\*\*<a href="src/telnyx/types/reports/mdr_usage_report_create_params.py">params</a>) -> <a href="./src/telnyx/types/reports/mdr_usage_report_create_response.py">MdrUsageReportCreateResponse</a></code>
- <code title="get /reports/mdr_usage_reports/{id}">client.reports.mdr_usage_reports.<a href="./src/telnyx/resources/reports/mdr_usage_reports.py">retrieve</a>(id) -> <a href="./src/telnyx/types/reports/mdr_usage_report_retrieve_response.py">MdrUsageReportRetrieveResponse</a></code>
- <code title="get /reports/mdr_usage_reports">client.reports.mdr_usage_reports.<a href="./src/telnyx/resources/reports/mdr_usage_reports.py">list</a>(\*\*<a href="src/telnyx/types/reports/mdr_usage_report_list_params.py">params</a>) -> <a href="./src/telnyx/types/reports/mdr_usage_report.py">SyncDefaultFlatPagination[MdrUsageReport]</a></code>
- <code title="delete /reports/mdr_usage_reports/{id}">client.reports.mdr_usage_reports.<a href="./src/telnyx/resources/reports/mdr_usage_reports.py">delete</a>(id) -> <a href="./src/telnyx/types/reports/mdr_usage_report_delete_response.py">MdrUsageReportDeleteResponse</a></code>
- <code title="get /reports/mdr_usage_reports/sync">client.reports.mdr_usage_reports.<a href="./src/telnyx/resources/reports/mdr_usage_reports.py">fetch_sync</a>(\*\*<a href="src/telnyx/types/reports/mdr_usage_report_fetch_sync_params.py">params</a>) -> <a href="./src/telnyx/types/reports/mdr_usage_report_fetch_sync_response.py">MdrUsageReportFetchSyncResponse</a></code>

# SpeechToText

Types:

```python
from telnyx.types import (
    SttServiceType,
    TranscribeClientEvent,
    TranscribeServerEvent,
    SpeechToTextListProvidersResponse,
)
```

Methods:

- <code title="get /speech-to-text/providers">client.speech_to_text.<a href="./src/telnyx/resources/speech_to_text.py">list_providers</a>(\*\*<a href="src/telnyx/types/speech_to_text_list_providers_params.py">params</a>) -> <a href="./src/telnyx/types/speech_to_text_list_providers_response.py">SpeechToTextListProvidersResponse</a></code>
- <code title="get /speech-to-text/transcription">client.speech_to_text.<a href="./src/telnyx/resources/speech_to_text.py">retrieve_transcription</a>(\*\*<a href="src/telnyx/types/speech_to_text_retrieve_transcription_params.py">params</a>) -> None</code>

# RequirementGroups

Types:

```python
from telnyx.types import RequirementGroup, UserRequirement, RequirementGroupListResponse
```

Methods:

- <code title="post /requirement_groups">client.requirement_groups.<a href="./src/telnyx/resources/requirement_groups.py">create</a>(\*\*<a href="src/telnyx/types/requirement_group_create_params.py">params</a>) -> <a href="./src/telnyx/types/requirement_group.py">RequirementGroup</a></code>
- <code title="get /requirement_groups/{id}">client.requirement_groups.<a href="./src/telnyx/resources/requirement_groups.py">retrieve</a>(id) -> <a href="./src/telnyx/types/requirement_group.py">RequirementGroup</a></code>
- <code title="patch /requirement_groups/{id}">client.requirement_groups.<a href="./src/telnyx/resources/requirement_groups.py">update</a>(id, \*\*<a href="src/telnyx/types/requirement_group_update_params.py">params</a>) -> <a href="./src/telnyx/types/requirement_group.py">RequirementGroup</a></code>
- <code title="get /requirement_groups">client.requirement_groups.<a href="./src/telnyx/resources/requirement_groups.py">list</a>(\*\*<a href="src/telnyx/types/requirement_group_list_params.py">params</a>) -> <a href="./src/telnyx/types/requirement_group_list_response.py">RequirementGroupListResponse</a></code>
- <code title="delete /requirement_groups/{id}">client.requirement_groups.<a href="./src/telnyx/resources/requirement_groups.py">delete</a>(id) -> <a href="./src/telnyx/types/requirement_group.py">RequirementGroup</a></code>
- <code title="post /requirement_groups/{id}/submit_for_approval">client.requirement_groups.<a href="./src/telnyx/resources/requirement_groups.py">submit_for_approval</a>(id) -> <a href="./src/telnyx/types/requirement_group.py">RequirementGroup</a></code>

# RequirementTypes

Types:

```python
from telnyx.types import RequirementTypeRetrieveResponse, RequirementTypeListResponse
```

Methods:

- <code title="get /requirement_types/{id}">client.requirement_types.<a href="./src/telnyx/resources/requirement_types.py">retrieve</a>(id) -> <a href="./src/telnyx/types/requirement_type_retrieve_response.py">RequirementTypeRetrieveResponse</a></code>
- <code title="get /requirement_types">client.requirement_types.<a href="./src/telnyx/resources/requirement_types.py">list</a>(\*\*<a href="src/telnyx/types/requirement_type_list_params.py">params</a>) -> <a href="./src/telnyx/types/requirement_type_list_response.py">RequirementTypeListResponse</a></code>

# Requirements

Types:

```python
from telnyx.types import DocReqsRequirement, RequirementRetrieveResponse
```

Methods:

- <code title="get /requirements/{id}">client.requirements.<a href="./src/telnyx/resources/requirements.py">retrieve</a>(id, \*\*<a href="src/telnyx/types/requirement_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/requirement_retrieve_response.py">RequirementRetrieveResponse</a></code>
- <code title="get /requirements">client.requirements.<a href="./src/telnyx/resources/requirements.py">list</a>(\*\*<a href="src/telnyx/types/requirement_list_params.py">params</a>) -> <a href="./src/telnyx/types/doc_reqs_requirement.py">SyncDefaultFlatPagination[DocReqsRequirement]</a></code>

# RoomCompositions

Types:

```python
from telnyx.types import (
    RoomComposition,
    VideoRegion,
    RoomCompositionCreateResponse,
    RoomCompositionRetrieveResponse,
)
```

Methods:

- <code title="post /room_compositions">client.room_compositions.<a href="./src/telnyx/resources/room_compositions.py">create</a>(\*\*<a href="src/telnyx/types/room_composition_create_params.py">params</a>) -> <a href="./src/telnyx/types/room_composition_create_response.py">RoomCompositionCreateResponse</a></code>
- <code title="get /room_compositions/{room_composition_id}">client.room_compositions.<a href="./src/telnyx/resources/room_compositions.py">retrieve</a>(room_composition_id) -> <a href="./src/telnyx/types/room_composition_retrieve_response.py">RoomCompositionRetrieveResponse</a></code>
- <code title="get /room_compositions">client.room_compositions.<a href="./src/telnyx/resources/room_compositions.py">list</a>(\*\*<a href="src/telnyx/types/room_composition_list_params.py">params</a>) -> <a href="./src/telnyx/types/room_composition.py">SyncDefaultFlatPagination[RoomComposition]</a></code>
- <code title="delete /room_compositions/{room_composition_id}">client.room_compositions.<a href="./src/telnyx/resources/room_compositions.py">delete</a>(room_composition_id) -> None</code>

# RoomParticipants

Types:

```python
from telnyx.types import RoomParticipantRetrieveResponse
```

Methods:

- <code title="get /room_participants/{room_participant_id}">client.room_participants.<a href="./src/telnyx/resources/room_participants.py">retrieve</a>(room_participant_id) -> <a href="./src/telnyx/types/room_participant_retrieve_response.py">RoomParticipantRetrieveResponse</a></code>
- <code title="get /room_participants">client.room_participants.<a href="./src/telnyx/resources/room_participants.py">list</a>(\*\*<a href="src/telnyx/types/room_participant_list_params.py">params</a>) -> <a href="./src/telnyx/types/shared/room_participant.py">SyncDefaultFlatPagination[RoomParticipant]</a></code>

# RoomRecordings

Types:

```python
from telnyx.types import (
    RoomRecording,
    RoomRecordingRetrieveResponse,
    RoomRecordingDeleteBulkResponse,
)
```

Methods:

- <code title="get /room_recordings/{room_recording_id}">client.room_recordings.<a href="./src/telnyx/resources/room_recordings.py">retrieve</a>(room_recording_id) -> <a href="./src/telnyx/types/room_recording_retrieve_response.py">RoomRecordingRetrieveResponse</a></code>
- <code title="get /room_recordings">client.room_recordings.<a href="./src/telnyx/resources/room_recordings.py">list</a>(\*\*<a href="src/telnyx/types/room_recording_list_params.py">params</a>) -> <a href="./src/telnyx/types/room_recording.py">SyncDefaultFlatPagination[RoomRecording]</a></code>
- <code title="delete /room_recordings/{room_recording_id}">client.room_recordings.<a href="./src/telnyx/resources/room_recordings.py">delete</a>(room_recording_id) -> None</code>
- <code title="delete /room_recordings">client.room_recordings.<a href="./src/telnyx/resources/room_recordings.py">delete_bulk</a>(\*\*<a href="src/telnyx/types/room_recording_delete_bulk_params.py">params</a>) -> <a href="./src/telnyx/types/room_recording_delete_bulk_response.py">RoomRecordingDeleteBulkResponse</a></code>

# Rooms

Types:

```python
from telnyx.types import (
    Room,
    RoomSession,
    RoomCreateResponse,
    RoomRetrieveResponse,
    RoomUpdateResponse,
)
```

Methods:

- <code title="post /rooms">client.rooms.<a href="./src/telnyx/resources/rooms/rooms.py">create</a>(\*\*<a href="src/telnyx/types/room_create_params.py">params</a>) -> <a href="./src/telnyx/types/room_create_response.py">RoomCreateResponse</a></code>
- <code title="get /rooms/{room_id}">client.rooms.<a href="./src/telnyx/resources/rooms/rooms.py">retrieve</a>(room_id, \*\*<a href="src/telnyx/types/room_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/room_retrieve_response.py">RoomRetrieveResponse</a></code>
- <code title="patch /rooms/{room_id}">client.rooms.<a href="./src/telnyx/resources/rooms/rooms.py">update</a>(room_id, \*\*<a href="src/telnyx/types/room_update_params.py">params</a>) -> <a href="./src/telnyx/types/room_update_response.py">RoomUpdateResponse</a></code>
- <code title="get /rooms">client.rooms.<a href="./src/telnyx/resources/rooms/rooms.py">list</a>(\*\*<a href="src/telnyx/types/room_list_params.py">params</a>) -> <a href="./src/telnyx/types/room.py">SyncDefaultFlatPagination[Room]</a></code>
- <code title="delete /rooms/{room_id}">client.rooms.<a href="./src/telnyx/resources/rooms/rooms.py">delete</a>(room_id) -> None</code>

## Actions

Types:

```python
from telnyx.types.rooms import (
    ActionGenerateJoinClientTokenResponse,
    ActionRefreshClientTokenResponse,
)
```

Methods:

- <code title="post /rooms/{room_id}/actions/generate_join_client_token">client.rooms.actions.<a href="./src/telnyx/resources/rooms/actions.py">generate_join_client_token</a>(room_id, \*\*<a href="src/telnyx/types/rooms/action_generate_join_client_token_params.py">params</a>) -> <a href="./src/telnyx/types/rooms/action_generate_join_client_token_response.py">ActionGenerateJoinClientTokenResponse</a></code>
- <code title="post /rooms/{room_id}/actions/refresh_client_token">client.rooms.actions.<a href="./src/telnyx/resources/rooms/actions.py">refresh_client_token</a>(room_id, \*\*<a href="src/telnyx/types/rooms/action_refresh_client_token_params.py">params</a>) -> <a href="./src/telnyx/types/rooms/action_refresh_client_token_response.py">ActionRefreshClientTokenResponse</a></code>

## Sessions

Types:

```python
from telnyx.types.rooms import SessionRetrieveResponse
```

Methods:

- <code title="get /room_sessions/{room_session_id}">client.rooms.sessions.<a href="./src/telnyx/resources/rooms/sessions/sessions.py">retrieve</a>(room_session_id, \*\*<a href="src/telnyx/types/rooms/session_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/rooms/session_retrieve_response.py">SessionRetrieveResponse</a></code>
- <code title="get /room_sessions">client.rooms.sessions.<a href="./src/telnyx/resources/rooms/sessions/sessions.py">list_0</a>(\*\*<a href="src/telnyx/types/rooms/session_list_0_params.py">params</a>) -> <a href="./src/telnyx/types/room_session.py">SyncDefaultFlatPagination[RoomSession]</a></code>
- <code title="get /rooms/{room_id}/sessions">client.rooms.sessions.<a href="./src/telnyx/resources/rooms/sessions/sessions.py">list_1</a>(room_id, \*\*<a href="src/telnyx/types/rooms/session_list_1_params.py">params</a>) -> <a href="./src/telnyx/types/room_session.py">SyncDefaultFlatPagination[RoomSession]</a></code>
- <code title="get /room_sessions/{room_session_id}/participants">client.rooms.sessions.<a href="./src/telnyx/resources/rooms/sessions/sessions.py">retrieve_participants</a>(room_session_id, \*\*<a href="src/telnyx/types/rooms/session_retrieve_participants_params.py">params</a>) -> <a href="./src/telnyx/types/shared/room_participant.py">SyncDefaultFlatPagination[RoomParticipant]</a></code>

### Actions

Types:

```python
from telnyx.types.rooms.sessions import (
    ActionsParticipantsRequest,
    ActionEndResponse,
    ActionKickResponse,
    ActionMuteResponse,
    ActionUnmuteResponse,
)
```

Methods:

- <code title="post /room_sessions/{room_session_id}/actions/end">client.rooms.sessions.actions.<a href="./src/telnyx/resources/rooms/sessions/actions.py">end</a>(room_session_id) -> <a href="./src/telnyx/types/rooms/sessions/action_end_response.py">ActionEndResponse</a></code>
- <code title="post /room_sessions/{room_session_id}/actions/kick">client.rooms.sessions.actions.<a href="./src/telnyx/resources/rooms/sessions/actions.py">kick</a>(room_session_id, \*\*<a href="src/telnyx/types/rooms/sessions/action_kick_params.py">params</a>) -> <a href="./src/telnyx/types/rooms/sessions/action_kick_response.py">ActionKickResponse</a></code>
- <code title="post /room_sessions/{room_session_id}/actions/mute">client.rooms.sessions.actions.<a href="./src/telnyx/resources/rooms/sessions/actions.py">mute</a>(room_session_id, \*\*<a href="src/telnyx/types/rooms/sessions/action_mute_params.py">params</a>) -> <a href="./src/telnyx/types/rooms/sessions/action_mute_response.py">ActionMuteResponse</a></code>
- <code title="post /room_sessions/{room_session_id}/actions/unmute">client.rooms.sessions.actions.<a href="./src/telnyx/resources/rooms/sessions/actions.py">unmute</a>(room_session_id, \*\*<a href="src/telnyx/types/rooms/sessions/action_unmute_params.py">params</a>) -> <a href="./src/telnyx/types/rooms/sessions/action_unmute_response.py">ActionUnmuteResponse</a></code>

# Seti

Types:

```python
from telnyx.types import SetiRetrieveBlackBoxTestResultsResponse
```

Methods:

- <code title="get /seti/black_box_test_results">client.seti.<a href="./src/telnyx/resources/seti.py">retrieve_black_box_test_results</a>(\*\*<a href="src/telnyx/types/seti_retrieve_black_box_test_results_params.py">params</a>) -> <a href="./src/telnyx/types/seti_retrieve_black_box_test_results_response.py">SetiRetrieveBlackBoxTestResultsResponse</a></code>

# ShortCodes

Types:

```python
from telnyx.types import ShortCodeRetrieveResponse, ShortCodeUpdateResponse
```

Methods:

- <code title="get /short_codes/{id}">client.short_codes.<a href="./src/telnyx/resources/short_codes.py">retrieve</a>(id) -> <a href="./src/telnyx/types/short_code_retrieve_response.py">ShortCodeRetrieveResponse</a></code>
- <code title="patch /short_codes/{id}">client.short_codes.<a href="./src/telnyx/resources/short_codes.py">update</a>(id, \*\*<a href="src/telnyx/types/short_code_update_params.py">params</a>) -> <a href="./src/telnyx/types/short_code_update_response.py">ShortCodeUpdateResponse</a></code>
- <code title="get /short_codes">client.short_codes.<a href="./src/telnyx/resources/short_codes.py">list</a>(\*\*<a href="src/telnyx/types/short_code_list_params.py">params</a>) -> <a href="./src/telnyx/types/shared/short_code.py">SyncDefaultFlatPagination[ShortCode]</a></code>

# SimCardDataUsageNotifications

Types:

```python
from telnyx.types import (
    SimCardDataUsageNotification,
    SimCardDataUsageNotificationCreateResponse,
    SimCardDataUsageNotificationRetrieveResponse,
    SimCardDataUsageNotificationUpdateResponse,
    SimCardDataUsageNotificationDeleteResponse,
)
```

Methods:

- <code title="post /sim_card_data_usage_notifications">client.sim_card_data_usage_notifications.<a href="./src/telnyx/resources/sim_card_data_usage_notifications.py">create</a>(\*\*<a href="src/telnyx/types/sim_card_data_usage_notification_create_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_data_usage_notification_create_response.py">SimCardDataUsageNotificationCreateResponse</a></code>
- <code title="get /sim_card_data_usage_notifications/{id}">client.sim_card_data_usage_notifications.<a href="./src/telnyx/resources/sim_card_data_usage_notifications.py">retrieve</a>(id) -> <a href="./src/telnyx/types/sim_card_data_usage_notification_retrieve_response.py">SimCardDataUsageNotificationRetrieveResponse</a></code>
- <code title="patch /sim_card_data_usage_notifications/{id}">client.sim_card_data_usage_notifications.<a href="./src/telnyx/resources/sim_card_data_usage_notifications.py">update</a>(sim_card_data_usage_notification_id, \*\*<a href="src/telnyx/types/sim_card_data_usage_notification_update_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_data_usage_notification_update_response.py">SimCardDataUsageNotificationUpdateResponse</a></code>
- <code title="get /sim_card_data_usage_notifications">client.sim_card_data_usage_notifications.<a href="./src/telnyx/resources/sim_card_data_usage_notifications.py">list</a>(\*\*<a href="src/telnyx/types/sim_card_data_usage_notification_list_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_data_usage_notification.py">SyncDefaultFlatPagination[SimCardDataUsageNotification]</a></code>
- <code title="delete /sim_card_data_usage_notifications/{id}">client.sim_card_data_usage_notifications.<a href="./src/telnyx/resources/sim_card_data_usage_notifications.py">delete</a>(id) -> <a href="./src/telnyx/types/sim_card_data_usage_notification_delete_response.py">SimCardDataUsageNotificationDeleteResponse</a></code>

# SimCardGroups

Types:

```python
from telnyx.types import (
    ConsumedData,
    SimCardGroup,
    SimCardGroupCreateResponse,
    SimCardGroupRetrieveResponse,
    SimCardGroupUpdateResponse,
    SimCardGroupListResponse,
    SimCardGroupDeleteResponse,
)
```

Methods:

- <code title="post /sim_card_groups">client.sim_card_groups.<a href="./src/telnyx/resources/sim_card_groups/sim_card_groups.py">create</a>(\*\*<a href="src/telnyx/types/sim_card_group_create_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_group_create_response.py">SimCardGroupCreateResponse</a></code>
- <code title="get /sim_card_groups/{id}">client.sim_card_groups.<a href="./src/telnyx/resources/sim_card_groups/sim_card_groups.py">retrieve</a>(id, \*\*<a href="src/telnyx/types/sim_card_group_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_group_retrieve_response.py">SimCardGroupRetrieveResponse</a></code>
- <code title="patch /sim_card_groups/{id}">client.sim_card_groups.<a href="./src/telnyx/resources/sim_card_groups/sim_card_groups.py">update</a>(id, \*\*<a href="src/telnyx/types/sim_card_group_update_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_group_update_response.py">SimCardGroupUpdateResponse</a></code>
- <code title="get /sim_card_groups">client.sim_card_groups.<a href="./src/telnyx/resources/sim_card_groups/sim_card_groups.py">list</a>(\*\*<a href="src/telnyx/types/sim_card_group_list_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_group_list_response.py">SyncDefaultFlatPagination[SimCardGroupListResponse]</a></code>
- <code title="delete /sim_card_groups/{id}">client.sim_card_groups.<a href="./src/telnyx/resources/sim_card_groups/sim_card_groups.py">delete</a>(id) -> <a href="./src/telnyx/types/sim_card_group_delete_response.py">SimCardGroupDeleteResponse</a></code>

## Actions

Types:

```python
from telnyx.types.sim_card_groups import (
    SimCardGroupAction,
    ActionRetrieveResponse,
    ActionRemovePrivateWirelessGatewayResponse,
    ActionRemoveWirelessBlocklistResponse,
    ActionSetPrivateWirelessGatewayResponse,
    ActionSetWirelessBlocklistResponse,
)
```

Methods:

- <code title="get /sim_card_group_actions/{id}">client.sim_card_groups.actions.<a href="./src/telnyx/resources/sim_card_groups/actions.py">retrieve</a>(id) -> <a href="./src/telnyx/types/sim_card_groups/action_retrieve_response.py">ActionRetrieveResponse</a></code>
- <code title="get /sim_card_group_actions">client.sim_card_groups.actions.<a href="./src/telnyx/resources/sim_card_groups/actions.py">list</a>(\*\*<a href="src/telnyx/types/sim_card_groups/action_list_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_groups/sim_card_group_action.py">SyncDefaultFlatPagination[SimCardGroupAction]</a></code>
- <code title="post /sim_card_groups/{id}/actions/remove_private_wireless_gateway">client.sim_card_groups.actions.<a href="./src/telnyx/resources/sim_card_groups/actions.py">remove_private_wireless_gateway</a>(id) -> <a href="./src/telnyx/types/sim_card_groups/action_remove_private_wireless_gateway_response.py">ActionRemovePrivateWirelessGatewayResponse</a></code>
- <code title="post /sim_card_groups/{id}/actions/remove_wireless_blocklist">client.sim_card_groups.actions.<a href="./src/telnyx/resources/sim_card_groups/actions.py">remove_wireless_blocklist</a>(id) -> <a href="./src/telnyx/types/sim_card_groups/action_remove_wireless_blocklist_response.py">ActionRemoveWirelessBlocklistResponse</a></code>
- <code title="post /sim_card_groups/{id}/actions/set_private_wireless_gateway">client.sim_card_groups.actions.<a href="./src/telnyx/resources/sim_card_groups/actions.py">set_private_wireless_gateway</a>(id, \*\*<a href="src/telnyx/types/sim_card_groups/action_set_private_wireless_gateway_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_groups/action_set_private_wireless_gateway_response.py">ActionSetPrivateWirelessGatewayResponse</a></code>
- <code title="post /sim_card_groups/{id}/actions/set_wireless_blocklist">client.sim_card_groups.actions.<a href="./src/telnyx/resources/sim_card_groups/actions.py">set_wireless_blocklist</a>(id, \*\*<a href="src/telnyx/types/sim_card_groups/action_set_wireless_blocklist_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_groups/action_set_wireless_blocklist_response.py">ActionSetWirelessBlocklistResponse</a></code>

# SimCardOrderPreview

Types:

```python
from telnyx.types import SimCardOrderPreviewPreviewResponse
```

Methods:

- <code title="post /sim_card_order_preview">client.sim_card_order_preview.<a href="./src/telnyx/resources/sim_card_order_preview.py">preview</a>(\*\*<a href="src/telnyx/types/sim_card_order_preview_preview_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_order_preview_preview_response.py">SimCardOrderPreviewPreviewResponse</a></code>

# SimCardOrders

Types:

```python
from telnyx.types import SimCardOrder, SimCardOrderCreateResponse, SimCardOrderRetrieveResponse
```

Methods:

- <code title="post /sim_card_orders">client.sim_card_orders.<a href="./src/telnyx/resources/sim_card_orders.py">create</a>(\*\*<a href="src/telnyx/types/sim_card_order_create_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_order_create_response.py">SimCardOrderCreateResponse</a></code>
- <code title="get /sim_card_orders/{id}">client.sim_card_orders.<a href="./src/telnyx/resources/sim_card_orders.py">retrieve</a>(id) -> <a href="./src/telnyx/types/sim_card_order_retrieve_response.py">SimCardOrderRetrieveResponse</a></code>
- <code title="get /sim_card_orders">client.sim_card_orders.<a href="./src/telnyx/resources/sim_card_orders.py">list</a>(\*\*<a href="src/telnyx/types/sim_card_order_list_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_order.py">SyncDefaultFlatPagination[SimCardOrder]</a></code>

# SimCards

Types:

```python
from telnyx.types import (
    SimCard,
    SimCardRetrieveResponse,
    SimCardUpdateResponse,
    SimCardDeleteResponse,
    SimCardGetActivationCodeResponse,
    SimCardGetDeviceDetailsResponse,
    SimCardGetPublicIPResponse,
    SimCardListWirelessConnectivityLogsResponse,
)
```

Methods:

- <code title="get /sim_cards/{id}">client.sim_cards.<a href="./src/telnyx/resources/sim_cards/sim_cards.py">retrieve</a>(id, \*\*<a href="src/telnyx/types/sim_card_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_retrieve_response.py">SimCardRetrieveResponse</a></code>
- <code title="patch /sim_cards/{id}">client.sim_cards.<a href="./src/telnyx/resources/sim_cards/sim_cards.py">update</a>(sim_card_id, \*\*<a href="src/telnyx/types/sim_card_update_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_update_response.py">SimCardUpdateResponse</a></code>
- <code title="get /sim_cards">client.sim_cards.<a href="./src/telnyx/resources/sim_cards/sim_cards.py">list</a>(\*\*<a href="src/telnyx/types/sim_card_list_params.py">params</a>) -> <a href="./src/telnyx/types/shared/simple_sim_card.py">SyncDefaultFlatPagination[SimpleSimCard]</a></code>
- <code title="delete /sim_cards/{id}">client.sim_cards.<a href="./src/telnyx/resources/sim_cards/sim_cards.py">delete</a>(id, \*\*<a href="src/telnyx/types/sim_card_delete_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_delete_response.py">SimCardDeleteResponse</a></code>
- <code title="get /sim_cards/{id}/activation_code">client.sim_cards.<a href="./src/telnyx/resources/sim_cards/sim_cards.py">get_activation_code</a>(id) -> <a href="./src/telnyx/types/sim_card_get_activation_code_response.py">SimCardGetActivationCodeResponse</a></code>
- <code title="get /sim_cards/{id}/device_details">client.sim_cards.<a href="./src/telnyx/resources/sim_cards/sim_cards.py">get_device_details</a>(id) -> <a href="./src/telnyx/types/sim_card_get_device_details_response.py">SimCardGetDeviceDetailsResponse</a></code>
- <code title="get /sim_cards/{id}/public_ip">client.sim_cards.<a href="./src/telnyx/resources/sim_cards/sim_cards.py">get_public_ip</a>(id) -> <a href="./src/telnyx/types/sim_card_get_public_ip_response.py">SimCardGetPublicIPResponse</a></code>
- <code title="get /sim_cards/{id}/wireless_connectivity_logs">client.sim_cards.<a href="./src/telnyx/resources/sim_cards/sim_cards.py">list_wireless_connectivity_logs</a>(id, \*\*<a href="src/telnyx/types/sim_card_list_wireless_connectivity_logs_params.py">params</a>) -> <a href="./src/telnyx/types/sim_card_list_wireless_connectivity_logs_response.py">SyncDefaultFlatPagination[SimCardListWirelessConnectivityLogsResponse]</a></code>

## Actions

Types:

```python
from telnyx.types.sim_cards import (
    BulkSimCardAction,
    SimCardAction,
    ActionRetrieveResponse,
    ActionBulkDisableVoiceResponse,
    ActionBulkEnableVoiceResponse,
    ActionBulkSetPublicIPsResponse,
    ActionDisableResponse,
    ActionDisableVoiceResponse,
    ActionEnableResponse,
    ActionEnableVoiceResponse,
    ActionRemovePublicIPResponse,
    ActionSetPublicIPResponse,
    ActionSetStandbyResponse,
    ActionValidateRegistrationCodesResponse,
)
```

Methods:

- <code title="get /sim_card_actions/{id}">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">retrieve</a>(id) -> <a href="./src/telnyx/types/sim_cards/action_retrieve_response.py">ActionRetrieveResponse</a></code>
- <code title="get /sim_card_actions">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">list</a>(\*\*<a href="src/telnyx/types/sim_cards/action_list_params.py">params</a>) -> <a href="./src/telnyx/types/sim_cards/sim_card_action.py">SyncDefaultFlatPagination[SimCardAction]</a></code>
- <code title="post /sim_cards/actions/bulk_disable_voice">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">bulk_disable_voice</a>(\*\*<a href="src/telnyx/types/sim_cards/action_bulk_disable_voice_params.py">params</a>) -> <a href="./src/telnyx/types/sim_cards/action_bulk_disable_voice_response.py">ActionBulkDisableVoiceResponse</a></code>
- <code title="post /sim_cards/actions/bulk_enable_voice">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">bulk_enable_voice</a>(\*\*<a href="src/telnyx/types/sim_cards/action_bulk_enable_voice_params.py">params</a>) -> <a href="./src/telnyx/types/sim_cards/action_bulk_enable_voice_response.py">ActionBulkEnableVoiceResponse</a></code>
- <code title="post /sim_cards/actions/bulk_set_public_ips">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">bulk_set_public_ips</a>(\*\*<a href="src/telnyx/types/sim_cards/action_bulk_set_public_ips_params.py">params</a>) -> <a href="./src/telnyx/types/sim_cards/action_bulk_set_public_ips_response.py">ActionBulkSetPublicIPsResponse</a></code>
- <code title="post /sim_cards/{id}/actions/disable">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">disable</a>(id) -> <a href="./src/telnyx/types/sim_cards/action_disable_response.py">ActionDisableResponse</a></code>
- <code title="post /sim_cards/{id}/actions/disable_voice">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">disable_voice</a>(id) -> <a href="./src/telnyx/types/sim_cards/action_disable_voice_response.py">ActionDisableVoiceResponse</a></code>
- <code title="post /sim_cards/{id}/actions/enable">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">enable</a>(id) -> <a href="./src/telnyx/types/sim_cards/action_enable_response.py">ActionEnableResponse</a></code>
- <code title="post /sim_cards/{id}/actions/enable_voice">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">enable_voice</a>(id, \*\*<a href="src/telnyx/types/sim_cards/action_enable_voice_params.py">params</a>) -> <a href="./src/telnyx/types/sim_cards/action_enable_voice_response.py">ActionEnableVoiceResponse</a></code>
- <code title="post /sim_cards/{id}/actions/remove_public_ip">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">remove_public_ip</a>(id) -> <a href="./src/telnyx/types/sim_cards/action_remove_public_ip_response.py">ActionRemovePublicIPResponse</a></code>
- <code title="post /sim_cards/{id}/actions/set_public_ip">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">set_public_ip</a>(id, \*\*<a href="src/telnyx/types/sim_cards/action_set_public_ip_params.py">params</a>) -> <a href="./src/telnyx/types/sim_cards/action_set_public_ip_response.py">ActionSetPublicIPResponse</a></code>
- <code title="post /sim_cards/{id}/actions/set_standby">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">set_standby</a>(id) -> <a href="./src/telnyx/types/sim_cards/action_set_standby_response.py">ActionSetStandbyResponse</a></code>
- <code title="post /sim_cards/actions/validate_registration_codes">client.sim_cards.actions.<a href="./src/telnyx/resources/sim_cards/actions.py">validate_registration_codes</a>(\*\*<a href="src/telnyx/types/sim_cards/action_validate_registration_codes_params.py">params</a>) -> <a href="./src/telnyx/types/sim_cards/action_validate_registration_codes_response.py">ActionValidateRegistrationCodesResponse</a></code>

# SiprecConnectors

Types:

```python
from telnyx.types import SiprecConnectorResponse
```

Methods:

- <code title="post /siprec_connectors">client.siprec_connectors.<a href="./src/telnyx/resources/siprec_connectors.py">create</a>(\*\*<a href="src/telnyx/types/siprec_connector_create_params.py">params</a>) -> <a href="./src/telnyx/types/siprec_connector_response.py">SiprecConnectorResponse</a></code>
- <code title="get /siprec_connectors/{connector_name}">client.siprec_connectors.<a href="./src/telnyx/resources/siprec_connectors.py">retrieve</a>(connector_name) -> <a href="./src/telnyx/types/siprec_connector_response.py">SiprecConnectorResponse</a></code>
- <code title="delete /siprec_connectors/{connector_name}">client.siprec_connectors.<a href="./src/telnyx/resources/siprec_connectors.py">delete</a>(connector_name) -> None</code>

# Storage

Types:

```python
from telnyx.types import StorageListMigrationSourceCoverageResponse
```

Methods:

- <code title="get /storage/migration_source_coverage">client.storage.<a href="./src/telnyx/resources/storage/storage.py">list_migration_source_coverage</a>() -> <a href="./src/telnyx/types/storage_list_migration_source_coverage_response.py">StorageListMigrationSourceCoverageResponse</a></code>

## Buckets

Types:

```python
from telnyx.types.storage import BucketCreatePresignedURLResponse
```

Methods:

- <code title="post /storage/buckets/{bucketName}/{objectName}/presigned_url">client.storage.buckets.<a href="./src/telnyx/resources/storage/buckets/buckets.py">create_presigned_url</a>(object_name, \*, bucket_name, \*\*<a href="src/telnyx/types/storage/bucket_create_presigned_url_params.py">params</a>) -> <a href="./src/telnyx/types/storage/bucket_create_presigned_url_response.py">BucketCreatePresignedURLResponse</a></code>

### SslCertificate

Types:

```python
from telnyx.types.storage.buckets import (
    SslCertificate,
    SslCertificateCreateResponse,
    SslCertificateRetrieveResponse,
    SslCertificateDeleteResponse,
)
```

Methods:

- <code title="put /storage/buckets/{bucketName}/ssl_certificate">client.storage.buckets.ssl_certificate.<a href="./src/telnyx/resources/storage/buckets/ssl_certificate.py">create</a>(bucket_name, \*\*<a href="src/telnyx/types/storage/buckets/ssl_certificate_create_params.py">params</a>) -> <a href="./src/telnyx/types/storage/buckets/ssl_certificate_create_response.py">SslCertificateCreateResponse</a></code>
- <code title="get /storage/buckets/{bucketName}/ssl_certificate">client.storage.buckets.ssl_certificate.<a href="./src/telnyx/resources/storage/buckets/ssl_certificate.py">retrieve</a>(bucket_name) -> <a href="./src/telnyx/types/storage/buckets/ssl_certificate_retrieve_response.py">SslCertificateRetrieveResponse</a></code>
- <code title="delete /storage/buckets/{bucketName}/ssl_certificate">client.storage.buckets.ssl_certificate.<a href="./src/telnyx/resources/storage/buckets/ssl_certificate.py">delete</a>(bucket_name) -> <a href="./src/telnyx/types/storage/buckets/ssl_certificate_delete_response.py">SslCertificateDeleteResponse</a></code>

### Usage

Types:

```python
from telnyx.types.storage.buckets import (
    PaginationMetaSimple,
    UsageGetAPIUsageResponse,
    UsageGetBucketUsageResponse,
)
```

Methods:

- <code title="get /storage/buckets/{bucketName}/usage/api">client.storage.buckets.usage.<a href="./src/telnyx/resources/storage/buckets/usage.py">get_api_usage</a>(bucket_name, \*\*<a href="src/telnyx/types/storage/buckets/usage_get_api_usage_params.py">params</a>) -> <a href="./src/telnyx/types/storage/buckets/usage_get_api_usage_response.py">UsageGetAPIUsageResponse</a></code>
- <code title="get /storage/buckets/{bucketName}/usage/storage">client.storage.buckets.usage.<a href="./src/telnyx/resources/storage/buckets/usage.py">get_bucket_usage</a>(bucket_name) -> <a href="./src/telnyx/types/storage/buckets/usage_get_bucket_usage_response.py">UsageGetBucketUsageResponse</a></code>

## MigrationSources

Types:

```python
from telnyx.types.storage import (
    MigrationSourceParams,
    MigrationSourceCreateResponse,
    MigrationSourceRetrieveResponse,
    MigrationSourceListResponse,
    MigrationSourceDeleteResponse,
)
```

Methods:

- <code title="post /storage/migration_sources">client.storage.migration_sources.<a href="./src/telnyx/resources/storage/migration_sources.py">create</a>(\*\*<a href="src/telnyx/types/storage/migration_source_create_params.py">params</a>) -> <a href="./src/telnyx/types/storage/migration_source_create_response.py">MigrationSourceCreateResponse</a></code>
- <code title="get /storage/migration_sources/{id}">client.storage.migration_sources.<a href="./src/telnyx/resources/storage/migration_sources.py">retrieve</a>(id) -> <a href="./src/telnyx/types/storage/migration_source_retrieve_response.py">MigrationSourceRetrieveResponse</a></code>
- <code title="get /storage/migration_sources">client.storage.migration_sources.<a href="./src/telnyx/resources/storage/migration_sources.py">list</a>() -> <a href="./src/telnyx/types/storage/migration_source_list_response.py">MigrationSourceListResponse</a></code>
- <code title="delete /storage/migration_sources/{id}">client.storage.migration_sources.<a href="./src/telnyx/resources/storage/migration_sources.py">delete</a>(id) -> <a href="./src/telnyx/types/storage/migration_source_delete_response.py">MigrationSourceDeleteResponse</a></code>

## Migrations

Types:

```python
from telnyx.types.storage import (
    MigrationParams,
    MigrationCreateResponse,
    MigrationRetrieveResponse,
    MigrationListResponse,
)
```

Methods:

- <code title="post /storage/migrations">client.storage.migrations.<a href="./src/telnyx/resources/storage/migrations/migrations.py">create</a>(\*\*<a href="src/telnyx/types/storage/migration_create_params.py">params</a>) -> <a href="./src/telnyx/types/storage/migration_create_response.py">MigrationCreateResponse</a></code>
- <code title="get /storage/migrations/{id}">client.storage.migrations.<a href="./src/telnyx/resources/storage/migrations/migrations.py">retrieve</a>(id) -> <a href="./src/telnyx/types/storage/migration_retrieve_response.py">MigrationRetrieveResponse</a></code>
- <code title="get /storage/migrations">client.storage.migrations.<a href="./src/telnyx/resources/storage/migrations/migrations.py">list</a>() -> <a href="./src/telnyx/types/storage/migration_list_response.py">MigrationListResponse</a></code>

### Actions

Types:

```python
from telnyx.types.storage.migrations import ActionStopResponse
```

Methods:

- <code title="post /storage/migrations/{id}/actions/stop">client.storage.migrations.actions.<a href="./src/telnyx/resources/storage/migrations/actions.py">stop</a>(id) -> <a href="./src/telnyx/types/storage/migrations/action_stop_response.py">ActionStopResponse</a></code>

## Kvs

Types:

```python
from telnyx.types.storage import EdgeComputePaginationMeta, KvNamespace, KvNamespaceResponseWrapper
```

Methods:

- <code title="post /storage/kvs">client.storage.kvs.<a href="./src/telnyx/resources/storage/kvs/kvs.py">create</a>(\*\*<a href="src/telnyx/types/storage/kv_create_params.py">params</a>) -> <a href="./src/telnyx/types/storage/kv_namespace_response_wrapper.py">KvNamespaceResponseWrapper</a></code>
- <code title="get /storage/kvs/{id}">client.storage.kvs.<a href="./src/telnyx/resources/storage/kvs/kvs.py">retrieve</a>(id) -> <a href="./src/telnyx/types/storage/kv_namespace_response_wrapper.py">KvNamespaceResponseWrapper</a></code>
- <code title="get /storage/kvs">client.storage.kvs.<a href="./src/telnyx/resources/storage/kvs/kvs.py">list</a>(\*\*<a href="src/telnyx/types/storage/kv_list_params.py">params</a>) -> <a href="./src/telnyx/types/storage/kv_namespace.py">SyncDefaultFlatPagination[KvNamespace]</a></code>
- <code title="delete /storage/kvs/{id}">client.storage.kvs.<a href="./src/telnyx/resources/storage/kvs/kvs.py">delete</a>(id) -> <a href="./src/telnyx/types/storage/kv_namespace_response_wrapper.py">KvNamespaceResponseWrapper</a></code>

### Keys

Types:

```python
from telnyx.types.storage.kvs import KeyListResponse
```

Methods:

- <code title="get /storage/kvs/{id}/keys/{key}">client.storage.kvs.keys.<a href="./src/telnyx/resources/storage/kvs/keys.py">retrieve</a>(key, \*, id) -> BinaryAPIResponse</code>
- <code title="put /storage/kvs/{id}/keys/{key}">client.storage.kvs.keys.<a href="./src/telnyx/resources/storage/kvs/keys.py">update</a>(key, body, \*, id, \*\*<a href="src/telnyx/types/storage/kvs/key_update_params.py">params</a>) -> None</code>
- <code title="get /storage/kvs/{id}/keys">client.storage.kvs.keys.<a href="./src/telnyx/resources/storage/kvs/keys.py">list</a>(id, \*\*<a href="src/telnyx/types/storage/kvs/key_list_params.py">params</a>) -> <a href="./src/telnyx/types/storage/kvs/key_list_response.py">SyncCursorFlatPagination[KeyListResponse]</a></code>
- <code title="delete /storage/kvs/{id}/keys/{key}">client.storage.kvs.keys.<a href="./src/telnyx/resources/storage/kvs/keys.py">delete</a>(key, \*, id) -> None</code>

## Cloudfs

Types:

```python
from telnyx.types.storage import (
    CloudfsFilesystem,
    CloudfsFilesystemDetail,
    CloudfsFilesystemDetailResponseWrapper,
    CloudfsFilesystemResponseWrapper,
    CloudfsFilesystemStatus,
    CloudfListResponse,
)
```

Methods:

- <code title="post /storage/cloudfs">client.storage.cloudfs.<a href="./src/telnyx/resources/storage/cloudfs/cloudfs.py">create</a>(\*\*<a href="src/telnyx/types/storage/cloudf_create_params.py">params</a>) -> <a href="./src/telnyx/types/storage/cloudfs_filesystem_response_wrapper.py">CloudfsFilesystemResponseWrapper</a></code>
- <code title="get /storage/cloudfs/{id}">client.storage.cloudfs.<a href="./src/telnyx/resources/storage/cloudfs/cloudfs.py">retrieve</a>(id) -> <a href="./src/telnyx/types/storage/cloudfs_filesystem_detail_response_wrapper.py">CloudfsFilesystemDetailResponseWrapper</a></code>
- <code title="patch /storage/cloudfs/{id}">client.storage.cloudfs.<a href="./src/telnyx/resources/storage/cloudfs/cloudfs.py">update</a>(id, \*\*<a href="src/telnyx/types/storage/cloudf_update_params.py">params</a>) -> <a href="./src/telnyx/types/storage/cloudfs_filesystem_detail_response_wrapper.py">CloudfsFilesystemDetailResponseWrapper</a></code>
- <code title="get /storage/cloudfs">client.storage.cloudfs.<a href="./src/telnyx/resources/storage/cloudfs/cloudfs.py">list</a>(\*\*<a href="src/telnyx/types/storage/cloudf_list_params.py">params</a>) -> <a href="./src/telnyx/types/storage/cloudf_list_response.py">SyncCloudfsCursorPagination[CloudfListResponse]</a></code>
- <code title="delete /storage/cloudfs/{id}">client.storage.cloudfs.<a href="./src/telnyx/resources/storage/cloudfs/cloudfs.py">delete</a>(id) -> <a href="./src/telnyx/types/storage/cloudfs_filesystem_detail_response_wrapper.py">CloudfsFilesystemDetailResponseWrapper</a></code>

### Actions

Methods:

- <code title="post /storage/cloudfs/{id}/actions/rotate-meta-token">client.storage.cloudfs.actions.<a href="./src/telnyx/resources/storage/cloudfs/actions.py">rotate_meta_token</a>(id) -> <a href="./src/telnyx/types/storage/cloudfs_filesystem_response_wrapper.py">CloudfsFilesystemResponseWrapper</a></code>

## Sqldbs

Types:

```python
from telnyx.types.storage import SqlDatabase, SqlDatabaseResponseWrapper
```

Methods:

- <code title="post /storage/sqldbs">client.storage.sqldbs.<a href="./src/telnyx/resources/storage/sqldbs/sqldbs.py">create</a>(\*\*<a href="src/telnyx/types/storage/sqldb_create_params.py">params</a>) -> <a href="./src/telnyx/types/storage/sql_database_response_wrapper.py">SqlDatabaseResponseWrapper</a></code>
- <code title="get /storage/sqldbs/{id}">client.storage.sqldbs.<a href="./src/telnyx/resources/storage/sqldbs/sqldbs.py">retrieve</a>(id) -> <a href="./src/telnyx/types/storage/sql_database_response_wrapper.py">SqlDatabaseResponseWrapper</a></code>
- <code title="get /storage/sqldbs">client.storage.sqldbs.<a href="./src/telnyx/resources/storage/sqldbs/sqldbs.py">list</a>(\*\*<a href="src/telnyx/types/storage/sqldb_list_params.py">params</a>) -> <a href="./src/telnyx/types/storage/sql_database.py">SyncDefaultFlatPagination[SqlDatabase]</a></code>
- <code title="delete /storage/sqldbs/{id}">client.storage.sqldbs.<a href="./src/telnyx/resources/storage/sqldbs/sqldbs.py">delete</a>(id, \*\*<a href="src/telnyx/types/storage/sqldb_delete_params.py">params</a>) -> None</code>

### Actions

Types:

```python
from telnyx.types.storage.sqldbs import ActionQueryResponse
```

Methods:

- <code title="post /storage/sqldbs/{id}/actions/query">client.storage.sqldbs.actions.<a href="./src/telnyx/resources/storage/sqldbs/actions.py">query</a>(id, \*\*<a href="src/telnyx/types/storage/sqldbs/action_query_params.py">params</a>) -> <a href="./src/telnyx/types/storage/sqldbs/action_query_response.py">ActionQueryResponse</a></code>

# SubNumberOrders

Types:

```python
from telnyx.types import (
    SubNumberOrder,
    SubNumberOrderPhoneNumber,
    SubNumberOrderRegulatoryRequirement,
    SubNumberOrderRetrieveResponse,
    SubNumberOrderUpdateResponse,
    SubNumberOrderListResponse,
    SubNumberOrderCancelResponse,
    SubNumberOrderUpdateRequirementGroupResponse,
)
```

Methods:

- <code title="get /sub_number_orders/{sub_number_order_id}">client.sub_number_orders.<a href="./src/telnyx/resources/sub_number_orders.py">retrieve</a>(sub_number_order_id, \*\*<a href="src/telnyx/types/sub_number_order_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/sub_number_order_retrieve_response.py">SubNumberOrderRetrieveResponse</a></code>
- <code title="patch /sub_number_orders/{sub_number_order_id}">client.sub_number_orders.<a href="./src/telnyx/resources/sub_number_orders.py">update</a>(sub_number_order_id, \*\*<a href="src/telnyx/types/sub_number_order_update_params.py">params</a>) -> <a href="./src/telnyx/types/sub_number_order_update_response.py">SubNumberOrderUpdateResponse</a></code>
- <code title="get /sub_number_orders">client.sub_number_orders.<a href="./src/telnyx/resources/sub_number_orders.py">list</a>(\*\*<a href="src/telnyx/types/sub_number_order_list_params.py">params</a>) -> <a href="./src/telnyx/types/sub_number_order_list_response.py">SubNumberOrderListResponse</a></code>
- <code title="patch /sub_number_orders/{sub_number_order_id}/cancel">client.sub_number_orders.<a href="./src/telnyx/resources/sub_number_orders.py">cancel</a>(sub_number_order_id) -> <a href="./src/telnyx/types/sub_number_order_cancel_response.py">SubNumberOrderCancelResponse</a></code>
- <code title="post /sub_number_orders/{id}/requirement_group">client.sub_number_orders.<a href="./src/telnyx/resources/sub_number_orders.py">update_requirement_group</a>(id, \*\*<a href="src/telnyx/types/sub_number_order_update_requirement_group_params.py">params</a>) -> <a href="./src/telnyx/types/sub_number_order_update_requirement_group_response.py">SubNumberOrderUpdateRequirementGroupResponse</a></code>

# SubNumberOrdersReport

Types:

```python
from telnyx.types import (
    SubNumberOrdersReport,
    SubNumberOrdersReportCreateResponse,
    SubNumberOrdersReportRetrieveResponse,
    SubNumberOrdersReportDownloadResponse,
)
```

Methods:

- <code title="post /sub_number_orders_report">client.sub_number_orders_report.<a href="./src/telnyx/resources/sub_number_orders_report.py">create</a>(\*\*<a href="src/telnyx/types/sub_number_orders_report_create_params.py">params</a>) -> <a href="./src/telnyx/types/sub_number_orders_report_create_response.py">SubNumberOrdersReportCreateResponse</a></code>
- <code title="get /sub_number_orders_report/{report_id}">client.sub_number_orders_report.<a href="./src/telnyx/resources/sub_number_orders_report.py">retrieve</a>(report_id) -> <a href="./src/telnyx/types/sub_number_orders_report_retrieve_response.py">SubNumberOrdersReportRetrieveResponse</a></code>
- <code title="get /sub_number_orders_report/{report_id}/download">client.sub_number_orders_report.<a href="./src/telnyx/resources/sub_number_orders_report.py">download</a>(report_id) -> str</code>

# TelephonyCredentials

Types:

```python
from telnyx.types import (
    TelephonyCredential,
    TokenMaterial,
    TelephonyCredentialCreateResponse,
    TelephonyCredentialRetrieveResponse,
    TelephonyCredentialUpdateResponse,
    TelephonyCredentialDeleteResponse,
    TelephonyCredentialCreateTokenResponse,
    TelephonyCredentialRetrieveTokenMaterialResponse,
)
```

Methods:

- <code title="post /telephony_credentials">client.telephony_credentials.<a href="./src/telnyx/resources/telephony_credentials.py">create</a>(\*\*<a href="src/telnyx/types/telephony_credential_create_params.py">params</a>) -> <a href="./src/telnyx/types/telephony_credential_create_response.py">TelephonyCredentialCreateResponse</a></code>
- <code title="get /telephony_credentials/{id}">client.telephony_credentials.<a href="./src/telnyx/resources/telephony_credentials.py">retrieve</a>(id) -> <a href="./src/telnyx/types/telephony_credential_retrieve_response.py">TelephonyCredentialRetrieveResponse</a></code>
- <code title="patch /telephony_credentials/{id}">client.telephony_credentials.<a href="./src/telnyx/resources/telephony_credentials.py">update</a>(id, \*\*<a href="src/telnyx/types/telephony_credential_update_params.py">params</a>) -> <a href="./src/telnyx/types/telephony_credential_update_response.py">TelephonyCredentialUpdateResponse</a></code>
- <code title="get /telephony_credentials">client.telephony_credentials.<a href="./src/telnyx/resources/telephony_credentials.py">list</a>(\*\*<a href="src/telnyx/types/telephony_credential_list_params.py">params</a>) -> <a href="./src/telnyx/types/telephony_credential.py">SyncDefaultFlatPagination[TelephonyCredential]</a></code>
- <code title="delete /telephony_credentials/{id}">client.telephony_credentials.<a href="./src/telnyx/resources/telephony_credentials.py">delete</a>(id) -> <a href="./src/telnyx/types/telephony_credential_delete_response.py">TelephonyCredentialDeleteResponse</a></code>
- <code title="post /telephony_credentials/{id}/token">client.telephony_credentials.<a href="./src/telnyx/resources/telephony_credentials.py">create_token</a>(id) -> str</code>
- <code title="get /telephony_credentials/{id}/token_material">client.telephony_credentials.<a href="./src/telnyx/resources/telephony_credentials.py">retrieve_token_material</a>(id) -> <a href="./src/telnyx/types/telephony_credential_retrieve_token_material_response.py">TelephonyCredentialRetrieveTokenMaterialResponse</a></code>

# Texml

Types:

```python
from telnyx.types import TexmlInitiateAICallResponse, TexmlSecretsResponse
```

Methods:

- <code title="post /texml/ai_calls/{connection_id}">client.texml.<a href="./src/telnyx/resources/texml/texml.py">initiate_ai_call</a>(connection_id, \*\*<a href="src/telnyx/types/texml_initiate_ai_call_params.py">params</a>) -> <a href="./src/telnyx/types/texml_initiate_ai_call_response.py">TexmlInitiateAICallResponse</a></code>
- <code title="post /texml/secrets">client.texml.<a href="./src/telnyx/resources/texml/texml.py">secrets</a>(\*\*<a href="src/telnyx/types/texml_secrets_params.py">params</a>) -> <a href="./src/telnyx/types/texml_secrets_response.py">TexmlSecretsResponse</a></code>

## Calls

Types:

```python
from telnyx.types.texml import CallCreateResponse
```

Methods:

- <code title="post /texml/calls/{connection_id}">client.texml.calls.<a href="./src/telnyx/resources/texml/calls.py">create</a>(connection_id, \*\*<a href="src/telnyx/types/texml/call_create_params.py">params</a>) -> <a href="./src/telnyx/types/texml/call_create_response.py">CallCreateResponse</a></code>

## Accounts

Types:

```python
from telnyx.types.texml import (
    TexmlGetCallRecordingResponseBody,
    TexmlRecordingSubresourcesUris,
    AccountRetrieveTranscriptionsJsonResponse,
)
```

Methods:

- <code title="get /texml/Accounts/{account_sid}/Recordings.json">client.texml.accounts.<a href="./src/telnyx/resources/texml/accounts/accounts.py">retrieve_recordings_json</a>(account_sid, \*\*<a href="src/telnyx/types/texml/account_retrieve_recordings_json_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/calls/texml_get_call_recordings_response_body.py">TexmlGetCallRecordingsResponseBody</a></code>
- <code title="get /texml/Accounts/{account_sid}/Transcriptions.json">client.texml.accounts.<a href="./src/telnyx/resources/texml/accounts/accounts.py">retrieve_transcriptions_json</a>(account_sid, \*\*<a href="src/telnyx/types/texml/account_retrieve_transcriptions_json_params.py">params</a>) -> <a href="./src/telnyx/types/texml/account_retrieve_transcriptions_json_response.py">AccountRetrieveTranscriptionsJsonResponse</a></code>

### Calls

Types:

```python
from telnyx.types.texml.accounts import (
    CallResource,
    UpdateCall,
    CallCallsResponse,
    CallRetrieveCallsResponse,
    CallSiprecJsonResponse,
    CallStreamsJsonResponse,
)
```

Methods:

- <code title="get /texml/Accounts/{account_sid}/Calls/{call_sid}">client.texml.accounts.calls.<a href="./src/telnyx/resources/texml/accounts/calls/calls.py">retrieve</a>(call_sid, \*, account_sid) -> <a href="./src/telnyx/types/texml/accounts/call_resource.py">CallResource</a></code>
- <code title="post /texml/Accounts/{account_sid}/Calls/{call_sid}">client.texml.accounts.calls.<a href="./src/telnyx/resources/texml/accounts/calls/calls.py">update</a>(call_sid, \*, account_sid, \*\*<a href="src/telnyx/types/texml/accounts/call_update_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/call_resource.py">CallResource</a></code>
- <code title="post /texml/Accounts/{account_sid}/Calls">client.texml.accounts.calls.<a href="./src/telnyx/resources/texml/accounts/calls/calls.py">calls</a>(account_sid, \*\*<a href="src/telnyx/types/texml/accounts/call_calls_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/call_calls_response.py">CallCallsResponse</a></code>
- <code title="get /texml/Accounts/{account_sid}/Calls">client.texml.accounts.calls.<a href="./src/telnyx/resources/texml/accounts/calls/calls.py">retrieve_calls</a>(account_sid, \*\*<a href="src/telnyx/types/texml/accounts/call_retrieve_calls_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/call_retrieve_calls_response.py">CallRetrieveCallsResponse</a></code>
- <code title="post /texml/Accounts/{account_sid}/Calls/{call_sid}/Siprec.json">client.texml.accounts.calls.<a href="./src/telnyx/resources/texml/accounts/calls/calls.py">siprec_json</a>(call_sid, \*, account_sid, \*\*<a href="src/telnyx/types/texml/accounts/call_siprec_json_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/call_siprec_json_response.py">CallSiprecJsonResponse</a></code>
- <code title="post /texml/Accounts/{account_sid}/Calls/{call_sid}/Streams.json">client.texml.accounts.calls.<a href="./src/telnyx/resources/texml/accounts/calls/calls.py">streams_json</a>(call_sid, \*, account_sid, \*\*<a href="src/telnyx/types/texml/accounts/call_streams_json_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/call_streams_json_response.py">CallStreamsJsonResponse</a></code>

#### RecordingsJson

Types:

```python
from telnyx.types.texml.accounts.calls import (
    RecordingSource,
    TexmlCreateCallRecordingResponseBody,
    TexmlGetCallRecordingsResponseBody,
    TwimlRecordingChannels,
)
```

Methods:

- <code title="post /texml/Accounts/{account_sid}/Calls/{call_sid}/Recordings.json">client.texml.accounts.calls.recordings_json.<a href="./src/telnyx/resources/texml/accounts/calls/recordings_json.py">recordings_json</a>(call_sid, \*, account_sid, \*\*<a href="src/telnyx/types/texml/accounts/calls/recordings_json_recordings_json_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/calls/texml_create_call_recording_response_body.py">TexmlCreateCallRecordingResponseBody</a></code>
- <code title="get /texml/Accounts/{account_sid}/Calls/{call_sid}/Recordings.json">client.texml.accounts.calls.recordings_json.<a href="./src/telnyx/resources/texml/accounts/calls/recordings_json.py">retrieve_recordings_json</a>(call_sid, \*, account_sid) -> <a href="./src/telnyx/types/texml/accounts/calls/texml_get_call_recordings_response_body.py">TexmlGetCallRecordingsResponseBody</a></code>

#### Recordings

Methods:

- <code title="post /texml/Accounts/{account_sid}/Calls/{call_sid}/Recordings/{recording_sid}.json">client.texml.accounts.calls.recordings.<a href="./src/telnyx/resources/texml/accounts/calls/recordings.py">recording_sid_json</a>(recording_sid, \*, account_sid, call_sid, \*\*<a href="src/telnyx/types/texml/accounts/calls/recording_recording_sid_json_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/calls/texml_create_call_recording_response_body.py">TexmlCreateCallRecordingResponseBody</a></code>

#### Siprec

Types:

```python
from telnyx.types.texml.accounts.calls import SiprecSiprecSidJsonResponse
```

Methods:

- <code title="post /texml/Accounts/{account_sid}/Calls/{call_sid}/Siprec/{siprec_sid}.json">client.texml.accounts.calls.siprec.<a href="./src/telnyx/resources/texml/accounts/calls/siprec.py">siprec_sid_json</a>(siprec_sid, \*, account_sid, call_sid, \*\*<a href="src/telnyx/types/texml/accounts/calls/siprec_siprec_sid_json_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/calls/siprec_siprec_sid_json_response.py">SiprecSiprecSidJsonResponse</a></code>

#### Streams

Types:

```python
from telnyx.types.texml.accounts.calls import StreamStreamingSidJsonResponse
```

Methods:

- <code title="post /texml/Accounts/{account_sid}/Calls/{call_sid}/Streams/{streaming_sid}.json">client.texml.accounts.calls.streams.<a href="./src/telnyx/resources/texml/accounts/calls/streams.py">streaming_sid_json</a>(streaming_sid, \*, account_sid, call_sid, \*\*<a href="src/telnyx/types/texml/accounts/calls/stream_streaming_sid_json_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/calls/stream_streaming_sid_json_response.py">StreamStreamingSidJsonResponse</a></code>

### Conferences

Types:

```python
from telnyx.types.texml.accounts import (
    ConferenceResource,
    ConferenceRetrieveConferencesResponse,
    ConferenceRetrieveRecordingsResponse,
)
```

Methods:

- <code title="get /texml/Accounts/{account_sid}/Conferences/{conference_sid}">client.texml.accounts.conferences.<a href="./src/telnyx/resources/texml/accounts/conferences/conferences.py">retrieve</a>(conference_sid, \*, account_sid) -> <a href="./src/telnyx/types/texml/accounts/conference_resource.py">ConferenceResource</a></code>
- <code title="post /texml/Accounts/{account_sid}/Conferences/{conference_sid}">client.texml.accounts.conferences.<a href="./src/telnyx/resources/texml/accounts/conferences/conferences.py">update</a>(conference_sid, \*, account_sid, \*\*<a href="src/telnyx/types/texml/accounts/conference_update_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/conference_resource.py">ConferenceResource</a></code>
- <code title="get /texml/Accounts/{account_sid}/Conferences">client.texml.accounts.conferences.<a href="./src/telnyx/resources/texml/accounts/conferences/conferences.py">retrieve_conferences</a>(account_sid, \*\*<a href="src/telnyx/types/texml/accounts/conference_retrieve_conferences_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/conference_retrieve_conferences_response.py">ConferenceRetrieveConferencesResponse</a></code>
- <code title="get /texml/Accounts/{account_sid}/Conferences/{conference_sid}/Recordings">client.texml.accounts.conferences.<a href="./src/telnyx/resources/texml/accounts/conferences/conferences.py">retrieve_recordings</a>(conference_sid, \*, account_sid) -> <a href="./src/telnyx/types/texml/accounts/conference_retrieve_recordings_response.py">ConferenceRetrieveRecordingsResponse</a></code>
- <code title="get /texml/Accounts/{account_sid}/Conferences/{conference_sid}/Recordings.json">client.texml.accounts.conferences.<a href="./src/telnyx/resources/texml/accounts/conferences/conferences.py">retrieve_recordings_json</a>(conference_sid, \*, account_sid) -> <a href="./src/telnyx/types/texml/accounts/calls/texml_get_call_recordings_response_body.py">TexmlGetCallRecordingsResponseBody</a></code>

#### Participants

Types:

```python
from telnyx.types.texml.accounts.conferences import (
    ParticipantResource,
    ParticipantParticipantsResponse,
    ParticipantRetrieveParticipantsResponse,
)
```

Methods:

- <code title="get /texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants/{call_sid_or_participant_label}">client.texml.accounts.conferences.participants.<a href="./src/telnyx/resources/texml/accounts/conferences/participants.py">retrieve</a>(call_sid_or_participant_label, \*, account_sid, conference_sid) -> <a href="./src/telnyx/types/texml/accounts/conferences/participant_resource.py">ParticipantResource</a></code>
- <code title="post /texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants/{call_sid_or_participant_label}">client.texml.accounts.conferences.participants.<a href="./src/telnyx/resources/texml/accounts/conferences/participants.py">update</a>(call_sid_or_participant_label, \*, account_sid, conference_sid, \*\*<a href="src/telnyx/types/texml/accounts/conferences/participant_update_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/conferences/participant_resource.py">ParticipantResource</a></code>
- <code title="delete /texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants/{call_sid_or_participant_label}">client.texml.accounts.conferences.participants.<a href="./src/telnyx/resources/texml/accounts/conferences/participants.py">delete</a>(call_sid_or_participant_label, \*, account_sid, conference_sid) -> None</code>
- <code title="post /texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants">client.texml.accounts.conferences.participants.<a href="./src/telnyx/resources/texml/accounts/conferences/participants.py">participants</a>(conference_sid, \*, account_sid, \*\*<a href="src/telnyx/types/texml/accounts/conferences/participant_participants_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/conferences/participant_participants_response.py">ParticipantParticipantsResponse</a></code>
- <code title="get /texml/Accounts/{account_sid}/Conferences/{conference_sid}/Participants">client.texml.accounts.conferences.participants.<a href="./src/telnyx/resources/texml/accounts/conferences/participants.py">retrieve_participants</a>(conference_sid, \*, account_sid) -> <a href="./src/telnyx/types/texml/accounts/conferences/participant_retrieve_participants_response.py">ParticipantRetrieveParticipantsResponse</a></code>

### Recordings

#### Json

Methods:

- <code title="delete /texml/Accounts/{account_sid}/Recordings/{recording_sid}.json">client.texml.accounts.recordings.json.<a href="./src/telnyx/resources/texml/accounts/recordings/json.py">delete_recording_sid_json</a>(recording_sid, \*, account_sid) -> None</code>
- <code title="get /texml/Accounts/{account_sid}/Recordings/{recording_sid}.json">client.texml.accounts.recordings.json.<a href="./src/telnyx/resources/texml/accounts/recordings/json.py">retrieve_recording_sid_json</a>(recording_sid, \*, account_sid) -> <a href="./src/telnyx/types/texml/texml_get_call_recording_response_body.py">TexmlGetCallRecordingResponseBody</a></code>

### Transcriptions

#### Json

Types:

```python
from telnyx.types.texml.accounts.transcriptions import TexmlRecordingTranscription
```

Methods:

- <code title="delete /texml/Accounts/{account_sid}/Transcriptions/{recording_transcription_sid}.json">client.texml.accounts.transcriptions.json.<a href="./src/telnyx/resources/texml/accounts/transcriptions/json.py">delete_recording_transcription_sid_json</a>(recording_transcription_sid, \*, account_sid) -> None</code>
- <code title="get /texml/Accounts/{account_sid}/Transcriptions/{recording_transcription_sid}.json">client.texml.accounts.transcriptions.json.<a href="./src/telnyx/resources/texml/accounts/transcriptions/json.py">retrieve_recording_transcription_sid_json</a>(recording_transcription_sid, \*, account_sid) -> <a href="./src/telnyx/types/texml/accounts/transcriptions/texml_recording_transcription.py">TexmlRecordingTranscription</a></code>

### Queues

Types:

```python
from telnyx.types.texml.accounts import QueueResource
```

Methods:

- <code title="post /texml/Accounts/{account_sid}/Queues">client.texml.accounts.queues.<a href="./src/telnyx/resources/texml/accounts/queues.py">create</a>(account_sid, \*\*<a href="src/telnyx/types/texml/accounts/queue_create_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/queue_resource.py">QueueResource</a></code>
- <code title="get /texml/Accounts/{account_sid}/Queues/{queue_sid}">client.texml.accounts.queues.<a href="./src/telnyx/resources/texml/accounts/queues.py">retrieve</a>(queue_sid, \*, account_sid) -> <a href="./src/telnyx/types/texml/accounts/queue_resource.py">QueueResource</a></code>
- <code title="post /texml/Accounts/{account_sid}/Queues/{queue_sid}">client.texml.accounts.queues.<a href="./src/telnyx/resources/texml/accounts/queues.py">update</a>(queue_sid, \*, account_sid, \*\*<a href="src/telnyx/types/texml/accounts/queue_update_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/queue_resource.py">QueueResource</a></code>
- <code title="get /texml/Accounts/{account_sid}/Queues">client.texml.accounts.queues.<a href="./src/telnyx/resources/texml/accounts/queues.py">list</a>(account_sid, \*\*<a href="src/telnyx/types/texml/accounts/queue_list_params.py">params</a>) -> <a href="./src/telnyx/types/texml/accounts/queue_resource.py">SyncDefaultPaginationForQueues[QueueResource]</a></code>
- <code title="delete /texml/Accounts/{account_sid}/Queues/{queue_sid}">client.texml.accounts.queues.<a href="./src/telnyx/resources/texml/accounts/queues.py">delete</a>(queue_sid, \*, account_sid) -> None</code>

# TexmlApplications

Types:

```python
from telnyx.types import (
    TexmlApplication,
    TexmlApplicationCreateResponse,
    TexmlApplicationRetrieveResponse,
    TexmlApplicationUpdateResponse,
    TexmlApplicationDeleteResponse,
)
```

Methods:

- <code title="post /texml_applications">client.texml_applications.<a href="./src/telnyx/resources/texml_applications.py">create</a>(\*\*<a href="src/telnyx/types/texml_application_create_params.py">params</a>) -> <a href="./src/telnyx/types/texml_application_create_response.py">TexmlApplicationCreateResponse</a></code>
- <code title="get /texml_applications/{id}">client.texml_applications.<a href="./src/telnyx/resources/texml_applications.py">retrieve</a>(id) -> <a href="./src/telnyx/types/texml_application_retrieve_response.py">TexmlApplicationRetrieveResponse</a></code>
- <code title="patch /texml_applications/{id}">client.texml_applications.<a href="./src/telnyx/resources/texml_applications.py">update</a>(id, \*\*<a href="src/telnyx/types/texml_application_update_params.py">params</a>) -> <a href="./src/telnyx/types/texml_application_update_response.py">TexmlApplicationUpdateResponse</a></code>
- <code title="get /texml_applications">client.texml_applications.<a href="./src/telnyx/resources/texml_applications.py">list</a>(\*\*<a href="src/telnyx/types/texml_application_list_params.py">params</a>) -> <a href="./src/telnyx/types/texml_application.py">SyncDefaultFlatPagination[TexmlApplication]</a></code>
- <code title="delete /texml_applications/{id}">client.texml_applications.<a href="./src/telnyx/resources/texml_applications.py">delete</a>(id) -> <a href="./src/telnyx/types/texml_application_delete_response.py">TexmlApplicationDeleteResponse</a></code>

# TextToSpeech

Types:

```python
from telnyx.types import (
    StreamClientEvent,
    StreamServerEvent,
    TextToSpeechGenerateSpeechResponse,
    TextToSpeechListVoicesResponse,
)
```

Methods:

- <code title="post /text-to-speech/speech">client.text_to_speech.<a href="./src/telnyx/resources/text_to_speech.py">generate_speech</a>(\*\*<a href="src/telnyx/types/text_to_speech_generate_speech_params.py">params</a>) -> <a href="./src/telnyx/types/text_to_speech_generate_speech_response.py">TextToSpeechGenerateSpeechResponse</a></code>
- <code title="get /text-to-speech/voices">client.text_to_speech.<a href="./src/telnyx/resources/text_to_speech.py">list_voices</a>(\*\*<a href="src/telnyx/types/text_to_speech_list_voices_params.py">params</a>) -> <a href="./src/telnyx/types/text_to_speech_list_voices_response.py">TextToSpeechListVoicesResponse</a></code>
- <code title="get /text-to-speech/speech">client.text_to_speech.<a href="./src/telnyx/resources/text_to_speech.py">retrieve_speech</a>(\*\*<a href="src/telnyx/types/text_to_speech_retrieve_speech_params.py">params</a>) -> None</code>

# UsageReports

Types:

```python
from telnyx.types import (
    UsageReportListResponse,
    UsageReportGetOptionsResponse,
    UsageReportRetrieveSummaryResponse,
)
```

Methods:

- <code title="get /usage_reports">client.usage_reports.<a href="./src/telnyx/resources/usage_reports.py">list</a>(\*\*<a href="src/telnyx/types/usage_report_list_params.py">params</a>) -> <a href="./src/telnyx/types/usage_report_list_response.py">SyncDefaultFlatPagination[UsageReportListResponse]</a></code>
- <code title="get /usage_reports/options">client.usage_reports.<a href="./src/telnyx/resources/usage_reports.py">get_options</a>(\*\*<a href="src/telnyx/types/usage_report_get_options_params.py">params</a>) -> <a href="./src/telnyx/types/usage_report_get_options_response.py">UsageReportGetOptionsResponse</a></code>
- <code title="get /usage_reports/summary">client.usage_reports.<a href="./src/telnyx/resources/usage_reports.py">retrieve_summary</a>(\*\*<a href="src/telnyx/types/usage_report_retrieve_summary_params.py">params</a>) -> <a href="./src/telnyx/types/usage_report_retrieve_summary_response.py">UsageReportRetrieveSummaryResponse</a></code>

# UserAddresses

Types:

```python
from telnyx.types import UserAddress, UserAddressCreateResponse, UserAddressRetrieveResponse
```

Methods:

- <code title="post /user_addresses">client.user_addresses.<a href="./src/telnyx/resources/user_addresses.py">create</a>(\*\*<a href="src/telnyx/types/user_address_create_params.py">params</a>) -> <a href="./src/telnyx/types/user_address_create_response.py">UserAddressCreateResponse</a></code>
- <code title="get /user_addresses/{id}">client.user_addresses.<a href="./src/telnyx/resources/user_addresses.py">retrieve</a>(id) -> <a href="./src/telnyx/types/user_address_retrieve_response.py">UserAddressRetrieveResponse</a></code>
- <code title="get /user_addresses">client.user_addresses.<a href="./src/telnyx/resources/user_addresses.py">list</a>(\*\*<a href="src/telnyx/types/user_address_list_params.py">params</a>) -> <a href="./src/telnyx/types/user_address.py">SyncDefaultFlatPagination[UserAddress]</a></code>

# UserTags

Types:

```python
from telnyx.types import UserTagListResponse
```

Methods:

- <code title="get /user_tags">client.user_tags.<a href="./src/telnyx/resources/user_tags.py">list</a>(\*\*<a href="src/telnyx/types/user_tag_list_params.py">params</a>) -> <a href="./src/telnyx/types/user_tag_list_response.py">UserTagListResponse</a></code>

# Verifications

Types:

```python
from telnyx.types import (
    CreateVerificationRequestSMS,
    CreateVerificationResponse,
    Verification,
    VerificationRetrieveResponse,
)
```

Methods:

- <code title="get /verifications/{verification_id}">client.verifications.<a href="./src/telnyx/resources/verifications/verifications.py">retrieve</a>(verification_id) -> <a href="./src/telnyx/types/verification_retrieve_response.py">VerificationRetrieveResponse</a></code>
- <code title="post /verifications/call">client.verifications.<a href="./src/telnyx/resources/verifications/verifications.py">trigger_call</a>(\*\*<a href="src/telnyx/types/verification_trigger_call_params.py">params</a>) -> <a href="./src/telnyx/types/create_verification_response.py">CreateVerificationResponse</a></code>
- <code title="post /verifications/flashcall">client.verifications.<a href="./src/telnyx/resources/verifications/verifications.py">trigger_flashcall</a>(\*\*<a href="src/telnyx/types/verification_trigger_flashcall_params.py">params</a>) -> <a href="./src/telnyx/types/create_verification_response.py">CreateVerificationResponse</a></code>
- <code title="post /verifications/sms">client.verifications.<a href="./src/telnyx/resources/verifications/verifications.py">trigger_sms</a>(\*\*<a href="src/telnyx/types/verification_trigger_sms_params.py">params</a>) -> <a href="./src/telnyx/types/create_verification_response.py">CreateVerificationResponse</a></code>
- <code title="post /verifications/whatsapp">client.verifications.<a href="./src/telnyx/resources/verifications/verifications.py">trigger_whatsapp_verification</a>(\*\*<a href="src/telnyx/types/verification_trigger_whatsapp_verification_params.py">params</a>) -> <a href="./src/telnyx/types/create_verification_response.py">CreateVerificationResponse</a></code>

## ByPhoneNumber

Types:

```python
from telnyx.types.verifications import VerifyMeta, ByPhoneNumberListResponse
```

Methods:

- <code title="get /verifications/by_phone_number/{phone_number}">client.verifications.by_phone_number.<a href="./src/telnyx/resources/verifications/by_phone_number/by_phone_number.py">list</a>(phone_number) -> <a href="./src/telnyx/types/verifications/by_phone_number_list_response.py">ByPhoneNumberListResponse</a></code>

### Actions

Types:

```python
from telnyx.types.verifications.by_phone_number import VerifyVerificationCodeResponse
```

Methods:

- <code title="post /verifications/by_phone_number/{phone_number}/actions/verify">client.verifications.by_phone_number.actions.<a href="./src/telnyx/resources/verifications/by_phone_number/actions.py">verify</a>(phone_number, \*\*<a href="src/telnyx/types/verifications/by_phone_number/action_verify_params.py">params</a>) -> <a href="./src/telnyx/types/verifications/by_phone_number/verify_verification_code_response.py">VerifyVerificationCodeResponse</a></code>

## Actions

Methods:

- <code title="post /verifications/{verification_id}/actions/verify">client.verifications.actions.<a href="./src/telnyx/resources/verifications/actions.py">verify</a>(verification_id, \*\*<a href="src/telnyx/types/verifications/action_verify_params.py">params</a>) -> <a href="./src/telnyx/types/verifications/by_phone_number/verify_verification_code_response.py">VerifyVerificationCodeResponse</a></code>

# VerifiedNumbers

Types:

```python
from telnyx.types import VerifiedNumber, VerifiedNumberDataWrapper, VerifiedNumberCreateResponse
```

Methods:

- <code title="post /verified_numbers">client.verified_numbers.<a href="./src/telnyx/resources/verified_numbers/verified_numbers.py">create</a>(\*\*<a href="src/telnyx/types/verified_number_create_params.py">params</a>) -> <a href="./src/telnyx/types/verified_number_create_response.py">VerifiedNumberCreateResponse</a></code>
- <code title="get /verified_numbers/{phone_number}">client.verified_numbers.<a href="./src/telnyx/resources/verified_numbers/verified_numbers.py">retrieve</a>(phone_number) -> <a href="./src/telnyx/types/verified_number_data_wrapper.py">VerifiedNumberDataWrapper</a></code>
- <code title="get /verified_numbers">client.verified_numbers.<a href="./src/telnyx/resources/verified_numbers/verified_numbers.py">list</a>(\*\*<a href="src/telnyx/types/verified_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/verified_number.py">SyncDefaultFlatPagination[VerifiedNumber]</a></code>
- <code title="delete /verified_numbers/{phone_number}">client.verified_numbers.<a href="./src/telnyx/resources/verified_numbers/verified_numbers.py">delete</a>(phone_number) -> <a href="./src/telnyx/types/verified_number_data_wrapper.py">VerifiedNumberDataWrapper</a></code>

## Actions

Methods:

- <code title="post /verified_numbers/{phone_number}/actions/verify">client.verified_numbers.actions.<a href="./src/telnyx/resources/verified_numbers/actions.py">submit_verification_code</a>(phone_number, \*\*<a href="src/telnyx/types/verified_numbers/action_submit_verification_code_params.py">params</a>) -> <a href="./src/telnyx/types/verified_number_data_wrapper.py">VerifiedNumberDataWrapper</a></code>

# VerifyProfiles

Types:

```python
from telnyx.types import (
    MessageTemplate,
    VerifyProfile,
    VerifyProfileData,
    VerifyProfileMessageTemplateResponse,
    VerifyProfileRetrieveTemplatesResponse,
)
```

Methods:

- <code title="post /verify_profiles">client.verify_profiles.<a href="./src/telnyx/resources/verify_profiles.py">create</a>(\*\*<a href="src/telnyx/types/verify_profile_create_params.py">params</a>) -> <a href="./src/telnyx/types/verify_profile_data.py">VerifyProfileData</a></code>
- <code title="get /verify_profiles/{verify_profile_id}">client.verify_profiles.<a href="./src/telnyx/resources/verify_profiles.py">retrieve</a>(verify_profile_id) -> <a href="./src/telnyx/types/verify_profile_data.py">VerifyProfileData</a></code>
- <code title="patch /verify_profiles/{verify_profile_id}">client.verify_profiles.<a href="./src/telnyx/resources/verify_profiles.py">update</a>(verify_profile_id, \*\*<a href="src/telnyx/types/verify_profile_update_params.py">params</a>) -> <a href="./src/telnyx/types/verify_profile_data.py">VerifyProfileData</a></code>
- <code title="get /verify_profiles">client.verify_profiles.<a href="./src/telnyx/resources/verify_profiles.py">list</a>(\*\*<a href="src/telnyx/types/verify_profile_list_params.py">params</a>) -> <a href="./src/telnyx/types/verify_profile.py">SyncDefaultFlatPagination[VerifyProfile]</a></code>
- <code title="delete /verify_profiles/{verify_profile_id}">client.verify_profiles.<a href="./src/telnyx/resources/verify_profiles.py">delete</a>(verify_profile_id) -> <a href="./src/telnyx/types/verify_profile_data.py">VerifyProfileData</a></code>
- <code title="post /verify_profiles/templates">client.verify_profiles.<a href="./src/telnyx/resources/verify_profiles.py">create_template</a>(\*\*<a href="src/telnyx/types/verify_profile_create_template_params.py">params</a>) -> <a href="./src/telnyx/types/message_template.py">MessageTemplate</a></code>
- <code title="get /verify_profiles/templates">client.verify_profiles.<a href="./src/telnyx/resources/verify_profiles.py">retrieve_templates</a>() -> <a href="./src/telnyx/types/verify_profile_retrieve_templates_response.py">VerifyProfileRetrieveTemplatesResponse</a></code>
- <code title="patch /verify_profiles/templates/{template_id}">client.verify_profiles.<a href="./src/telnyx/resources/verify_profiles.py">update_template</a>(template_id, \*\*<a href="src/telnyx/types/verify_profile_update_template_params.py">params</a>) -> <a href="./src/telnyx/types/message_template.py">MessageTemplate</a></code>

# VirtualCrossConnects

Types:

```python
from telnyx.types import (
    RegionOut,
    VirtualCrossConnectCombined,
    VirtualCrossConnectCreate,
    VirtualCrossConnectPatch,
    VirtualCrossConnectCreateResponse,
    VirtualCrossConnectRetrieveResponse,
    VirtualCrossConnectUpdateResponse,
    VirtualCrossConnectDeleteResponse,
)
```

Methods:

- <code title="post /virtual_cross_connects">client.virtual_cross_connects.<a href="./src/telnyx/resources/virtual_cross_connects.py">create</a>(\*\*<a href="src/telnyx/types/virtual_cross_connect_create_params.py">params</a>) -> <a href="./src/telnyx/types/virtual_cross_connect_create_response.py">VirtualCrossConnectCreateResponse</a></code>
- <code title="get /virtual_cross_connects/{id}">client.virtual_cross_connects.<a href="./src/telnyx/resources/virtual_cross_connects.py">retrieve</a>(id) -> <a href="./src/telnyx/types/virtual_cross_connect_retrieve_response.py">VirtualCrossConnectRetrieveResponse</a></code>
- <code title="patch /virtual_cross_connects/{id}">client.virtual_cross_connects.<a href="./src/telnyx/resources/virtual_cross_connects.py">update</a>(id, \*\*<a href="src/telnyx/types/virtual_cross_connect_update_params.py">params</a>) -> <a href="./src/telnyx/types/virtual_cross_connect_update_response.py">VirtualCrossConnectUpdateResponse</a></code>
- <code title="get /virtual_cross_connects">client.virtual_cross_connects.<a href="./src/telnyx/resources/virtual_cross_connects.py">list</a>(\*\*<a href="src/telnyx/types/virtual_cross_connect_list_params.py">params</a>) -> <a href="./src/telnyx/types/virtual_cross_connect_combined.py">SyncDefaultFlatPagination[VirtualCrossConnectCombined]</a></code>
- <code title="delete /virtual_cross_connects/{id}">client.virtual_cross_connects.<a href="./src/telnyx/resources/virtual_cross_connects.py">delete</a>(id) -> <a href="./src/telnyx/types/virtual_cross_connect_delete_response.py">VirtualCrossConnectDeleteResponse</a></code>

# VirtualCrossConnectsCoverage

Types:

```python
from telnyx.types import VirtualCrossConnectsCoverageListResponse
```

Methods:

- <code title="get /virtual_cross_connects_coverage">client.virtual_cross_connects_coverage.<a href="./src/telnyx/resources/virtual_cross_connects_coverage.py">list</a>(\*\*<a href="src/telnyx/types/virtual_cross_connects_coverage_list_params.py">params</a>) -> <a href="./src/telnyx/types/virtual_cross_connects_coverage_list_response.py">SyncDefaultFlatPagination[VirtualCrossConnectsCoverageListResponse]</a></code>

# WebhookDeliveries

Types:

```python
from telnyx.types import Attempt, HTTP, WebhookDelivery, WebhookDeliveryRetrieveResponse
```

Methods:

- <code title="get /webhook_deliveries/{id}">client.webhook_deliveries.<a href="./src/telnyx/resources/webhook_deliveries.py">retrieve</a>(id) -> <a href="./src/telnyx/types/webhook_delivery_retrieve_response.py">WebhookDeliveryRetrieveResponse</a></code>
- <code title="get /webhook_deliveries">client.webhook_deliveries.<a href="./src/telnyx/resources/webhook_deliveries.py">list</a>(\*\*<a href="src/telnyx/types/webhook_delivery_list_params.py">params</a>) -> <a href="./src/telnyx/types/webhook_delivery.py">SyncDefaultFlatPagination[WebhookDelivery]</a></code>

# WireguardInterfaces

Types:

```python
from telnyx.types import (
    WireguardInterface,
    WireguardInterfaceRead,
    WireguardInterfaceCreateResponse,
    WireguardInterfaceRetrieveResponse,
    WireguardInterfaceDeleteResponse,
)
```

Methods:

- <code title="post /wireguard_interfaces">client.wireguard_interfaces.<a href="./src/telnyx/resources/wireguard_interfaces.py">create</a>(\*\*<a href="src/telnyx/types/wireguard_interface_create_params.py">params</a>) -> <a href="./src/telnyx/types/wireguard_interface_create_response.py">WireguardInterfaceCreateResponse</a></code>
- <code title="get /wireguard_interfaces/{id}">client.wireguard_interfaces.<a href="./src/telnyx/resources/wireguard_interfaces.py">retrieve</a>(id) -> <a href="./src/telnyx/types/wireguard_interface_retrieve_response.py">WireguardInterfaceRetrieveResponse</a></code>
- <code title="get /wireguard_interfaces">client.wireguard_interfaces.<a href="./src/telnyx/resources/wireguard_interfaces.py">list</a>(\*\*<a href="src/telnyx/types/wireguard_interface_list_params.py">params</a>) -> <a href="./src/telnyx/types/wireguard_interface_read.py">SyncDefaultFlatPagination[WireguardInterfaceRead]</a></code>
- <code title="delete /wireguard_interfaces/{id}">client.wireguard_interfaces.<a href="./src/telnyx/resources/wireguard_interfaces.py">delete</a>(id) -> <a href="./src/telnyx/types/wireguard_interface_delete_response.py">WireguardInterfaceDeleteResponse</a></code>

# WireguardPeers

Types:

```python
from telnyx.types import (
    NetappsWireguardPeer,
    WireguardPeer,
    WireguardPeerPatch,
    WireguardPeerCreateResponse,
    WireguardPeerRetrieveResponse,
    WireguardPeerUpdateResponse,
    WireguardPeerDeleteResponse,
    WireguardPeerRetrieveConfigResponse,
)
```

Methods:

- <code title="post /wireguard_peers">client.wireguard_peers.<a href="./src/telnyx/resources/wireguard_peers.py">create</a>(\*\*<a href="src/telnyx/types/wireguard_peer_create_params.py">params</a>) -> <a href="./src/telnyx/types/wireguard_peer_create_response.py">WireguardPeerCreateResponse</a></code>
- <code title="get /wireguard_peers/{id}">client.wireguard_peers.<a href="./src/telnyx/resources/wireguard_peers.py">retrieve</a>(id) -> <a href="./src/telnyx/types/wireguard_peer_retrieve_response.py">WireguardPeerRetrieveResponse</a></code>
- <code title="patch /wireguard_peers/{id}">client.wireguard_peers.<a href="./src/telnyx/resources/wireguard_peers.py">update</a>(id, \*\*<a href="src/telnyx/types/wireguard_peer_update_params.py">params</a>) -> <a href="./src/telnyx/types/wireguard_peer_update_response.py">WireguardPeerUpdateResponse</a></code>
- <code title="get /wireguard_peers">client.wireguard_peers.<a href="./src/telnyx/resources/wireguard_peers.py">list</a>(\*\*<a href="src/telnyx/types/wireguard_peer_list_params.py">params</a>) -> <a href="./src/telnyx/types/netapps_wireguard_peer.py">SyncDefaultFlatPagination[NetappsWireguardPeer]</a></code>
- <code title="delete /wireguard_peers/{id}">client.wireguard_peers.<a href="./src/telnyx/resources/wireguard_peers.py">delete</a>(id) -> <a href="./src/telnyx/types/wireguard_peer_delete_response.py">WireguardPeerDeleteResponse</a></code>
- <code title="get /wireguard_peers/{id}/config">client.wireguard_peers.<a href="./src/telnyx/resources/wireguard_peers.py">retrieve_config</a>(id) -> str</code>

# Wireless

Types:

```python
from telnyx.types import WirelessRetrieveRegionsResponse
```

Methods:

- <code title="get /wireless/regions">client.wireless.<a href="./src/telnyx/resources/wireless/wireless.py">retrieve_regions</a>(\*\*<a href="src/telnyx/types/wireless_retrieve_regions_params.py">params</a>) -> <a href="./src/telnyx/types/wireless_retrieve_regions_response.py">WirelessRetrieveRegionsResponse</a></code>

## DetailRecordsReports

Types:

```python
from telnyx.types.wireless import (
    WdrReport,
    DetailRecordsReportCreateResponse,
    DetailRecordsReportRetrieveResponse,
    DetailRecordsReportListResponse,
    DetailRecordsReportDeleteResponse,
)
```

Methods:

- <code title="post /wireless/detail_records_reports">client.wireless.detail_records_reports.<a href="./src/telnyx/resources/wireless/detail_records_reports.py">create</a>(\*\*<a href="src/telnyx/types/wireless/detail_records_report_create_params.py">params</a>) -> <a href="./src/telnyx/types/wireless/detail_records_report_create_response.py">DetailRecordsReportCreateResponse</a></code>
- <code title="get /wireless/detail_records_reports/{id}">client.wireless.detail_records_reports.<a href="./src/telnyx/resources/wireless/detail_records_reports.py">retrieve</a>(id) -> <a href="./src/telnyx/types/wireless/detail_records_report_retrieve_response.py">DetailRecordsReportRetrieveResponse</a></code>
- <code title="get /wireless/detail_records_reports">client.wireless.detail_records_reports.<a href="./src/telnyx/resources/wireless/detail_records_reports.py">list</a>(\*\*<a href="src/telnyx/types/wireless/detail_records_report_list_params.py">params</a>) -> <a href="./src/telnyx/types/wireless/detail_records_report_list_response.py">DetailRecordsReportListResponse</a></code>
- <code title="delete /wireless/detail_records_reports/{id}">client.wireless.detail_records_reports.<a href="./src/telnyx/resources/wireless/detail_records_reports.py">delete</a>(id) -> <a href="./src/telnyx/types/wireless/detail_records_report_delete_response.py">DetailRecordsReportDeleteResponse</a></code>

# WirelessBlocklistValues

Types:

```python
from telnyx.types import WirelessBlocklistValueListResponse
```

Methods:

- <code title="get /wireless_blocklist_values">client.wireless_blocklist_values.<a href="./src/telnyx/resources/wireless_blocklist_values.py">list</a>(\*\*<a href="src/telnyx/types/wireless_blocklist_value_list_params.py">params</a>) -> <a href="./src/telnyx/types/wireless_blocklist_value_list_response.py">WirelessBlocklistValueListResponse</a></code>

# WirelessBlocklists

Types:

```python
from telnyx.types import (
    WirelessBlocklist,
    WirelessBlocklistCreateResponse,
    WirelessBlocklistRetrieveResponse,
    WirelessBlocklistUpdateResponse,
)
```

Methods:

- <code title="post /wireless_blocklists">client.wireless_blocklists.<a href="./src/telnyx/resources/wireless_blocklists.py">create</a>(\*\*<a href="src/telnyx/types/wireless_blocklist_create_params.py">params</a>) -> <a href="./src/telnyx/types/wireless_blocklist_create_response.py">WirelessBlocklistCreateResponse</a></code>
- <code title="get /wireless_blocklists/{id}">client.wireless_blocklists.<a href="./src/telnyx/resources/wireless_blocklists.py">retrieve</a>(id) -> <a href="./src/telnyx/types/wireless_blocklist_retrieve_response.py">WirelessBlocklistRetrieveResponse</a></code>
- <code title="patch /wireless_blocklists/{id}">client.wireless_blocklists.<a href="./src/telnyx/resources/wireless_blocklists.py">update</a>(id, \*\*<a href="src/telnyx/types/wireless_blocklist_update_params.py">params</a>) -> <a href="./src/telnyx/types/wireless_blocklist_update_response.py">WirelessBlocklistUpdateResponse</a></code>
- <code title="get /wireless_blocklists">client.wireless_blocklists.<a href="./src/telnyx/resources/wireless_blocklists.py">list</a>(\*\*<a href="src/telnyx/types/wireless_blocklist_list_params.py">params</a>) -> <a href="./src/telnyx/types/wireless_blocklist.py">SyncDefaultFlatPagination[WirelessBlocklist]</a></code>
- <code title="delete /wireless_blocklists/{id}">client.wireless_blocklists.<a href="./src/telnyx/resources/wireless_blocklists.py">delete</a>(id) -> None</code>

# WellKnown

Types:

```python
from telnyx.types import (
    WellKnownRetrieveAuthorizationServerMetadataResponse,
    WellKnownRetrieveProtectedResourceMetadataResponse,
)
```

Methods:

- <code title="get /.well-known/oauth-authorization-server">client.well_known.<a href="./src/telnyx/resources/well_known.py">retrieve_authorization_server_metadata</a>() -> <a href="./src/telnyx/types/well_known_retrieve_authorization_server_metadata_response.py">WellKnownRetrieveAuthorizationServerMetadataResponse</a></code>
- <code title="get /.well-known/oauth-protected-resource">client.well_known.<a href="./src/telnyx/resources/well_known.py">retrieve_protected_resource_metadata</a>() -> <a href="./src/telnyx/types/well_known_retrieve_protected_resource_metadata_response.py">WellKnownRetrieveProtectedResourceMetadataResponse</a></code>

# InexplicitNumberOrders

Types:

```python
from telnyx.types import (
    InexplicitNumberOrderResponse,
    InexplicitNumberOrderCreateResponse,
    InexplicitNumberOrderRetrieveResponse,
)
```

Methods:

- <code title="post /inexplicit_number_orders">client.inexplicit_number_orders.<a href="./src/telnyx/resources/inexplicit_number_orders.py">create</a>(\*\*<a href="src/telnyx/types/inexplicit_number_order_create_params.py">params</a>) -> <a href="./src/telnyx/types/inexplicit_number_order_create_response.py">InexplicitNumberOrderCreateResponse</a></code>
- <code title="get /inexplicit_number_orders/{id}">client.inexplicit_number_orders.<a href="./src/telnyx/resources/inexplicit_number_orders.py">retrieve</a>(id) -> <a href="./src/telnyx/types/inexplicit_number_order_retrieve_response.py">InexplicitNumberOrderRetrieveResponse</a></code>
- <code title="get /inexplicit_number_orders">client.inexplicit_number_orders.<a href="./src/telnyx/resources/inexplicit_number_orders.py">list</a>(\*\*<a href="src/telnyx/types/inexplicit_number_order_list_params.py">params</a>) -> <a href="./src/telnyx/types/inexplicit_number_order_response.py">SyncDefaultFlatPaginationForInexplicitNumberOrders[InexplicitNumberOrderResponse]</a></code>

# MobilePhoneNumbers

Types:

```python
from telnyx.types import (
    MobilePhoneNumber,
    MobilePhoneNumberRetrieveResponse,
    MobilePhoneNumberUpdateResponse,
)
```

Methods:

- <code title="get /mobile_phone_numbers/{id}">client.mobile_phone_numbers.<a href="./src/telnyx/resources/mobile_phone_numbers/mobile_phone_numbers.py">retrieve</a>(id) -> <a href="./src/telnyx/types/mobile_phone_number_retrieve_response.py">MobilePhoneNumberRetrieveResponse</a></code>
- <code title="patch /mobile_phone_numbers/{id}">client.mobile_phone_numbers.<a href="./src/telnyx/resources/mobile_phone_numbers/mobile_phone_numbers.py">update</a>(id, \*\*<a href="src/telnyx/types/mobile_phone_number_update_params.py">params</a>) -> <a href="./src/telnyx/types/mobile_phone_number_update_response.py">MobilePhoneNumberUpdateResponse</a></code>
- <code title="get /mobile_phone_numbers">client.mobile_phone_numbers.<a href="./src/telnyx/resources/mobile_phone_numbers/mobile_phone_numbers.py">list</a>(\*\*<a href="src/telnyx/types/mobile_phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/mobile_phone_number.py">SyncDefaultFlatPagination[MobilePhoneNumber]</a></code>

## Messaging

Types:

```python
from telnyx.types.mobile_phone_numbers import (
    MobilePhoneNumberWithMessagingSettings,
    MessagingRetrieveResponse,
)
```

Methods:

- <code title="get /mobile_phone_numbers/{id}/messaging">client.mobile_phone_numbers.messaging.<a href="./src/telnyx/resources/mobile_phone_numbers/messaging.py">retrieve</a>(id) -> <a href="./src/telnyx/types/mobile_phone_numbers/messaging_retrieve_response.py">MessagingRetrieveResponse</a></code>
- <code title="get /mobile_phone_numbers/messaging">client.mobile_phone_numbers.messaging.<a href="./src/telnyx/resources/mobile_phone_numbers/messaging.py">list</a>(\*\*<a href="src/telnyx/types/mobile_phone_numbers/messaging_list_params.py">params</a>) -> <a href="./src/telnyx/types/mobile_phone_numbers/mobile_phone_number_with_messaging_settings.py">SyncDefaultFlatPagination[MobilePhoneNumberWithMessagingSettings]</a></code>

# MobileVoiceConnections

Types:

```python
from telnyx.types import (
    MobileVoiceConnection,
    MobileVoiceConnectionCreateResponse,
    MobileVoiceConnectionRetrieveResponse,
    MobileVoiceConnectionUpdateResponse,
    MobileVoiceConnectionDeleteResponse,
)
```

Methods:

- <code title="post /mobile_voice_connections">client.mobile_voice_connections.<a href="./src/telnyx/resources/mobile_voice_connections.py">create</a>(\*\*<a href="src/telnyx/types/mobile_voice_connection_create_params.py">params</a>) -> <a href="./src/telnyx/types/mobile_voice_connection_create_response.py">MobileVoiceConnectionCreateResponse</a></code>
- <code title="get /mobile_voice_connections/{id}">client.mobile_voice_connections.<a href="./src/telnyx/resources/mobile_voice_connections.py">retrieve</a>(id) -> <a href="./src/telnyx/types/mobile_voice_connection_retrieve_response.py">MobileVoiceConnectionRetrieveResponse</a></code>
- <code title="patch /mobile_voice_connections/{id}">client.mobile_voice_connections.<a href="./src/telnyx/resources/mobile_voice_connections.py">update</a>(id, \*\*<a href="src/telnyx/types/mobile_voice_connection_update_params.py">params</a>) -> <a href="./src/telnyx/types/mobile_voice_connection_update_response.py">MobileVoiceConnectionUpdateResponse</a></code>
- <code title="get /mobile_voice_connections">client.mobile_voice_connections.<a href="./src/telnyx/resources/mobile_voice_connections.py">list</a>(\*\*<a href="src/telnyx/types/mobile_voice_connection_list_params.py">params</a>) -> <a href="./src/telnyx/types/mobile_voice_connection.py">SyncDefaultFlatPagination[MobileVoiceConnection]</a></code>
- <code title="delete /mobile_voice_connections/{id}">client.mobile_voice_connections.<a href="./src/telnyx/resources/mobile_voice_connections.py">delete</a>(id) -> <a href="./src/telnyx/types/mobile_voice_connection_delete_response.py">MobileVoiceConnectionDeleteResponse</a></code>

# Messaging10dlc

Types:

```python
from telnyx.types import Messaging10dlcGetEnumResponse
```

Methods:

- <code title="get /10dlc/enum/{endpoint}">client.messaging_10dlc.<a href="./src/telnyx/resources/messaging_10dlc/messaging_10dlc.py">get_enum</a>(endpoint) -> <a href="./src/telnyx/types/messaging_10dlc_get_enum_response.py">Messaging10dlcGetEnumResponse</a></code>

## Brand

Types:

```python
from telnyx.types.messaging_10dlc import (
    AltBusinessIDType,
    BrandIdentityStatus,
    BrandOptionalAttributes,
    BrandSMSOtpStatus,
    EntityType,
    StockExchange,
    TelnyxBrand,
    Vertical,
    BrandRetrieveResponse,
    BrandListResponse,
    BrandGetFeedbackResponse,
    BrandTriggerSMSOtpResponse,
)
```

Methods:

- <code title="post /10dlc/brand">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">create</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/brand_create_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/telnyx_brand.py">TelnyxBrand</a></code>
- <code title="get /10dlc/brand/{brandId}">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">retrieve</a>(brand_id) -> <a href="./src/telnyx/types/messaging_10dlc/brand_retrieve_response.py">BrandRetrieveResponse</a></code>
- <code title="put /10dlc/brand/{brandId}">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">update</a>(brand_id, \*\*<a href="src/telnyx/types/messaging_10dlc/brand_update_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/telnyx_brand.py">TelnyxBrand</a></code>
- <code title="get /10dlc/brand">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">list</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/brand_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/brand_list_response.py">SyncPerPagePaginationV2[BrandListResponse]</a></code>
- <code title="delete /10dlc/brand/{brandId}">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">delete</a>(brand_id) -> None</code>
- <code title="get /10dlc/brand/feedback/{brandId}">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">get_feedback</a>(brand_id) -> <a href="./src/telnyx/types/messaging_10dlc/brand_get_feedback_response.py">BrandGetFeedbackResponse</a></code>
- <code title="get /10dlc/brand/smsOtp/{referenceId}">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">get_sms_otp_by_reference</a>(reference_id, \*\*<a href="src/telnyx/types/messaging_10dlc/brand_get_sms_otp_by_reference_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/brand_sms_otp_status.py">BrandSMSOtpStatus</a></code>
- <code title="get /10dlc/brand/{brandId}/smsOtp">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">retrieve_sms_otp_status</a>(brand_id) -> <a href="./src/telnyx/types/messaging_10dlc/brand_sms_otp_status.py">BrandSMSOtpStatus</a></code>
- <code title="put /10dlc/brand/{brandId}/revet">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">revet</a>(brand_id) -> <a href="./src/telnyx/types/messaging_10dlc/telnyx_brand.py">TelnyxBrand</a></code>
- <code title="post /10dlc/brand/{brandId}/smsOtp">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">trigger_sms_otp</a>(brand_id, \*\*<a href="src/telnyx/types/messaging_10dlc/brand_trigger_sms_otp_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/brand_trigger_sms_otp_response.py">BrandTriggerSMSOtpResponse</a></code>
- <code title="put /10dlc/brand/{brandId}/smsOtp">client.messaging_10dlc.brand.<a href="./src/telnyx/resources/messaging_10dlc/brand/brand.py">verify_sms_otp</a>(brand_id, \*\*<a href="src/telnyx/types/messaging_10dlc/brand_verify_sms_otp_params.py">params</a>) -> None</code>

### ExternalVetting

Types:

```python
from telnyx.types.messaging_10dlc.brand import ExternalVetting, ExternalVettingListResponse
```

Methods:

- <code title="get /10dlc/brand/{brandId}/externalVetting">client.messaging_10dlc.brand.external_vetting.<a href="./src/telnyx/resources/messaging_10dlc/brand/external_vetting.py">list</a>(brand_id, \*\*<a href="src/telnyx/types/messaging_10dlc/brand/external_vetting_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/brand/external_vetting_list_response.py">ExternalVettingListResponse</a></code>
- <code title="put /10dlc/brand/{brandId}/externalVetting">client.messaging_10dlc.brand.external_vetting.<a href="./src/telnyx/resources/messaging_10dlc/brand/external_vetting.py">imports</a>(brand_id, \*\*<a href="src/telnyx/types/messaging_10dlc/brand/external_vetting_imports_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/brand/external_vetting.py">ExternalVetting</a></code>
- <code title="post /10dlc/brand/{brandId}/externalVetting">client.messaging_10dlc.brand.external_vetting.<a href="./src/telnyx/resources/messaging_10dlc/brand/external_vetting.py">order</a>(brand_id, \*\*<a href="src/telnyx/types/messaging_10dlc/brand/external_vetting_order_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/brand/external_vetting.py">ExternalVetting</a></code>

## Campaign

Types:

```python
from telnyx.types.messaging_10dlc import (
    CampaignSharingStatus,
    TelnyxCampaignCsp,
    CampaignListResponse,
    CampaignAcceptSharingResponse,
    CampaignDeactivateResponse,
    CampaignGetMnoMetadataResponse,
    CampaignGetOperationStatusResponse,
    CampaignGetSharingStatusResponse,
    CampaignSubmitAppealResponse,
)
```

Methods:

- <code title="get /10dlc/campaign/{campaignId}">client.messaging_10dlc.campaign.<a href="./src/telnyx/resources/messaging_10dlc/campaign/campaign.py">retrieve</a>(campaign_id) -> <a href="./src/telnyx/types/messaging_10dlc/telnyx_campaign_csp.py">TelnyxCampaignCsp</a></code>
- <code title="put /10dlc/campaign/{campaignId}">client.messaging_10dlc.campaign.<a href="./src/telnyx/resources/messaging_10dlc/campaign/campaign.py">update</a>(campaign_id, \*\*<a href="src/telnyx/types/messaging_10dlc/campaign_update_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/telnyx_campaign_csp.py">TelnyxCampaignCsp</a></code>
- <code title="get /10dlc/campaign">client.messaging_10dlc.campaign.<a href="./src/telnyx/resources/messaging_10dlc/campaign/campaign.py">list</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/campaign_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/campaign_list_response.py">SyncPerPagePaginationV2[CampaignListResponse]</a></code>
- <code title="post /10dlc/campaign/acceptSharing/{campaignId}">client.messaging_10dlc.campaign.<a href="./src/telnyx/resources/messaging_10dlc/campaign/campaign.py">accept_sharing</a>(campaign_id) -> <a href="./src/telnyx/types/messaging_10dlc/campaign_accept_sharing_response.py">CampaignAcceptSharingResponse</a></code>
- <code title="delete /10dlc/campaign/{campaignId}">client.messaging_10dlc.campaign.<a href="./src/telnyx/resources/messaging_10dlc/campaign/campaign.py">deactivate</a>(campaign_id) -> <a href="./src/telnyx/types/messaging_10dlc/campaign_deactivate_response.py">CampaignDeactivateResponse</a></code>
- <code title="get /10dlc/campaign/{campaignId}/mnoMetadata">client.messaging_10dlc.campaign.<a href="./src/telnyx/resources/messaging_10dlc/campaign/campaign.py">get_mno_metadata</a>(campaign_id) -> <a href="./src/telnyx/types/messaging_10dlc/campaign_get_mno_metadata_response.py">CampaignGetMnoMetadataResponse</a></code>
- <code title="get /10dlc/campaign/{campaignId}/operationStatus">client.messaging_10dlc.campaign.<a href="./src/telnyx/resources/messaging_10dlc/campaign/campaign.py">get_operation_status</a>(campaign_id) -> <a href="./src/telnyx/types/messaging_10dlc/campaign_get_operation_status_response.py">CampaignGetOperationStatusResponse</a></code>
- <code title="get /10dlc/campaign/{campaignId}/sharing">client.messaging_10dlc.campaign.<a href="./src/telnyx/resources/messaging_10dlc/campaign/campaign.py">get_sharing_status</a>(campaign_id) -> <a href="./src/telnyx/types/messaging_10dlc/campaign_get_sharing_status_response.py">CampaignGetSharingStatusResponse</a></code>
- <code title="post /10dlc/campaign/{campaignId}/appeal">client.messaging_10dlc.campaign.<a href="./src/telnyx/resources/messaging_10dlc/campaign/campaign.py">submit_appeal</a>(campaign_id, \*\*<a href="src/telnyx/types/messaging_10dlc/campaign_submit_appeal_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/campaign_submit_appeal_response.py">CampaignSubmitAppealResponse</a></code>

### Usecase

Types:

```python
from telnyx.types.messaging_10dlc.campaign import UsecaseGetCostResponse
```

Methods:

- <code title="get /10dlc/campaign/usecase/cost">client.messaging_10dlc.campaign.usecase.<a href="./src/telnyx/resources/messaging_10dlc/campaign/usecase.py">get_cost</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/campaign/usecase_get_cost_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/campaign/usecase_get_cost_response.py">UsecaseGetCostResponse</a></code>

### Osr

Types:

```python
from telnyx.types.messaging_10dlc.campaign import OsrGetAttributesResponse
```

Methods:

- <code title="get /10dlc/campaign/{campaignId}/osr/attributes">client.messaging_10dlc.campaign.osr.<a href="./src/telnyx/resources/messaging_10dlc/campaign/osr.py">get_attributes</a>(campaign_id) -> <a href="./src/telnyx/types/messaging_10dlc/campaign/osr_get_attributes_response.py">OsrGetAttributesResponse</a></code>

## CampaignBuilder

Methods:

- <code title="post /10dlc/campaignBuilder">client.messaging_10dlc.campaign_builder.<a href="./src/telnyx/resources/messaging_10dlc/campaign_builder/campaign_builder.py">submit</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/campaign_builder_submit_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/telnyx_campaign_csp.py">TelnyxCampaignCsp</a></code>

### Brand

Types:

```python
from telnyx.types.messaging_10dlc.campaign_builder import BrandQualifyByUsecaseResponse
```

Methods:

- <code title="get /10dlc/campaignBuilder/brand/{brandId}/usecase/{usecase}">client.messaging_10dlc.campaign_builder.brand.<a href="./src/telnyx/resources/messaging_10dlc/campaign_builder/brand.py">qualify_by_usecase</a>(usecase, \*, brand_id) -> <a href="./src/telnyx/types/messaging_10dlc/campaign_builder/brand_qualify_by_usecase_response.py">BrandQualifyByUsecaseResponse</a></code>

## PartnerCampaigns

Types:

```python
from telnyx.types.messaging_10dlc import (
    TelnyxDownstreamCampaign,
    PartnerCampaignListSharedByMeResponse,
    PartnerCampaignRetrieveSharingStatusResponse,
)
```

Methods:

- <code title="get /10dlc/partner_campaigns/{campaignId}">client.messaging_10dlc.partner_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/partner_campaigns.py">retrieve</a>(campaign_id) -> <a href="./src/telnyx/types/messaging_10dlc/telnyx_downstream_campaign.py">TelnyxDownstreamCampaign</a></code>
- <code title="patch /10dlc/partner_campaigns/{campaignId}">client.messaging_10dlc.partner_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/partner_campaigns.py">update</a>(campaign_id, \*\*<a href="src/telnyx/types/messaging_10dlc/partner_campaign_update_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/telnyx_downstream_campaign.py">TelnyxDownstreamCampaign</a></code>
- <code title="get /10dlc/partner_campaigns">client.messaging_10dlc.partner_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/partner_campaigns.py">list</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/partner_campaign_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/telnyx_downstream_campaign.py">SyncPerPagePaginationV2[TelnyxDownstreamCampaign]</a></code>
- <code title="get /10dlc/partnerCampaign/sharedByMe">client.messaging_10dlc.partner_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/partner_campaigns.py">list_shared_by_me</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/partner_campaign_list_shared_by_me_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/partner_campaign_list_shared_by_me_response.py">SyncPerPagePaginationV2[PartnerCampaignListSharedByMeResponse]</a></code>
- <code title="get /10dlc/partnerCampaign/{campaignId}/sharing">client.messaging_10dlc.partner_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/partner_campaigns.py">retrieve_sharing_status</a>(campaign_id) -> <a href="./src/telnyx/types/messaging_10dlc/partner_campaign_retrieve_sharing_status_response.py">PartnerCampaignRetrieveSharingStatusResponse</a></code>

## PhoneNumberCampaigns

Types:

```python
from telnyx.types.messaging_10dlc import PhoneNumberCampaign, PhoneNumberCampaignCreate
```

Methods:

- <code title="post /10dlc/phone_number_campaigns">client.messaging_10dlc.phone_number_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/phone_number_campaigns.py">create</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/phone_number_campaign_create_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/phone_number_campaign.py">PhoneNumberCampaign</a></code>
- <code title="get /10dlc/phone_number_campaigns/{phoneNumber}">client.messaging_10dlc.phone_number_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/phone_number_campaigns.py">retrieve</a>(phone_number) -> <a href="./src/telnyx/types/messaging_10dlc/phone_number_campaign.py">PhoneNumberCampaign</a></code>
- <code title="put /10dlc/phone_number_campaigns/{phoneNumber}">client.messaging_10dlc.phone_number_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/phone_number_campaigns.py">update</a>(campaign_phone_number, \*\*<a href="src/telnyx/types/messaging_10dlc/phone_number_campaign_update_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/phone_number_campaign.py">PhoneNumberCampaign</a></code>
- <code title="get /10dlc/phone_number_campaigns">client.messaging_10dlc.phone_number_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/phone_number_campaigns.py">list</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/phone_number_campaign_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/phone_number_campaign.py">SyncPerPagePaginationV2[PhoneNumberCampaign]</a></code>
- <code title="delete /10dlc/phone_number_campaigns/{phoneNumber}">client.messaging_10dlc.phone_number_campaigns.<a href="./src/telnyx/resources/messaging_10dlc/phone_number_campaigns.py">delete</a>(phone_number) -> <a href="./src/telnyx/types/messaging_10dlc/phone_number_campaign.py">PhoneNumberCampaign</a></code>

## PhoneNumberAssignmentByProfile

Types:

```python
from telnyx.types.messaging_10dlc import (
    ProfileAssignmentPhoneNumbers,
    TaskStatus,
    PhoneNumberAssignmentByProfileAssignResponse,
    PhoneNumberAssignmentByProfileListPhoneNumberStatusResponse,
    PhoneNumberAssignmentByProfileRetrievePhoneNumberStatusResponse,
    PhoneNumberAssignmentByProfileRetrieveStatusResponse,
)
```

Methods:

- <code title="post /10dlc/phoneNumberAssignmentByProfile">client.messaging_10dlc.phone_number_assignment_by_profile.<a href="./src/telnyx/resources/messaging_10dlc/phone_number_assignment_by_profile.py">assign</a>(\*\*<a href="src/telnyx/types/messaging_10dlc/phone_number_assignment_by_profile_assign_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/phone_number_assignment_by_profile_assign_response.py">PhoneNumberAssignmentByProfileAssignResponse</a></code>
- <code title="get /10dlc/phoneNumberAssignmentByProfile/{taskId}/phoneNumbers">client.messaging_10dlc.phone_number_assignment_by_profile.<a href="./src/telnyx/resources/messaging_10dlc/phone_number_assignment_by_profile.py">list_phone_number_status</a>(task_id, \*\*<a href="src/telnyx/types/messaging_10dlc/phone_number_assignment_by_profile_list_phone_number_status_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/phone_number_assignment_by_profile_list_phone_number_status_response.py">PhoneNumberAssignmentByProfileListPhoneNumberStatusResponse</a></code>
- <code title="get /10dlc/phoneNumberAssignmentByProfile/{taskId}/phoneNumbers">client.messaging_10dlc.phone_number_assignment_by_profile.<a href="./src/telnyx/resources/messaging_10dlc/phone_number_assignment_by_profile.py">retrieve_phone_number_status</a>(task_id, \*\*<a href="src/telnyx/types/messaging_10dlc/phone_number_assignment_by_profile_retrieve_phone_number_status_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_10dlc/phone_number_assignment_by_profile_retrieve_phone_number_status_response.py">PhoneNumberAssignmentByProfileRetrievePhoneNumberStatusResponse</a></code>
- <code title="get /10dlc/phoneNumberAssignmentByProfile/{taskId}">client.messaging_10dlc.phone_number_assignment_by_profile.<a href="./src/telnyx/resources/messaging_10dlc/phone_number_assignment_by_profile.py">retrieve_status</a>(task_id) -> <a href="./src/telnyx/types/messaging_10dlc/phone_number_assignment_by_profile_retrieve_status_response.py">PhoneNumberAssignmentByProfileRetrieveStatusResponse</a></code>

# Organizations

## Users

Types:

```python
from telnyx.types.organizations import (
    OrganizationUser,
    UserGroupReference,
    UserRetrieveResponse,
    UserGetGroupsReportResponse,
)
```

Methods:

- <code title="get /organizations/users/{id}">client.organizations.users.<a href="./src/telnyx/resources/organizations/users/users.py">retrieve</a>(id, \*\*<a href="src/telnyx/types/organizations/user_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/organizations/user_retrieve_response.py">UserRetrieveResponse</a></code>
- <code title="get /organizations/users">client.organizations.users.<a href="./src/telnyx/resources/organizations/users/users.py">list</a>(\*\*<a href="src/telnyx/types/organizations/user_list_params.py">params</a>) -> <a href="./src/telnyx/types/organizations/organization_user.py">SyncDefaultFlatPagination[OrganizationUser]</a></code>
- <code title="get /organizations/users/users_groups_report">client.organizations.users.<a href="./src/telnyx/resources/organizations/users/users.py">get_groups_report</a>() -> <a href="./src/telnyx/types/organizations/user_get_groups_report_response.py">UserGetGroupsReportResponse</a></code>

### Actions

Types:

```python
from telnyx.types.organizations.users import ActionRemoveResponse
```

Methods:

- <code title="post /organizations/users/{id}/actions/remove">client.organizations.users.actions.<a href="./src/telnyx/resources/organizations/users/actions.py">remove</a>(id) -> <a href="./src/telnyx/types/organizations/users/action_remove_response.py">ActionRemoveResponse</a></code>

# AlphanumericSenderIDs

Types:

```python
from telnyx.types import (
    AlphanumericSenderID,
    MessagingPaginationMeta0b38e7044b,
    AlphanumericSenderIDCreateResponse,
    AlphanumericSenderIDRetrieveResponse,
    AlphanumericSenderIDDeleteResponse,
)
```

Methods:

- <code title="post /alphanumeric_sender_ids">client.alphanumeric_sender_ids.<a href="./src/telnyx/resources/alphanumeric_sender_ids.py">create</a>(\*\*<a href="src/telnyx/types/alphanumeric_sender_id_create_params.py">params</a>) -> <a href="./src/telnyx/types/alphanumeric_sender_id_create_response.py">AlphanumericSenderIDCreateResponse</a></code>
- <code title="get /alphanumeric_sender_ids/{id}">client.alphanumeric_sender_ids.<a href="./src/telnyx/resources/alphanumeric_sender_ids.py">retrieve</a>(id) -> <a href="./src/telnyx/types/alphanumeric_sender_id_retrieve_response.py">AlphanumericSenderIDRetrieveResponse</a></code>
- <code title="get /alphanumeric_sender_ids">client.alphanumeric_sender_ids.<a href="./src/telnyx/resources/alphanumeric_sender_ids.py">list</a>(\*\*<a href="src/telnyx/types/alphanumeric_sender_id_list_params.py">params</a>) -> <a href="./src/telnyx/types/alphanumeric_sender_id.py">SyncDefaultFlatPagination[AlphanumericSenderID]</a></code>
- <code title="delete /alphanumeric_sender_ids/{id}">client.alphanumeric_sender_ids.<a href="./src/telnyx/resources/alphanumeric_sender_ids.py">delete</a>(id) -> <a href="./src/telnyx/types/alphanumeric_sender_id_delete_response.py">AlphanumericSenderIDDeleteResponse</a></code>

# MessagingProfileMetrics

Types:

```python
from telnyx.types import MessagingMetricsTimeFrame, MessagingProfileMetricListResponse
```

Methods:

- <code title="get /messaging_profile_metrics">client.messaging_profile_metrics.<a href="./src/telnyx/resources/messaging_profile_metrics.py">list</a>(\*\*<a href="src/telnyx/types/messaging_profile_metric_list_params.py">params</a>) -> <a href="./src/telnyx/types/messaging_profile_metric_list_response.py">MessagingProfileMetricListResponse</a></code>

# SessionAnalysis

Types:

```python
from telnyx.types import EventNode, SessionAnalysisRetrieveResponse
```

Methods:

- <code title="get /session_analysis/{record_type}/{event_id}">client.session_analysis.<a href="./src/telnyx/resources/session_analysis/session_analysis.py">retrieve</a>(event_id, \*, record_type, \*\*<a href="src/telnyx/types/session_analysis_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/session_analysis_retrieve_response.py">SessionAnalysisRetrieveResponse</a></code>

## Metadata

Types:

```python
from telnyx.types.session_analysis import (
    ChildRelationshipInfo,
    MetadataFieldMapping,
    ParentRelationshipInfo,
    MetadataRetrieveResponse,
    MetadataRetrieveRecordTypeResponse,
)
```

Methods:

- <code title="get /session_analysis/metadata">client.session_analysis.metadata.<a href="./src/telnyx/resources/session_analysis/metadata.py">retrieve</a>() -> <a href="./src/telnyx/types/session_analysis/metadata_retrieve_response.py">MetadataRetrieveResponse</a></code>
- <code title="get /session_analysis/metadata/{record_type}">client.session_analysis.metadata.<a href="./src/telnyx/resources/session_analysis/metadata.py">retrieve_record_type</a>(record_type) -> <a href="./src/telnyx/types/session_analysis/metadata_retrieve_record_type_response.py">MetadataRetrieveRecordTypeResponse</a></code>

# Whatsapp

## BusinessAccounts

Types:

```python
from telnyx.types.whatsapp import BusinessAccountRetrieveResponse, BusinessAccountListResponse
```

Methods:

- <code title="get /whatsapp/business_accounts/{id}">client.whatsapp.business_accounts.<a href="./src/telnyx/resources/whatsapp/business_accounts/business_accounts.py">retrieve</a>(id) -> <a href="./src/telnyx/types/whatsapp/business_account_retrieve_response.py">BusinessAccountRetrieveResponse</a></code>
- <code title="get /whatsapp/business_accounts">client.whatsapp.business_accounts.<a href="./src/telnyx/resources/whatsapp/business_accounts/business_accounts.py">list</a>(\*\*<a href="src/telnyx/types/whatsapp/business_account_list_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/business_account_list_response.py">SyncDefaultFlatPagination[BusinessAccountListResponse]</a></code>
- <code title="delete /whatsapp/business_accounts/{id}">client.whatsapp.business_accounts.<a href="./src/telnyx/resources/whatsapp/business_accounts/business_accounts.py">delete</a>(id) -> None</code>

### PhoneNumbers

Methods:

- <code title="get /whatsapp/business_accounts/{id}/phone_numbers">client.whatsapp.business_accounts.phone_numbers.<a href="./src/telnyx/resources/whatsapp/business_accounts/phone_numbers.py">list</a>(id, \*\*<a href="src/telnyx/types/whatsapp/business_accounts/phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/whatsapp_phone_response.py">SyncDefaultFlatPagination[WhatsappPhoneResponse]</a></code>
- <code title="post /whatsapp/business_accounts/{id}/phone_numbers">client.whatsapp.business_accounts.phone_numbers.<a href="./src/telnyx/resources/whatsapp/business_accounts/phone_numbers.py">initialize_verification</a>(id, \*\*<a href="src/telnyx/types/whatsapp/business_accounts/phone_number_initialize_verification_params.py">params</a>) -> None</code>

### Settings

Types:

```python
from telnyx.types.whatsapp.business_accounts import (
    WabaSettings,
    SettingRetrieveResponse,
    SettingUpdateResponse,
)
```

Methods:

- <code title="get /whatsapp/business_accounts/{id}/settings">client.whatsapp.business_accounts.settings.<a href="./src/telnyx/resources/whatsapp/business_accounts/settings.py">retrieve</a>(id) -> <a href="./src/telnyx/types/whatsapp/business_accounts/setting_retrieve_response.py">SettingRetrieveResponse</a></code>
- <code title="patch /whatsapp/business_accounts/{id}/settings">client.whatsapp.business_accounts.settings.<a href="./src/telnyx/resources/whatsapp/business_accounts/settings.py">update</a>(id, \*\*<a href="src/telnyx/types/whatsapp/business_accounts/setting_update_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/business_accounts/setting_update_response.py">SettingUpdateResponse</a></code>

## Templates

Types:

```python
from telnyx.types.whatsapp import (
    WhatsappTemplateBodyComponent,
    WhatsappTemplateButtonsComponent,
    WhatsappTemplateCarouselComponent,
    WhatsappTemplateFooterComponent,
    WhatsappTemplateHeaderComponent,
    TemplateCreateResponse,
)
```

Methods:

- <code title="post /whatsapp/message_templates">client.whatsapp.templates.<a href="./src/telnyx/resources/whatsapp/templates.py">create</a>(\*\*<a href="src/telnyx/types/whatsapp/template_create_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/template_create_response.py">TemplateCreateResponse</a></code>
- <code title="get /whatsapp/message_templates">client.whatsapp.templates.<a href="./src/telnyx/resources/whatsapp/templates.py">list</a>(\*\*<a href="src/telnyx/types/whatsapp/template_list_params.py">params</a>) -> <a href="./src/telnyx/types/shared/whatsapp_template_data.py">SyncDefaultFlatPagination[WhatsappTemplateData]</a></code>

## PhoneNumbers

Types:

```python
from telnyx.types.whatsapp import (
    WhatsappPhoneResponse,
    PhoneNumberGetResponse,
    PhoneNumberRetrieveConversationWindowResponse,
    PhoneNumberRetrievePhoneNumberResponse,
)
```

Methods:

- <code title="get /whatsapp/phone_numbers">client.whatsapp.phone_numbers.<a href="./src/telnyx/resources/whatsapp/phone_numbers/phone_numbers.py">list</a>(\*\*<a href="src/telnyx/types/whatsapp/phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/whatsapp_phone_response.py">SyncDefaultFlatPagination[WhatsappPhoneResponse]</a></code>
- <code title="delete /whatsapp/phone_numbers/{phone_number}">client.whatsapp.phone_numbers.<a href="./src/telnyx/resources/whatsapp/phone_numbers/phone_numbers.py">delete</a>(phone_number) -> None</code>
- <code title="get /whatsapp/phone_numbers">client.whatsapp.phone_numbers.<a href="./src/telnyx/resources/whatsapp/phone_numbers/phone_numbers.py">get</a>(\*\*<a href="src/telnyx/types/whatsapp/phone_number_get_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/phone_number_get_response.py">PhoneNumberGetResponse</a></code>
- <code title="post /whatsapp/phone_numbers/{phone_number}/resend_verification">client.whatsapp.phone_numbers.<a href="./src/telnyx/resources/whatsapp/phone_numbers/phone_numbers.py">resend_verification</a>(phone_number, \*\*<a href="src/telnyx/types/whatsapp/phone_number_resend_verification_params.py">params</a>) -> None</code>
- <code title="get /whatsapp/phone_numbers/{phone_number}/conversation_window">client.whatsapp.phone_numbers.<a href="./src/telnyx/resources/whatsapp/phone_numbers/phone_numbers.py">retrieve_conversation_window</a>(phone_number, \*\*<a href="src/telnyx/types/whatsapp/phone_number_retrieve_conversation_window_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/phone_number_retrieve_conversation_window_response.py">PhoneNumberRetrieveConversationWindowResponse</a></code>
- <code title="get /whatsapp/phone_numbers/{phone_number}">client.whatsapp.phone_numbers.<a href="./src/telnyx/resources/whatsapp/phone_numbers/phone_numbers.py">retrieve_phone_number</a>(phone_number) -> <a href="./src/telnyx/types/whatsapp/phone_number_retrieve_phone_number_response.py">PhoneNumberRetrievePhoneNumberResponse</a></code>
- <code title="post /whatsapp/phone_numbers/{phone_number}/verify">client.whatsapp.phone_numbers.<a href="./src/telnyx/resources/whatsapp/phone_numbers/phone_numbers.py">verify</a>(phone_number, \*\*<a href="src/telnyx/types/whatsapp/phone_number_verify_params.py">params</a>) -> None</code>

### CallingSettings

Types:

```python
from telnyx.types.whatsapp.phone_numbers import (
    WhatsappCallingSettingsData,
    CallingSettingRetrieveResponse,
    CallingSettingUpdateResponse,
)
```

Methods:

- <code title="get /whatsapp/phone_numbers/{phone_number}/calling_settings">client.whatsapp.phone_numbers.calling_settings.<a href="./src/telnyx/resources/whatsapp/phone_numbers/calling_settings.py">retrieve</a>(phone_number) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/calling_setting_retrieve_response.py">CallingSettingRetrieveResponse</a></code>
- <code title="patch /whatsapp/phone_numbers/{phone_number}/calling_settings">client.whatsapp.phone_numbers.calling_settings.<a href="./src/telnyx/resources/whatsapp/phone_numbers/calling_settings.py">update</a>(phone_number, \*\*<a href="src/telnyx/types/whatsapp/phone_numbers/calling_setting_update_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/calling_setting_update_response.py">CallingSettingUpdateResponse</a></code>

### Profile

Types:

```python
from telnyx.types.whatsapp.phone_numbers import (
    WhatsappProfileData,
    ProfileRetrieveResponse,
    ProfileUpdateResponse,
)
```

Methods:

- <code title="get /whatsapp/phone_numbers/{phone_number}/profile">client.whatsapp.phone_numbers.profile.<a href="./src/telnyx/resources/whatsapp/phone_numbers/profile/profile.py">retrieve</a>(phone_number) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/profile_retrieve_response.py">ProfileRetrieveResponse</a></code>
- <code title="patch /whatsapp/phone_numbers/{phone_number}/profile">client.whatsapp.phone_numbers.profile.<a href="./src/telnyx/resources/whatsapp/phone_numbers/profile/profile.py">update</a>(phone_number, \*\*<a href="src/telnyx/types/whatsapp/phone_numbers/profile_update_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/profile_update_response.py">ProfileUpdateResponse</a></code>

#### Photo

Types:

```python
from telnyx.types.whatsapp.phone_numbers.profile import PhotoRetrieveResponse, PhotoUploadResponse
```

Methods:

- <code title="get /whatsapp/phone_numbers/{phone_number}/profile/photo">client.whatsapp.phone_numbers.profile.photo.<a href="./src/telnyx/resources/whatsapp/phone_numbers/profile/photo.py">retrieve</a>(phone_number) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/profile/photo_retrieve_response.py">PhotoRetrieveResponse</a></code>
- <code title="delete /whatsapp/phone_numbers/{phone_number}/profile/photo">client.whatsapp.phone_numbers.profile.photo.<a href="./src/telnyx/resources/whatsapp/phone_numbers/profile/photo.py">delete</a>(phone_number) -> None</code>
- <code title="post /whatsapp/phone_numbers/{phone_number}/profile/photo">client.whatsapp.phone_numbers.profile.photo.<a href="./src/telnyx/resources/whatsapp/phone_numbers/profile/photo.py">upload</a>(phone_number, \*\*<a href="src/telnyx/types/whatsapp/phone_numbers/profile/photo_upload_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/profile/photo_upload_response.py">PhotoUploadResponse</a></code>

### ConversationalComponents

Types:

```python
from telnyx.types.whatsapp.phone_numbers import (
    WhatsappConversationalComponent,
    ConversationalComponentListResponse,
    ConversationalComponentPatchAllResponse,
)
```

Methods:

- <code title="get /whatsapp/phone_numbers/{phone_number}/conversational_components">client.whatsapp.phone_numbers.conversational_components.<a href="./src/telnyx/resources/whatsapp/phone_numbers/conversational_components.py">list</a>(phone_number) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/conversational_component_list_response.py">ConversationalComponentListResponse</a></code>
- <code title="patch /whatsapp/phone_numbers/{phone_number}/conversational_components">client.whatsapp.phone_numbers.conversational_components.<a href="./src/telnyx/resources/whatsapp/phone_numbers/conversational_components.py">patch_all</a>(phone_number, \*\*<a href="src/telnyx/types/whatsapp/phone_numbers/conversational_component_patch_all_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/conversational_component_patch_all_response.py">ConversationalComponentPatchAllResponse</a></code>

### CallingRouting

Types:

```python
from telnyx.types.whatsapp.phone_numbers import (
    WhatsappCallingRoutingData,
    CallingRoutingListResponse,
    CallingRoutingPatchAllResponse,
)
```

Methods:

- <code title="get /whatsapp/phone_numbers/{id}/calling_routing">client.whatsapp.phone_numbers.calling_routing.<a href="./src/telnyx/resources/whatsapp/phone_numbers/calling_routing.py">list</a>(id) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/calling_routing_list_response.py">CallingRoutingListResponse</a></code>
- <code title="patch /whatsapp/phone_numbers/{id}/calling_routing">client.whatsapp.phone_numbers.calling_routing.<a href="./src/telnyx/resources/whatsapp/phone_numbers/calling_routing.py">patch_all</a>(id, \*\*<a href="src/telnyx/types/whatsapp/phone_numbers/calling_routing_patch_all_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/phone_numbers/calling_routing_patch_all_response.py">CallingRoutingPatchAllResponse</a></code>

## UserData

Types:

```python
from telnyx.types.whatsapp import WhatsappUserData, UserDataRetrieveResponse, UserDataUpdateResponse
```

Methods:

- <code title="get /whatsapp/user_data">client.whatsapp.user_data.<a href="./src/telnyx/resources/whatsapp/user_data.py">retrieve</a>() -> <a href="./src/telnyx/types/whatsapp/user_data_retrieve_response.py">UserDataRetrieveResponse</a></code>
- <code title="patch /whatsapp/user_data">client.whatsapp.user_data.<a href="./src/telnyx/resources/whatsapp/user_data.py">update</a>(\*\*<a href="src/telnyx/types/whatsapp/user_data_update_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/user_data_update_response.py">UserDataUpdateResponse</a></code>

## Signup

Types:

```python
from telnyx.types.whatsapp import SignupListResponse, SignupRetrieveStatusResponse
```

Methods:

- <code title="get /whatsapp/signup">client.whatsapp.signup.<a href="./src/telnyx/resources/whatsapp/signup.py">list</a>(\*\*<a href="src/telnyx/types/whatsapp/signup_list_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/signup_list_response.py">SyncDefaultFlatPagination[SignupListResponse]</a></code>
- <code title="get /whatsapp/signup/{id}/status">client.whatsapp.signup.<a href="./src/telnyx/resources/whatsapp/signup.py">retrieve_status</a>(id) -> <a href="./src/telnyx/types/whatsapp/signup_retrieve_status_response.py">SignupRetrieveStatusResponse</a></code>

## HostedSignups

Types:

```python
from telnyx.types.whatsapp import (
    WhatsappHostedSignup,
    HostedSignupCreateResponse,
    HostedSignupRetrieveResponse,
)
```

Methods:

- <code title="post /whatsapp/hosted_signups">client.whatsapp.hosted_signups.<a href="./src/telnyx/resources/whatsapp/hosted_signups.py">create</a>(\*\*<a href="src/telnyx/types/whatsapp/hosted_signup_create_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/hosted_signup_create_response.py">HostedSignupCreateResponse</a></code>
- <code title="get /whatsapp/hosted_signups/{id}">client.whatsapp.hosted_signups.<a href="./src/telnyx/resources/whatsapp/hosted_signups.py">retrieve</a>(id) -> <a href="./src/telnyx/types/whatsapp/hosted_signup_retrieve_response.py">HostedSignupRetrieveResponse</a></code>
- <code title="get /whatsapp/hosted_signups">client.whatsapp.hosted_signups.<a href="./src/telnyx/resources/whatsapp/hosted_signups.py">list</a>(\*\*<a href="src/telnyx/types/whatsapp/hosted_signup_list_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp/whatsapp_hosted_signup.py">SyncDefaultFlatPagination[WhatsappHostedSignup]</a></code>

# WhatsappMessageTemplates

Types:

```python
from telnyx.types import (
    WhatsappMessageTemplateRetrieveResponse,
    WhatsappMessageTemplateUpdateResponse,
)
```

Methods:

- <code title="get /whatsapp/message_templates/{id}">client.whatsapp_message_templates.<a href="./src/telnyx/resources/whatsapp_message_templates.py">retrieve</a>(id) -> <a href="./src/telnyx/types/whatsapp_message_template_retrieve_response.py">WhatsappMessageTemplateRetrieveResponse</a></code>
- <code title="patch /whatsapp/message_templates/{id}">client.whatsapp_message_templates.<a href="./src/telnyx/resources/whatsapp_message_templates.py">update</a>(id, \*\*<a href="src/telnyx/types/whatsapp_message_template_update_params.py">params</a>) -> <a href="./src/telnyx/types/whatsapp_message_template_update_response.py">WhatsappMessageTemplateUpdateResponse</a></code>
- <code title="delete /whatsapp/message_templates/{id}">client.whatsapp_message_templates.<a href="./src/telnyx/resources/whatsapp_message_templates.py">delete</a>(id) -> None</code>

# X402

## CreditAccount

Types:

```python
from telnyx.types.x402 import CreditAccountCreateQuoteResponse, CreditAccountSettleResponse
```

Methods:

- <code title="post /x402/credit_account/quote">client.x402.credit_account.<a href="./src/telnyx/resources/x402/credit_account/credit_account.py">create_quote</a>(\*\*<a href="src/telnyx/types/x402/credit_account_create_quote_params.py">params</a>) -> <a href="./src/telnyx/types/x402/credit_account_create_quote_response.py">CreditAccountCreateQuoteResponse</a></code>
- <code title="post /x402/credit_account">client.x402.credit_account.<a href="./src/telnyx/resources/x402/credit_account/credit_account.py">settle</a>(\*\*<a href="src/telnyx/types/x402/credit_account_settle_params.py">params</a>) -> <a href="./src/telnyx/types/x402/credit_account_settle_response.py">CreditAccountSettleResponse</a></code>

### Payments

Types:

```python
from telnyx.types.x402.credit_account import X402TransactionRecord, PaymentRetrieveResponse
```

Methods:

- <code title="get /x402/credit_account/payments/{id}">client.x402.credit_account.payments.<a href="./src/telnyx/resources/x402/credit_account/payments.py">retrieve</a>(id) -> <a href="./src/telnyx/types/x402/credit_account/payment_retrieve_response.py">PaymentRetrieveResponse</a></code>
- <code title="get /x402/credit_account/payments">client.x402.credit_account.payments.<a href="./src/telnyx/resources/x402/credit_account/payments.py">list</a>(\*\*<a href="src/telnyx/types/x402/credit_account/payment_list_params.py">params</a>) -> <a href="./src/telnyx/types/x402/credit_account/x402_transaction_record.py">SyncDefaultFlatPagination[X402TransactionRecord]</a></code>

# VoiceClones

Types:

```python
from telnyx.types import VoiceCloneData, VoiceCloneResponse, VoiceDesignsPaginationMeta
```

Methods:

- <code title="post /voice_clones">client.voice_clones.<a href="./src/telnyx/resources/voice_clones.py">create</a>(\*\*<a href="src/telnyx/types/voice_clone_create_params.py">params</a>) -> <a href="./src/telnyx/types/voice_clone_response.py">VoiceCloneResponse</a></code>
- <code title="patch /voice_clones/{id}">client.voice_clones.<a href="./src/telnyx/resources/voice_clones.py">update</a>(id, \*\*<a href="src/telnyx/types/voice_clone_update_params.py">params</a>) -> <a href="./src/telnyx/types/voice_clone_response.py">VoiceCloneResponse</a></code>
- <code title="get /voice_clones">client.voice_clones.<a href="./src/telnyx/resources/voice_clones.py">list</a>(\*\*<a href="src/telnyx/types/voice_clone_list_params.py">params</a>) -> <a href="./src/telnyx/types/voice_clone_data.py">SyncDefaultFlatPagination[VoiceCloneData]</a></code>
- <code title="delete /voice_clones/{id}">client.voice_clones.<a href="./src/telnyx/resources/voice_clones.py">delete</a>(id) -> None</code>
- <code title="post /voice_clones/from_upload">client.voice_clones.<a href="./src/telnyx/resources/voice_clones.py">create_from_upload</a>(\*\*<a href="src/telnyx/types/voice_clone_create_from_upload_params.py">params</a>) -> <a href="./src/telnyx/types/voice_clone_response.py">VoiceCloneResponse</a></code>
- <code title="get /voice_clones/{id}/sample">client.voice_clones.<a href="./src/telnyx/resources/voice_clones.py">download_sample</a>(id) -> BinaryAPIResponse</code>
- <code title="post /voice_clones/from_sample">client.voice_clones.<a href="./src/telnyx/resources/voice_clones.py">from_sample</a>(\*\*<a href="src/telnyx/types/voice_clone_from_sample_params.py">params</a>) -> <a href="./src/telnyx/types/voice_clone_response.py">VoiceCloneResponse</a></code>

# VoiceDesigns

Types:

```python
from telnyx.types import (
    VoiceDesignData,
    VoiceDesignResponse,
    VoiceDesignSummaryData,
    VoiceDesignRenameResponse,
)
```

Methods:

- <code title="post /voice_designs">client.voice_designs.<a href="./src/telnyx/resources/voice_designs.py">create</a>(\*\*<a href="src/telnyx/types/voice_design_create_params.py">params</a>) -> <a href="./src/telnyx/types/voice_design_response.py">VoiceDesignResponse</a></code>
- <code title="get /voice_designs/{id}">client.voice_designs.<a href="./src/telnyx/resources/voice_designs.py">retrieve</a>(id, \*\*<a href="src/telnyx/types/voice_design_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/voice_design_response.py">VoiceDesignResponse</a></code>
- <code title="get /voice_designs">client.voice_designs.<a href="./src/telnyx/resources/voice_designs.py">list</a>(\*\*<a href="src/telnyx/types/voice_design_list_params.py">params</a>) -> <a href="./src/telnyx/types/voice_design_summary_data.py">SyncDefaultFlatPagination[VoiceDesignSummaryData]</a></code>
- <code title="delete /voice_designs/{id}">client.voice_designs.<a href="./src/telnyx/resources/voice_designs.py">delete</a>(id) -> None</code>
- <code title="delete /voice_designs/{id}/versions/{version}">client.voice_designs.<a href="./src/telnyx/resources/voice_designs.py">delete_version</a>(version, \*, id) -> None</code>
- <code title="get /voice_designs/{id}/sample">client.voice_designs.<a href="./src/telnyx/resources/voice_designs.py">download_sample</a>(id, \*\*<a href="src/telnyx/types/voice_design_download_sample_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="patch /voice_designs/{id}">client.voice_designs.<a href="./src/telnyx/resources/voice_designs.py">rename</a>(id, \*\*<a href="src/telnyx/types/voice_design_rename_params.py">params</a>) -> <a href="./src/telnyx/types/voice_design_rename_response.py">VoiceDesignRenameResponse</a></code>

# TrafficPolicyProfiles

Types:

```python
from telnyx.types import (
    TrafficPolicyProfile,
    TrafficPolicyProfileCreateResponse,
    TrafficPolicyProfileRetrieveResponse,
    TrafficPolicyProfileUpdateResponse,
    TrafficPolicyProfileDeleteResponse,
    TrafficPolicyProfileListServicesResponse,
)
```

Methods:

- <code title="post /traffic_policy_profiles">client.traffic_policy_profiles.<a href="./src/telnyx/resources/traffic_policy_profiles.py">create</a>(\*\*<a href="src/telnyx/types/traffic_policy_profile_create_params.py">params</a>) -> <a href="./src/telnyx/types/traffic_policy_profile_create_response.py">TrafficPolicyProfileCreateResponse</a></code>
- <code title="get /traffic_policy_profiles/{id}">client.traffic_policy_profiles.<a href="./src/telnyx/resources/traffic_policy_profiles.py">retrieve</a>(id) -> <a href="./src/telnyx/types/traffic_policy_profile_retrieve_response.py">TrafficPolicyProfileRetrieveResponse</a></code>
- <code title="patch /traffic_policy_profiles/{id}">client.traffic_policy_profiles.<a href="./src/telnyx/resources/traffic_policy_profiles.py">update</a>(id, \*\*<a href="src/telnyx/types/traffic_policy_profile_update_params.py">params</a>) -> <a href="./src/telnyx/types/traffic_policy_profile_update_response.py">TrafficPolicyProfileUpdateResponse</a></code>
- <code title="get /traffic_policy_profiles">client.traffic_policy_profiles.<a href="./src/telnyx/resources/traffic_policy_profiles.py">list</a>(\*\*<a href="src/telnyx/types/traffic_policy_profile_list_params.py">params</a>) -> <a href="./src/telnyx/types/traffic_policy_profile.py">SyncDefaultFlatPagination[TrafficPolicyProfile]</a></code>
- <code title="delete /traffic_policy_profiles/{id}">client.traffic_policy_profiles.<a href="./src/telnyx/resources/traffic_policy_profiles.py">delete</a>(id) -> <a href="./src/telnyx/types/traffic_policy_profile_delete_response.py">TrafficPolicyProfileDeleteResponse</a></code>
- <code title="get /traffic_policy_profiles/services">client.traffic_policy_profiles.<a href="./src/telnyx/resources/traffic_policy_profiles.py">list_services</a>(\*\*<a href="src/telnyx/types/traffic_policy_profile_list_services_params.py">params</a>) -> <a href="./src/telnyx/types/traffic_policy_profile_list_services_response.py">SyncDefaultFlatPagination[TrafficPolicyProfileListServicesResponse]</a></code>

# Enterprises

Types:

```python
from telnyx.types import (
    BillingContact,
    EnterprisePublic,
    EnterprisePublicWrapped,
    NumberReputationPaginationMeta,
    OrganizationContact,
    PhysicalAddress,
)
```

Methods:

- <code title="post /enterprises">client.enterprises.<a href="./src/telnyx/resources/enterprises/enterprises.py">create</a>(\*\*<a href="src/telnyx/types/enterprise_create_params.py">params</a>) -> <a href="./src/telnyx/types/enterprise_public_wrapped.py">EnterprisePublicWrapped</a></code>
- <code title="get /enterprises/{enterprise_id}">client.enterprises.<a href="./src/telnyx/resources/enterprises/enterprises.py">retrieve</a>(enterprise_id) -> <a href="./src/telnyx/types/enterprise_public_wrapped.py">EnterprisePublicWrapped</a></code>
- <code title="put /enterprises/{enterprise_id}">client.enterprises.<a href="./src/telnyx/resources/enterprises/enterprises.py">update</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprise_update_params.py">params</a>) -> <a href="./src/telnyx/types/enterprise_public_wrapped.py">EnterprisePublicWrapped</a></code>
- <code title="get /enterprises">client.enterprises.<a href="./src/telnyx/resources/enterprises/enterprises.py">list</a>(\*\*<a href="src/telnyx/types/enterprise_list_params.py">params</a>) -> <a href="./src/telnyx/types/enterprise_public.py">SyncDefaultFlatPagination[EnterprisePublic]</a></code>
- <code title="delete /enterprises/{enterprise_id}">client.enterprises.<a href="./src/telnyx/resources/enterprises/enterprises.py">delete</a>(enterprise_id) -> None</code>
- <code title="post /enterprises/{enterprise_id}/branded_calling">client.enterprises.<a href="./src/telnyx/resources/enterprises/enterprises.py">branded_calling</a>(enterprise_id) -> <a href="./src/telnyx/types/enterprise_public_wrapped.py">EnterprisePublicWrapped</a></code>

## Reputation

Types:

```python
from telnyx.types.enterprises import (
    EnterpriseReputationPublic,
    EnterpriseReputationPublicWrapped,
    ReputationCheckFrequency,
)
```

Methods:

- <code title="get /enterprises/{enterprise_id}/reputation">client.enterprises.reputation.<a href="./src/telnyx/resources/enterprises/reputation/reputation.py">retrieve</a>(enterprise_id) -> <a href="./src/telnyx/types/enterprises/enterprise_reputation_public_wrapped.py">EnterpriseReputationPublicWrapped</a></code>
- <code title="delete /enterprises/{enterprise_id}/reputation">client.enterprises.reputation.<a href="./src/telnyx/resources/enterprises/reputation/reputation.py">disable</a>(enterprise_id) -> None</code>
- <code title="post /enterprises/{enterprise_id}/reputation">client.enterprises.reputation.<a href="./src/telnyx/resources/enterprises/reputation/reputation.py">enable</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation_enable_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/enterprise_reputation_public_wrapped.py">EnterpriseReputationPublicWrapped</a></code>
- <code title="patch /enterprises/{enterprise_id}/reputation/frequency">client.enterprises.reputation.<a href="./src/telnyx/resources/enterprises/reputation/reputation.py">update_frequency</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation_update_frequency_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/enterprise_reputation_public_wrapped.py">EnterpriseReputationPublicWrapped</a></code>
- <code title="patch /enterprises/{enterprise_id}/reputation/webhook">client.enterprises.reputation.<a href="./src/telnyx/resources/enterprises/reputation/reputation.py">update_webhook</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation_update_webhook_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/enterprise_reputation_public_wrapped.py">EnterpriseReputationPublicWrapped</a></code>

### Numbers

Types:

```python
from telnyx.types.enterprises.reputation import (
    ReputationNumberSource,
    ReputationOwnershipStatus,
    ReputationPhoneNumber,
    ReputationPhoneNumberList,
    ReputationPhoneNumberListWithReputation,
    ReputationPhoneNumberWithReputation,
    NumberRefreshResponse,
    NumberRetrieveOwnershipResponse,
)
```

Methods:

- <code title="get /enterprises/{enterprise_id}/reputation/numbers/{phone_number}">client.enterprises.reputation.numbers.<a href="./src/telnyx/resources/enterprises/reputation/numbers.py">retrieve</a>(phone_number, \*, enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/number_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/reputation_phone_number_with_reputation.py">ReputationPhoneNumberWithReputation</a></code>
- <code title="get /enterprises/{enterprise_id}/reputation/numbers">client.enterprises.reputation.numbers.<a href="./src/telnyx/resources/enterprises/reputation/numbers.py">list</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/number_list_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/reputation_phone_number.py">SyncDefaultFlatPagination[ReputationPhoneNumber]</a></code>
- <code title="post /enterprises/{enterprise_id}/reputation/numbers">client.enterprises.reputation.numbers.<a href="./src/telnyx/resources/enterprises/reputation/numbers.py">associate</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/number_associate_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/reputation_phone_number_list.py">ReputationPhoneNumberList</a></code>
- <code title="delete /enterprises/{enterprise_id}/reputation/numbers/{phone_number}">client.enterprises.reputation.numbers.<a href="./src/telnyx/resources/enterprises/reputation/numbers.py">disassociate</a>(phone_number, \*, enterprise_id) -> None</code>
- <code title="post /enterprises/{enterprise_id}/reputation/numbers/{phone_number}/ownership_confirm">client.enterprises.reputation.numbers.<a href="./src/telnyx/resources/enterprises/reputation/numbers.py">ownership_confirm</a>(phone_number, \*, enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/number_ownership_confirm_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/reputation_phone_number_with_reputation.py">ReputationPhoneNumberWithReputation</a></code>
- <code title="post /enterprises/{enterprise_id}/reputation/numbers/refresh">client.enterprises.reputation.numbers.<a href="./src/telnyx/resources/enterprises/reputation/numbers.py">refresh</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/number_refresh_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/number_refresh_response.py">NumberRefreshResponse</a></code>
- <code title="get /enterprises/{enterprise_id}/reputation/numbers/{phone_number}/ownership">client.enterprises.reputation.numbers.<a href="./src/telnyx/resources/enterprises/reputation/numbers.py">retrieve_ownership</a>(phone_number, \*, enterprise_id) -> <a href="./src/telnyx/types/enterprises/reputation/number_retrieve_ownership_response.py">NumberRetrieveOwnershipResponse</a></code>

### Loa

Types:

```python
from telnyx.types.enterprises.reputation import AgentInput, LoaListResponse
```

Methods:

- <code title="patch /enterprises/{enterprise_id}/reputation/loa">client.enterprises.reputation.loa.<a href="./src/telnyx/resources/enterprises/reputation/loa.py">update</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/loa_update_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/enterprise_reputation_public_wrapped.py">EnterpriseReputationPublicWrapped</a></code>
- <code title="get /enterprises/{enterprise_id}/reputation/loa">client.enterprises.reputation.loa.<a href="./src/telnyx/resources/enterprises/reputation/loa.py">list</a>(enterprise_id) -> <a href="./src/telnyx/types/enterprises/reputation/loa_list_response.py">LoaListResponse</a></code>
- <code title="post /enterprises/{enterprise_id}/reputation/loa">client.enterprises.reputation.loa.<a href="./src/telnyx/resources/enterprises/reputation/loa.py">render</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/loa_render_params.py">params</a>) -> BinaryAPIResponse</code>

### Remediation

Types:

```python
from telnyx.types.enterprises.reputation import (
    RemediationPerNumberResults,
    RemediationRequest,
    RemediationRequestWrapped,
    RemediationStatus,
    RemediationListResponse,
)
```

Methods:

- <code title="post /enterprises/{enterprise_id}/reputation/remediation">client.enterprises.reputation.remediation.<a href="./src/telnyx/resources/enterprises/reputation/remediation.py">create</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/remediation_create_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/remediation_request_wrapped.py">RemediationRequestWrapped</a></code>
- <code title="get /enterprises/{enterprise_id}/reputation/remediation/{remediation_id}">client.enterprises.reputation.remediation.<a href="./src/telnyx/resources/enterprises/reputation/remediation.py">retrieve</a>(remediation_id, \*, enterprise_id) -> <a href="./src/telnyx/types/enterprises/reputation/remediation_request_wrapped.py">RemediationRequestWrapped</a></code>
- <code title="get /enterprises/{enterprise_id}/reputation/remediation">client.enterprises.reputation.remediation.<a href="./src/telnyx/resources/enterprises/reputation/remediation.py">list</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/remediation_list_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/remediation_list_response.py">SyncDefaultFlatPagination[RemediationListResponse]</a></code>

### ExternalVerification

Types:

```python
from telnyx.types.enterprises.reputation import (
    ExternalVerification,
    ExternalVerificationStatus,
    ExternalVerificationWrapped,
)
```

Methods:

- <code title="post /enterprises/{enterprise_id}/reputation/external_verification">client.enterprises.reputation.external_verification.<a href="./src/telnyx/resources/enterprises/reputation/external_verification.py">create</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/reputation/external_verification_create_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/external_verification_wrapped.py">ExternalVerificationWrapped</a></code>
- <code title="get /enterprises/{enterprise_id}/reputation/external_verification">client.enterprises.reputation.external_verification.<a href="./src/telnyx/resources/enterprises/reputation/external_verification.py">list</a>(enterprise_id) -> <a href="./src/telnyx/types/enterprises/reputation/external_verification_wrapped.py">ExternalVerificationWrapped</a></code>

## Dir

Methods:

- <code title="post /enterprises/{enterprise_id}/dir">client.enterprises.dir.<a href="./src/telnyx/resources/enterprises/dir.py">create</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/dir_create_params.py">params</a>) -> <a href="./src/telnyx/types/dir_wrapped.py">DirWrapped</a></code>
- <code title="get /enterprises/{enterprise_id}/dir">client.enterprises.dir.<a href="./src/telnyx/resources/enterprises/dir.py">list</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/dir_list_params.py">params</a>) -> <a href="./src/telnyx/types/dir/dir.py">SyncDefaultFlatPagination[Dir]</a></code>

## VerifyEmail

Types:

```python
from telnyx.types.enterprises import (
    EnterpriseEmailVerificationStatus,
    EnterpriseEmailVerificationStatusWrapped,
)
```

Methods:

- <code title="post /enterprises/{enterprise_id}/verify_email">client.enterprises.verify_email.<a href="./src/telnyx/resources/enterprises/verify_email.py">create</a>(enterprise_id) -> <a href="./src/telnyx/types/enterprises/enterprise_email_verification_status_wrapped.py">EnterpriseEmailVerificationStatusWrapped</a></code>
- <code title="post /enterprises/{enterprise_id}/verify_email/confirm">client.enterprises.verify_email.<a href="./src/telnyx/resources/enterprises/verify_email.py">confirm</a>(enterprise_id, \*\*<a href="src/telnyx/types/enterprises/verify_email_confirm_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/enterprise_email_verification_status_wrapped.py">EnterpriseEmailVerificationStatusWrapped</a></code>

# Reputation

## Numbers

Methods:

- <code title="get /reputation/numbers/{phone_number}">client.reputation.numbers.<a href="./src/telnyx/resources/reputation/numbers.py">retrieve</a>(phone_number, \*\*<a href="src/telnyx/types/reputation/number_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/reputation_phone_number_with_reputation.py">ReputationPhoneNumberWithReputation</a></code>
- <code title="get /reputation/numbers">client.reputation.numbers.<a href="./src/telnyx/resources/reputation/numbers.py">list</a>(\*\*<a href="src/telnyx/types/reputation/number_list_params.py">params</a>) -> <a href="./src/telnyx/types/enterprises/reputation/reputation_phone_number.py">SyncDefaultFlatPagination[ReputationPhoneNumber]</a></code>
- <code title="delete /reputation/numbers/{phone_number}">client.reputation.numbers.<a href="./src/telnyx/resources/reputation/numbers.py">delete</a>(phone_number) -> None</code>

# TermsOfService

Types:

```python
from telnyx.types import TermsOfServiceRetrieveInfoResponse, TermsOfServiceRetrieveStatusResponse
```

Methods:

- <code title="get /terms_of_service/info">client.terms_of_service.<a href="./src/telnyx/resources/terms_of_service/terms_of_service.py">retrieve_info</a>(\*\*<a href="src/telnyx/types/terms_of_service_retrieve_info_params.py">params</a>) -> <a href="./src/telnyx/types/terms_of_service_retrieve_info_response.py">TermsOfServiceRetrieveInfoResponse</a></code>
- <code title="get /terms_of_service/status">client.terms_of_service.<a href="./src/telnyx/resources/terms_of_service/terms_of_service.py">retrieve_status</a>(\*\*<a href="src/telnyx/types/terms_of_service_retrieve_status_params.py">params</a>) -> <a href="./src/telnyx/types/terms_of_service_retrieve_status_response.py">TermsOfServiceRetrieveStatusResponse</a></code>

## NumberReputation

Methods:

- <code title="post /terms_of_service/number_reputation/agree">client.terms_of_service.number_reputation.<a href="./src/telnyx/resources/terms_of_service/number_reputation.py">agree</a>() -> <a href="./src/telnyx/types/terms_of_service/tos_agreement_wrapped.py">TosAgreementWrapped</a></code>

## Agreements

Types:

```python
from telnyx.types.terms_of_service import TosAgreement, TosAgreementWrapped, TosProductType
```

Methods:

- <code title="get /terms_of_service/agreements/{agreement_id}">client.terms_of_service.agreements.<a href="./src/telnyx/resources/terms_of_service/agreements.py">retrieve</a>(agreement_id) -> <a href="./src/telnyx/types/terms_of_service/tos_agreement_wrapped.py">TosAgreementWrapped</a></code>
- <code title="get /terms_of_service/agreements">client.terms_of_service.agreements.<a href="./src/telnyx/resources/terms_of_service/agreements.py">list</a>(\*\*<a href="src/telnyx/types/terms_of_service/agreement_list_params.py">params</a>) -> <a href="./src/telnyx/types/terms_of_service/tos_agreement.py">SyncDefaultFlatPagination[TosAgreement]</a></code>

## BrandedCalling

Methods:

- <code title="post /terms_of_service/branded_calling/agree">client.terms_of_service.branded_calling.<a href="./src/telnyx/resources/terms_of_service/branded_calling.py">agree</a>() -> <a href="./src/telnyx/types/terms_of_service/tos_agreement_wrapped.py">TosAgreementWrapped</a></code>

# PronunciationDicts

Types:

```python
from telnyx.types import (
    PronunciationDictAliasItem,
    PronunciationDictData,
    PronunciationDictItem,
    PronunciationDictPhonemeItem,
    PronunciationDictResponse,
)
```

Methods:

- <code title="post /pronunciation_dicts">client.pronunciation_dicts.<a href="./src/telnyx/resources/pronunciation_dicts.py">create</a>(\*\*<a href="src/telnyx/types/pronunciation_dict_create_params.py">params</a>) -> <a href="./src/telnyx/types/pronunciation_dict_response.py">PronunciationDictResponse</a></code>
- <code title="get /pronunciation_dicts/{id}">client.pronunciation_dicts.<a href="./src/telnyx/resources/pronunciation_dicts.py">retrieve</a>(id) -> <a href="./src/telnyx/types/pronunciation_dict_response.py">PronunciationDictResponse</a></code>
- <code title="patch /pronunciation_dicts/{id}">client.pronunciation_dicts.<a href="./src/telnyx/resources/pronunciation_dicts.py">update</a>(id, \*\*<a href="src/telnyx/types/pronunciation_dict_update_params.py">params</a>) -> <a href="./src/telnyx/types/pronunciation_dict_response.py">PronunciationDictResponse</a></code>
- <code title="get /pronunciation_dicts">client.pronunciation_dicts.<a href="./src/telnyx/resources/pronunciation_dicts.py">list</a>(\*\*<a href="src/telnyx/types/pronunciation_dict_list_params.py">params</a>) -> <a href="./src/telnyx/types/pronunciation_dict_data.py">SyncDefaultFlatPagination[PronunciationDictData]</a></code>
- <code title="delete /pronunciation_dicts/{id}">client.pronunciation_dicts.<a href="./src/telnyx/resources/pronunciation_dicts.py">delete</a>(id) -> None</code>

# UacConnections

Types:

```python
from telnyx.types import (
    UacConnection,
    UacExternalSettings,
    UacInbound,
    UacInboundRequest,
    UacInternalSettings,
    UacOutbound,
    UacConnectionCreateResponse,
    UacConnectionRetrieveResponse,
    UacConnectionUpdateResponse,
    UacConnectionDeleteResponse,
)
```

Methods:

- <code title="post /uac_connections">client.uac_connections.<a href="./src/telnyx/resources/uac_connections/uac_connections.py">create</a>(\*\*<a href="src/telnyx/types/uac_connection_create_params.py">params</a>) -> <a href="./src/telnyx/types/uac_connection_create_response.py">UacConnectionCreateResponse</a></code>
- <code title="get /uac_connections/{id}">client.uac_connections.<a href="./src/telnyx/resources/uac_connections/uac_connections.py">retrieve</a>(id) -> <a href="./src/telnyx/types/uac_connection_retrieve_response.py">UacConnectionRetrieveResponse</a></code>
- <code title="patch /uac_connections/{id}">client.uac_connections.<a href="./src/telnyx/resources/uac_connections/uac_connections.py">update</a>(id, \*\*<a href="src/telnyx/types/uac_connection_update_params.py">params</a>) -> <a href="./src/telnyx/types/uac_connection_update_response.py">UacConnectionUpdateResponse</a></code>
- <code title="get /uac_connections">client.uac_connections.<a href="./src/telnyx/resources/uac_connections/uac_connections.py">list</a>(\*\*<a href="src/telnyx/types/uac_connection_list_params.py">params</a>) -> <a href="./src/telnyx/types/uac_connection.py">SyncDefaultFlatPagination[UacConnection]</a></code>
- <code title="delete /uac_connections/{id}">client.uac_connections.<a href="./src/telnyx/resources/uac_connections/uac_connections.py">delete</a>(id) -> <a href="./src/telnyx/types/uac_connection_delete_response.py">UacConnectionDeleteResponse</a></code>

## Actions

Types:

```python
from telnyx.types.uac_connections import ActionCheckRegistrationStatusResponse
```

Methods:

- <code title="post /uac_connections/{id}/actions/check_registration_status">client.uac_connections.actions.<a href="./src/telnyx/resources/uac_connections/actions.py">check_registration_status</a>(id) -> <a href="./src/telnyx/types/uac_connections/action_check_registration_status_response.py">ActionCheckRegistrationStatusResponse</a></code>

# VoiceSDKCallReports

Types:

```python
from telnyx.types import (
    VoiceSDKCallReport,
    VoiceSDKCallReportLogEntry,
    VoiceSDKCallReportRetrieveResponse,
)
```

Methods:

- <code title="get /voice_sdk_call_reports/{call_id}">client.voice_sdk_call_reports.<a href="./src/telnyx/resources/voice_sdk_call_reports.py">retrieve</a>(call_id) -> <a href="./src/telnyx/types/voice_sdk_call_report_retrieve_response.py">VoiceSDKCallReportRetrieveResponse</a></code>
- <code title="get /voice_sdk_call_reports">client.voice_sdk_call_reports.<a href="./src/telnyx/resources/voice_sdk_call_reports.py">list</a>(\*\*<a href="src/telnyx/types/voice_sdk_call_report_list_params.py">params</a>) -> <a href="./src/telnyx/types/voice_sdk_call_report.py">SyncDefaultFlatPagination[VoiceSDKCallReport]</a></code>

# CallReasons

Types:

```python
from telnyx.types import (
    BrandedCallingPaginationMeta,
    CallReasonListResponse,
    CallReasonValidateResponse,
)
```

Methods:

- <code title="get /call_reasons">client.call_reasons.<a href="./src/telnyx/resources/call_reasons.py">list</a>(\*\*<a href="src/telnyx/types/call_reason_list_params.py">params</a>) -> <a href="./src/telnyx/types/call_reason_list_response.py">SyncDefaultFlatPagination[CallReasonListResponse]</a></code>
- <code title="post /call_reasons/validate">client.call_reasons.<a href="./src/telnyx/resources/call_reasons.py">validate</a>(\*\*<a href="src/telnyx/types/call_reason_validate_params.py">params</a>) -> <a href="./src/telnyx/types/call_reason_validate_response.py">CallReasonValidateResponse</a></code>

# Dir

Types:

```python
from telnyx.types import (
    BpoAuthorizationInput,
    Dir,
    DirList,
    DirStatus,
    DirWrapped,
    Document,
    SignaturePayload,
    DirDeleteResponse,
    DirListDocumentTypesResponse,
    DirRetrieveBpoAuthorizationsResponse,
)
```

Methods:

- <code title="get /dir/{dir_id}">client.dir.<a href="./src/telnyx/resources/dir/dir.py">retrieve</a>(dir_id) -> <a href="./src/telnyx/types/dir_wrapped.py">DirWrapped</a></code>
- <code title="patch /dir/{dir_id}">client.dir.<a href="./src/telnyx/resources/dir/dir.py">update</a>(dir_id, \*\*<a href="src/telnyx/types/dir_update_params.py">params</a>) -> <a href="./src/telnyx/types/dir_wrapped.py">DirWrapped</a></code>
- <code title="get /dir">client.dir.<a href="./src/telnyx/resources/dir/dir.py">list</a>(\*\*<a href="src/telnyx/types/dir_list_params.py">params</a>) -> <a href="./src/telnyx/types/dir/dir.py">SyncDefaultFlatPagination[Dir]</a></code>
- <code title="delete /dir/{dir_id}">client.dir.<a href="./src/telnyx/resources/dir/dir.py">delete</a>(dir_id) -> <a href="./src/telnyx/types/dir_delete_response.py">DirDeleteResponse</a></code>
- <code title="post /dir/{dir_id}/bpo_loa">client.dir.<a href="./src/telnyx/resources/dir/dir.py">bpo_loa</a>(dir_id, \*\*<a href="src/telnyx/types/dir_bpo_loa_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /dir/document_types">client.dir.<a href="./src/telnyx/resources/dir/dir.py">list_document_types</a>() -> <a href="./src/telnyx/types/dir_list_document_types_response.py">DirListDocumentTypesResponse</a></code>
- <code title="get /dir/{dir_id}/infringement_claims">client.dir.<a href="./src/telnyx/resources/dir/dir.py">list_infringement_claims</a>(dir_id, \*\*<a href="src/telnyx/types/dir_list_infringement_claims_params.py">params</a>) -> <a href="./src/telnyx/types/infringement_claim.py">SyncDefaultFlatPagination[InfringementClaim]</a></code>
- <code title="post /dir/{dir_id}/loa">client.dir.<a href="./src/telnyx/resources/dir/dir.py">new_loa</a>(dir_id, \*\*<a href="src/telnyx/types/dir_new_loa_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /dir/{dir_id}/bpo_authorizations">client.dir.<a href="./src/telnyx/resources/dir/dir.py">retrieve_bpo_authorizations</a>(dir_id, \*\*<a href="src/telnyx/types/dir_retrieve_bpo_authorizations_params.py">params</a>) -> <a href="./src/telnyx/types/dir_retrieve_bpo_authorizations_response.py">DirRetrieveBpoAuthorizationsResponse</a></code>
- <code title="post /dir/{dir_id}/submit">client.dir.<a href="./src/telnyx/resources/dir/dir.py">submit</a>(dir_id) -> <a href="./src/telnyx/types/dir_wrapped.py">DirWrapped</a></code>
- <code title="put /dir/{dir_id}/infringement_update">client.dir.<a href="./src/telnyx/resources/dir/dir.py">update_infringement</a>(dir_id, \*\*<a href="src/telnyx/types/dir_update_infringement_params.py">params</a>) -> <a href="./src/telnyx/types/dir_wrapped.py">DirWrapped</a></code>

## Comments

Types:

```python
from telnyx.types.dir import CommentType, DirComment, CommentCreateResponse
```

Methods:

- <code title="post /dir/{dir_id}/comments">client.dir.comments.<a href="./src/telnyx/resources/dir/comments.py">create</a>(dir_id, \*\*<a href="src/telnyx/types/dir/comment_create_params.py">params</a>) -> <a href="./src/telnyx/types/dir/comment_create_response.py">CommentCreateResponse</a></code>
- <code title="get /dir/{dir_id}/comments">client.dir.comments.<a href="./src/telnyx/resources/dir/comments.py">list</a>(dir_id, \*\*<a href="src/telnyx/types/dir/comment_list_params.py">params</a>) -> <a href="./src/telnyx/types/dir/dir_comment.py">SyncDefaultFlatPagination[DirComment]</a></code>

## PhoneNumberBatches

Types:

```python
from telnyx.types.dir import (
    DirPhoneNumberStatus,
    PhoneNumberBatch,
    PhoneNumberBatchRetrieveResponse,
)
```

Methods:

- <code title="get /dir/{dir_id}/phone_number_batches/{batch_id}">client.dir.phone_number_batches.<a href="./src/telnyx/resources/dir/phone_number_batches.py">retrieve</a>(batch_id, \*, dir_id) -> <a href="./src/telnyx/types/dir/phone_number_batch_retrieve_response.py">PhoneNumberBatchRetrieveResponse</a></code>
- <code title="get /dir/{dir_id}/phone_number_batches">client.dir.phone_number_batches.<a href="./src/telnyx/resources/dir/phone_number_batches.py">list</a>(dir_id, \*\*<a href="src/telnyx/types/dir/phone_number_batch_list_params.py">params</a>) -> <a href="./src/telnyx/types/dir/phone_number_batch.py">SyncDefaultFlatPagination[PhoneNumberBatch]</a></code>

## PhoneNumbers

Types:

```python
from telnyx.types.dir import (
    DirPhoneNumber,
    RejectionReason,
    PhoneNumberAddResponse,
    PhoneNumberRemoveResponse,
)
```

Methods:

- <code title="get /dir/{dir_id}/phone_numbers">client.dir.phone_numbers.<a href="./src/telnyx/resources/dir/phone_numbers.py">list</a>(dir_id, \*\*<a href="src/telnyx/types/dir/phone_number_list_params.py">params</a>) -> <a href="./src/telnyx/types/dir/dir_phone_number.py">SyncDefaultFlatPagination[DirPhoneNumber]</a></code>
- <code title="post /dir/{dir_id}/phone_numbers">client.dir.phone_numbers.<a href="./src/telnyx/resources/dir/phone_numbers.py">add</a>(dir_id, \*\*<a href="src/telnyx/types/dir/phone_number_add_params.py">params</a>) -> <a href="./src/telnyx/types/dir/phone_number_add_response.py">PhoneNumberAddResponse</a></code>
- <code title="delete /dir/{dir_id}/phone_numbers">client.dir.phone_numbers.<a href="./src/telnyx/resources/dir/phone_numbers.py">remove</a>(dir_id, \*\*<a href="src/telnyx/types/dir/phone_number_remove_params.py">params</a>) -> <a href="./src/telnyx/types/dir/phone_number_remove_response.py">PhoneNumberRemoveResponse</a></code>

## References

Types:

```python
from telnyx.types.dir import Reference, ReferenceInput, ReferenceList, ReferenceUpdateResponse
```

Methods:

- <code title="post /dir/{dir_id}/references">client.dir.references.<a href="./src/telnyx/resources/dir/references.py">create</a>(dir_id, \*\*<a href="src/telnyx/types/dir/reference_create_params.py">params</a>) -> <a href="./src/telnyx/types/dir/reference_list.py">ReferenceList</a></code>
- <code title="patch /dir/{dir_id}/references/{ref_type}/{slot}">client.dir.references.<a href="./src/telnyx/resources/dir/references.py">update</a>(slot, \*, dir_id, ref_type, \*\*<a href="src/telnyx/types/dir/reference_update_params.py">params</a>) -> <a href="./src/telnyx/types/dir/reference_update_response.py">ReferenceUpdateResponse</a></code>
- <code title="get /dir/{dir_id}/references">client.dir.references.<a href="./src/telnyx/resources/dir/references.py">list</a>(dir_id) -> <a href="./src/telnyx/types/dir/reference_list.py">ReferenceList</a></code>

## VerifyEmail

Types:

```python
from telnyx.types.dir import EmailVerificationStatus, EmailVerificationStatusWrapped
```

Methods:

- <code title="post /dir/{dir_id}/verify_email">client.dir.verify_email.<a href="./src/telnyx/resources/dir/verify_email.py">create</a>(dir_id) -> <a href="./src/telnyx/types/dir/email_verification_status_wrapped.py">EmailVerificationStatusWrapped</a></code>
- <code title="get /dir/{dir_id}/verify_email">client.dir.verify_email.<a href="./src/telnyx/resources/dir/verify_email.py">list</a>(dir_id) -> <a href="./src/telnyx/types/dir/email_verification_status_wrapped.py">EmailVerificationStatusWrapped</a></code>
- <code title="post /dir/{dir_id}/verify_email/confirm">client.dir.verify_email.<a href="./src/telnyx/resources/dir/verify_email.py">confirm</a>(dir_id, \*\*<a href="src/telnyx/types/dir/verify_email_confirm_params.py">params</a>) -> <a href="./src/telnyx/types/dir/email_verification_status_wrapped.py">EmailVerificationStatusWrapped</a></code>

# InfringementClaims

Types:

```python
from telnyx.types import InfringementClaim, InfringementClaimWrapped
```

Methods:

- <code title="get /infringement_claims/{claim_id}">client.infringement_claims.<a href="./src/telnyx/resources/infringement_claims.py">retrieve</a>(claim_id) -> <a href="./src/telnyx/types/infringement_claim_wrapped.py">InfringementClaimWrapped</a></code>
- <code title="post /infringement_claims/{claim_id}/contest">client.infringement_claims.<a href="./src/telnyx/resources/infringement_claims.py">contest</a>(claim_id, \*\*<a href="src/telnyx/types/infringement_claim_contest_params.py">params</a>) -> <a href="./src/telnyx/types/infringement_claim_wrapped.py">InfringementClaimWrapped</a></code>

# EmailBlocks

Types:

```python
from telnyx.types import (
    EmailBlock,
    EmailBlockResponse,
    OffsetMeta,
    EmailBlockRetrieveEventsResponse,
    EmailBlockRetrieveExportResponse,
)
```

Methods:

- <code title="post /email_blocks">client.email_blocks.<a href="./src/telnyx/resources/email_blocks/email_blocks.py">create</a>(\*\*<a href="src/telnyx/types/email_block_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_block_response.py">EmailBlockResponse</a></code>
- <code title="get /email_blocks/{id}">client.email_blocks.<a href="./src/telnyx/resources/email_blocks/email_blocks.py">retrieve</a>(id) -> <a href="./src/telnyx/types/email_block_response.py">EmailBlockResponse</a></code>
- <code title="get /email_blocks">client.email_blocks.<a href="./src/telnyx/resources/email_blocks/email_blocks.py">list</a>(\*\*<a href="src/telnyx/types/email_block_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_block.py">SyncDefaultFlatPagination[EmailBlock]</a></code>
- <code title="delete /email_blocks/{id}">client.email_blocks.<a href="./src/telnyx/resources/email_blocks/email_blocks.py">delete</a>(id) -> <a href="./src/telnyx/types/email_block_response.py">EmailBlockResponse</a></code>
- <code title="get /email_blocks/{id}/events">client.email_blocks.<a href="./src/telnyx/resources/email_blocks/email_blocks.py">retrieve_events</a>(id, \*\*<a href="src/telnyx/types/email_block_retrieve_events_params.py">params</a>) -> <a href="./src/telnyx/types/email_block_retrieve_events_response.py">SyncDefaultFlatPagination[EmailBlockRetrieveEventsResponse]</a></code>
- <code title="get /email_blocks/export">client.email_blocks.<a href="./src/telnyx/resources/email_blocks/email_blocks.py">retrieve_export</a>(\*\*<a href="src/telnyx/types/email_block_retrieve_export_params.py">params</a>) -> str</code>

## Imports

Types:

```python
from telnyx.types.email_blocks import EmailBlockImport, EmailBlockImportResponse
```

Methods:

- <code title="post /email_blocks/import">client.email_blocks.imports.<a href="./src/telnyx/resources/email_blocks/imports.py">create</a>(\*\*<a href="src/telnyx/types/email_blocks/import_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_blocks/email_block_import_response.py">EmailBlockImportResponse</a></code>
- <code title="get /email_blocks/import/{id}">client.email_blocks.imports.<a href="./src/telnyx/resources/email_blocks/imports.py">retrieve</a>(id) -> <a href="./src/telnyx/types/email_blocks/email_block_import_response.py">EmailBlockImportResponse</a></code>

# EmailDomains

Types:

```python
from telnyx.types import (
    DNSRecord,
    DomainsTrackingSettings,
    EmailDmarcPolicy,
    EmailDomain,
    EmailDomainResponse,
    EmailDomainStatus,
    EmailDomainType,
    EmailDomainVerification,
    EmailDomainRetrieveDNSRecordsResponse,
    EmailDomainRetrieveHealthResponse,
)
```

Methods:

- <code title="post /email_domains">client.email_domains.<a href="./src/telnyx/resources/email_domains/email_domains.py">create</a>(\*\*<a href="src/telnyx/types/email_domain_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_domain_response.py">EmailDomainResponse</a></code>
- <code title="get /email_domains/{id}">client.email_domains.<a href="./src/telnyx/resources/email_domains/email_domains.py">retrieve</a>(id) -> <a href="./src/telnyx/types/email_domain_response.py">EmailDomainResponse</a></code>
- <code title="patch /email_domains/{id}">client.email_domains.<a href="./src/telnyx/resources/email_domains/email_domains.py">update</a>(id, \*\*<a href="src/telnyx/types/email_domain_update_params.py">params</a>) -> <a href="./src/telnyx/types/email_domain_response.py">EmailDomainResponse</a></code>
- <code title="get /email_domains">client.email_domains.<a href="./src/telnyx/resources/email_domains/email_domains.py">list</a>(\*\*<a href="src/telnyx/types/email_domain_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_domain.py">SyncDefaultFlatPagination[EmailDomain]</a></code>
- <code title="delete /email_domains/{id}">client.email_domains.<a href="./src/telnyx/resources/email_domains/email_domains.py">delete</a>(id, \*\*<a href="src/telnyx/types/email_domain_delete_params.py">params</a>) -> <a href="./src/telnyx/types/email_domain_response.py">EmailDomainResponse</a></code>
- <code title="get /email_domains/{domain_id}/dns_records">client.email_domains.<a href="./src/telnyx/resources/email_domains/email_domains.py">retrieve_dns_records</a>(domain_id) -> <a href="./src/telnyx/types/email_domain_retrieve_dns_records_response.py">EmailDomainRetrieveDNSRecordsResponse</a></code>
- <code title="get /email_domains/{id}/health">client.email_domains.<a href="./src/telnyx/resources/email_domains/email_domains.py">retrieve_health</a>(id) -> <a href="./src/telnyx/types/email_domain_retrieve_health_response.py">EmailDomainRetrieveHealthResponse</a></code>
- <code title="post /email_domains/{domain_id}/verify">client.email_domains.<a href="./src/telnyx/resources/email_domains/email_domains.py">verify</a>(domain_id) -> <a href="./src/telnyx/types/email_domain_response.py">EmailDomainResponse</a></code>

## Webhooks

Types:

```python
from telnyx.types.email_domains import (
    EmailWebhook,
    EmailWebhookEvent,
    EmailWebhookResponse,
    OffsetPaginationMeta,
)
```

Methods:

- <code title="post /email_domains/{domain_id}/webhooks">client.email_domains.webhooks.<a href="./src/telnyx/resources/email_domains/webhooks.py">create</a>(domain_id, \*\*<a href="src/telnyx/types/email_domains/webhook_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_domains/email_webhook_response.py">EmailWebhookResponse</a></code>
- <code title="get /email_domains/{domain_id}/webhooks/{id}">client.email_domains.webhooks.<a href="./src/telnyx/resources/email_domains/webhooks.py">retrieve</a>(id, \*, domain_id) -> <a href="./src/telnyx/types/email_domains/email_webhook_response.py">EmailWebhookResponse</a></code>
- <code title="patch /email_domains/{domain_id}/webhooks/{id}">client.email_domains.webhooks.<a href="./src/telnyx/resources/email_domains/webhooks.py">update</a>(id, \*, domain_id, \*\*<a href="src/telnyx/types/email_domains/webhook_update_params.py">params</a>) -> <a href="./src/telnyx/types/email_domains/email_webhook_response.py">EmailWebhookResponse</a></code>
- <code title="get /email_domains/{domain_id}/webhooks">client.email_domains.webhooks.<a href="./src/telnyx/resources/email_domains/webhooks.py">list</a>(domain_id, \*\*<a href="src/telnyx/types/email_domains/webhook_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_domains/email_webhook.py">SyncDefaultFlatPagination[EmailWebhook]</a></code>
- <code title="delete /email_domains/{domain_id}/webhooks/{id}">client.email_domains.webhooks.<a href="./src/telnyx/resources/email_domains/webhooks.py">delete</a>(id, \*, domain_id) -> <a href="./src/telnyx/types/email_domains/email_webhook_response.py">EmailWebhookResponse</a></code>

# EmailEvents

Types:

```python
from telnyx.types import (
    EmailEventType,
    EmailWebhookRecipient,
    TimeRange,
    EmailEventListResponse,
    EmailEventRetrieveStatsResponse,
)
```

Methods:

- <code title="get /email_events">client.email_events.<a href="./src/telnyx/resources/email_events.py">list</a>(\*\*<a href="src/telnyx/types/email_event_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_event_list_response.py">SyncEmailEventsCursorPagination[EmailEventListResponse]</a></code>
- <code title="get /email_events/stats">client.email_events.<a href="./src/telnyx/resources/email_events.py">retrieve_stats</a>(\*\*<a href="src/telnyx/types/email_event_retrieve_stats_params.py">params</a>) -> <a href="./src/telnyx/types/email_event_retrieve_stats_response.py">EmailEventRetrieveStatsResponse</a></code>

# EmailInboxes

Types:

```python
from telnyx.types import EmailInbox, EmailInboxResponse
```

Methods:

- <code title="post /email_inboxes">client.email_inboxes.<a href="./src/telnyx/resources/email_inboxes/email_inboxes.py">create</a>(\*\*<a href="src/telnyx/types/email_inbox_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_inbox_response.py">EmailInboxResponse</a></code>
- <code title="get /email_inboxes/{id}">client.email_inboxes.<a href="./src/telnyx/resources/email_inboxes/email_inboxes.py">retrieve</a>(id) -> <a href="./src/telnyx/types/email_inbox_response.py">EmailInboxResponse</a></code>
- <code title="get /email_inboxes">client.email_inboxes.<a href="./src/telnyx/resources/email_inboxes/email_inboxes.py">list</a>(\*\*<a href="src/telnyx/types/email_inbox_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_inbox.py">SyncEmailCursorPagination[EmailInbox]</a></code>
- <code title="delete /email_inboxes/{id}">client.email_inboxes.<a href="./src/telnyx/resources/email_inboxes/email_inboxes.py">delete</a>(id) -> None</code>

## Drafts

Types:

```python
from telnyx.types.email_inboxes import (
    EmailAddress,
    EmailDraft,
    EmailDraftRequest,
    EmailDraftResponse,
    EmailMessage,
    EmailMessageResponse,
)
```

Methods:

- <code title="post /email_inboxes/{inbox_id}/drafts">client.email_inboxes.drafts.<a href="./src/telnyx/resources/email_inboxes/drafts.py">create</a>(inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/draft_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_draft_response.py">EmailDraftResponse</a></code>
- <code title="get /email_inboxes/{inbox_id}/drafts/{draft_id}">client.email_inboxes.drafts.<a href="./src/telnyx/resources/email_inboxes/drafts.py">retrieve</a>(draft_id, \*, inbox_id) -> <a href="./src/telnyx/types/email_inboxes/email_draft_response.py">EmailDraftResponse</a></code>
- <code title="put /email_inboxes/{inbox_id}/drafts/{draft_id}">client.email_inboxes.drafts.<a href="./src/telnyx/resources/email_inboxes/drafts.py">update</a>(draft_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/draft_update_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_draft_response.py">EmailDraftResponse</a></code>
- <code title="get /email_inboxes/{inbox_id}/drafts">client.email_inboxes.drafts.<a href="./src/telnyx/resources/email_inboxes/drafts.py">list</a>(inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/draft_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_draft.py">SyncEmailBracketCursorPagination[EmailDraft]</a></code>
- <code title="delete /email_inboxes/{inbox_id}/drafts/{draft_id}">client.email_inboxes.drafts.<a href="./src/telnyx/resources/email_inboxes/drafts.py">delete</a>(draft_id, \*, inbox_id) -> None</code>
- <code title="patch /email_inboxes/{inbox_id}/drafts/{draft_id}">client.email_inboxes.drafts.<a href="./src/telnyx/resources/email_inboxes/drafts.py">patch</a>(draft_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/draft_patch_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_draft_response.py">EmailDraftResponse</a></code>
- <code title="post /email_inboxes/{inbox_id}/drafts/{draft_id}/send">client.email_inboxes.drafts.<a href="./src/telnyx/resources/email_inboxes/drafts.py">send</a>(draft_id, \*, inbox_id) -> <a href="./src/telnyx/types/email_inboxes/email_message_response.py">EmailMessageResponse</a></code>

## Filters

Types:

```python
from telnyx.types.email_inboxes import (
    InboxFilters,
    MutateInboxFiltersRequest,
    FilterListResponse,
    FilterAddResponse,
    FilterDeleteAllResponse,
    FilterReplaceResponse,
)
```

Methods:

- <code title="get /email_inboxes/{inbox_id}/filters">client.email_inboxes.filters.<a href="./src/telnyx/resources/email_inboxes/filters.py">list</a>(inbox_id) -> <a href="./src/telnyx/types/email_inboxes/filter_list_response.py">FilterListResponse</a></code>
- <code title="post /email_inboxes/{inbox_id}/filters">client.email_inboxes.filters.<a href="./src/telnyx/resources/email_inboxes/filters.py">add</a>(inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/filter_add_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/filter_add_response.py">FilterAddResponse</a></code>
- <code title="delete /email_inboxes/{inbox_id}/filters">client.email_inboxes.filters.<a href="./src/telnyx/resources/email_inboxes/filters.py">delete_all</a>(inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/filter_delete_all_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/filter_delete_all_response.py">FilterDeleteAllResponse</a></code>
- <code title="put /email_inboxes/{inbox_id}/filters">client.email_inboxes.filters.<a href="./src/telnyx/resources/email_inboxes/filters.py">replace</a>(inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/filter_replace_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/filter_replace_response.py">FilterReplaceResponse</a></code>

## Messages

Types:

```python
from telnyx.types.email_inboxes import MessageUpdateResponse
```

Methods:

- <code title="patch /email_inboxes/{inbox_id}/messages/{message_id}">client.email_inboxes.messages.<a href="./src/telnyx/resources/email_inboxes/messages/messages.py">update</a>(message_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/message_update_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/message_update_response.py">MessageUpdateResponse</a></code>
- <code title="get /email_inboxes/{inbox_id}/messages">client.email_inboxes.messages.<a href="./src/telnyx/resources/email_inboxes/messages/messages.py">list</a>(inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/message_list_params.py">params</a>) -> <a href="./src/telnyx/types/inbound_message.py">SyncEmailBracketCursorPagination[InboundMessage]</a></code>
- <code title="post /email_inboxes/{inbox_id}/messages/{message_id}/drafts">client.email_inboxes.messages.<a href="./src/telnyx/resources/email_inboxes/messages/messages.py">drafts</a>(message_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/message_drafts_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_draft_response.py">EmailDraftResponse</a></code>

### Actions

Types:

```python
from telnyx.types.email_inboxes.messages import (
    InboxActionEmailAddressInput,
    InboxActionRecipientInput,
    ReplyEmailInboxMessageRequest,
)
```

Methods:

- <code title="post /email_inboxes/{inbox_id}/messages/{message_id}/actions/forward">client.email_inboxes.messages.actions.<a href="./src/telnyx/resources/email_inboxes/messages/actions.py">forward</a>(message_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/messages/action_forward_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_message_response.py">EmailMessageResponse</a></code>
- <code title="post /email_inboxes/{inbox_id}/messages/{message_id}/actions/reply">client.email_inboxes.messages.actions.<a href="./src/telnyx/resources/email_inboxes/messages/actions.py">reply</a>(message_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/messages/action_reply_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_message_response.py">EmailMessageResponse</a></code>
- <code title="post /email_inboxes/{inbox_id}/messages/{message_id}/actions/reply_all">client.email_inboxes.messages.actions.<a href="./src/telnyx/resources/email_inboxes/messages/actions.py">reply_all</a>(message_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/messages/action_reply_all_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_message_response.py">EmailMessageResponse</a></code>

### Labels

Types:

```python
from telnyx.types.email_inboxes.messages import (
    LabelMutationRequest,
    LabelCreateResponse,
    LabelDeleteAllResponse,
)
```

Methods:

- <code title="post /email_inboxes/{inbox_id}/messages/{message_id}/labels">client.email_inboxes.messages.labels.<a href="./src/telnyx/resources/email_inboxes/messages/labels.py">create</a>(message_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/messages/label_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/messages/label_create_response.py">LabelCreateResponse</a></code>
- <code title="delete /email_inboxes/{inbox_id}/messages/{message_id}/labels">client.email_inboxes.messages.labels.<a href="./src/telnyx/resources/email_inboxes/messages/labels.py">delete_all</a>(message_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/messages/label_delete_all_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/messages/label_delete_all_response.py">LabelDeleteAllResponse</a></code>

## Threads

Types:

```python
from telnyx.types.email_inboxes import (
    EmailPaginationMeta,
    InboundEmailAddress,
    InboundThread,
    InboundThreadDetail,
    InboundThreadListResponse,
    ThreadMessage,
    ThreadRetrieveResponse,
)
```

Methods:

- <code title="get /email_inboxes/{inbox_id}/threads/{thread_id}">client.email_inboxes.threads.<a href="./src/telnyx/resources/email_inboxes/threads/threads.py">retrieve</a>(thread_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/thread_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/thread_retrieve_response.py">ThreadRetrieveResponse</a></code>
- <code title="get /email_inboxes/{inbox_id}/threads">client.email_inboxes.threads.<a href="./src/telnyx/resources/email_inboxes/threads/threads.py">list</a>(inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/thread_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/inbound_thread.py">SyncEmailBracketCursorPagination[InboundThread]</a></code>

### Labels

Types:

```python
from telnyx.types.email_inboxes.threads import LabelCreateResponse, LabelDeleteAllResponse
```

Methods:

- <code title="post /email_inboxes/{inbox_id}/threads/{thread_id}/labels">client.email_inboxes.threads.labels.<a href="./src/telnyx/resources/email_inboxes/threads/labels.py">create</a>(thread_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/threads/label_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/threads/label_create_response.py">LabelCreateResponse</a></code>
- <code title="delete /email_inboxes/{inbox_id}/threads/{thread_id}/labels">client.email_inboxes.threads.labels.<a href="./src/telnyx/resources/email_inboxes/threads/labels.py">delete_all</a>(thread_id, \*, inbox_id, \*\*<a href="src/telnyx/types/email_inboxes/threads/label_delete_all_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/threads/label_delete_all_response.py">LabelDeleteAllResponse</a></code>

# EmailMessages

Types:

```python
from telnyx.types import (
    AttachmentRequest,
    EmailAddressInput,
    EmailMessageDetailResponse,
    MessageEvent,
    SuppressedRecipient,
    TrackingSettings,
    EmailMessageBatchResponse,
)
```

Methods:

- <code title="post /email_messages">client.email_messages.<a href="./src/telnyx/resources/email_messages/email_messages.py">create</a>(\*\*<a href="src/telnyx/types/email_message_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_message_response.py">EmailMessageResponse</a></code>
- <code title="get /email_messages/{id}">client.email_messages.<a href="./src/telnyx/resources/email_messages/email_messages.py">retrieve</a>(id) -> <a href="./src/telnyx/types/email_message_detail_response.py">EmailMessageDetailResponse</a></code>
- <code title="get /email_messages">client.email_messages.<a href="./src/telnyx/resources/email_messages/email_messages.py">list</a>(\*\*<a href="src/telnyx/types/email_message_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/email_message.py">SyncEmailCursorPagination[EmailMessage]</a></code>
- <code title="delete /email_messages/{id}">client.email_messages.<a href="./src/telnyx/resources/email_messages/email_messages.py">delete</a>(id) -> None</code>
- <code title="post /email_messages/batch">client.email_messages.<a href="./src/telnyx/resources/email_messages/email_messages.py">batch</a>(\*\*<a href="src/telnyx/types/email_message_batch_params.py">params</a>) -> <a href="./src/telnyx/types/email_message_batch_response.py">EmailMessageBatchResponse</a></code>
- <code title="delete /email_messages">client.email_messages.<a href="./src/telnyx/resources/email_messages/email_messages.py">delete_all</a>(\*\*<a href="src/telnyx/types/email_message_delete_all_params.py">params</a>) -> None</code>
- <code title="delete /email_messages/{email_id}/schedule">client.email_messages.<a href="./src/telnyx/resources/email_messages/email_messages.py">delete_schedule</a>(email_id) -> <a href="./src/telnyx/types/email_inboxes/email_message_response.py">EmailMessageResponse</a></code>
- <code title="get /email_messages/{email_id}/events">client.email_messages.<a href="./src/telnyx/resources/email_messages/email_messages.py">retrieve_events</a>(email_id, \*\*<a href="src/telnyx/types/email_message_retrieve_events_params.py">params</a>) -> <a href="./src/telnyx/types/message_event.py">SyncEmailCursorPagination[MessageEvent]</a></code>
- <code title="patch /email_messages/{email_id}/schedule">client.email_messages.<a href="./src/telnyx/resources/email_messages/email_messages.py">update_schedule</a>(email_id, \*\*<a href="src/telnyx/types/email_message_update_schedule_params.py">params</a>) -> <a href="./src/telnyx/types/email_message_detail_response.py">EmailMessageDetailResponse</a></code>

## Recipients

Types:

```python
from telnyx.types.email_messages import EmailRecipient, RecipientRetrieveResponse
```

Methods:

- <code title="get /email_messages/{email_id}/recipients/{recipient_id}">client.email_messages.recipients.<a href="./src/telnyx/resources/email_messages/recipients.py">retrieve</a>(recipient_id, \*, email_id) -> <a href="./src/telnyx/types/email_messages/recipient_retrieve_response.py">RecipientRetrieveResponse</a></code>
- <code title="get /email_messages/{email_id}/recipients">client.email_messages.recipients.<a href="./src/telnyx/resources/email_messages/recipients.py">list</a>(email_id, \*\*<a href="src/telnyx/types/email_messages/recipient_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_messages/email_recipient.py">SyncEmailCursorPagination[EmailRecipient]</a></code>

# EmailTemplates

Types:

```python
from telnyx.types import (
    EmailTemplate,
    EmailTemplateCommon,
    EmailTemplateResponse,
    UpdateEmailTemplateRequest,
    VariableSchemaEntry,
    EmailTemplateRenderResponse,
)
```

Methods:

- <code title="post /email_templates">client.email_templates.<a href="./src/telnyx/resources/email_templates.py">create</a>(\*\*<a href="src/telnyx/types/email_template_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_template_response.py">EmailTemplateResponse</a></code>
- <code title="get /email_templates/{id}">client.email_templates.<a href="./src/telnyx/resources/email_templates.py">retrieve</a>(id) -> <a href="./src/telnyx/types/email_template_response.py">EmailTemplateResponse</a></code>
- <code title="patch /email_templates/{id}">client.email_templates.<a href="./src/telnyx/resources/email_templates.py">update</a>(id, \*\*<a href="src/telnyx/types/email_template_update_params.py">params</a>) -> <a href="./src/telnyx/types/email_template_response.py">EmailTemplateResponse</a></code>
- <code title="get /email_templates">client.email_templates.<a href="./src/telnyx/resources/email_templates.py">list</a>(\*\*<a href="src/telnyx/types/email_template_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_template.py">SyncEmailCursorPagination[EmailTemplate]</a></code>
- <code title="delete /email_templates/{id}">client.email_templates.<a href="./src/telnyx/resources/email_templates.py">delete</a>(id) -> None</code>
- <code title="post /email_templates/{id}/render">client.email_templates.<a href="./src/telnyx/resources/email_templates.py">render</a>(id, \*\*<a href="src/telnyx/types/email_template_render_params.py">params</a>) -> <a href="./src/telnyx/types/email_template_render_response.py">EmailTemplateRenderResponse</a></code>
- <code title="put /email_templates/{id}">client.email_templates.<a href="./src/telnyx/resources/email_templates.py">replace</a>(id, \*\*<a href="src/telnyx/types/email_template_replace_params.py">params</a>) -> <a href="./src/telnyx/types/email_template_response.py">EmailTemplateResponse</a></code>

# EmailThreads

Types:

```python
from telnyx.types import EmailThreadRetrieveResponse
```

Methods:

- <code title="get /email_threads/{thread_id}">client.email_threads.<a href="./src/telnyx/resources/email_threads.py">retrieve</a>(thread_id, \*\*<a href="src/telnyx/types/email_thread_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/email_thread_retrieve_response.py">EmailThreadRetrieveResponse</a></code>
- <code title="get /email_threads">client.email_threads.<a href="./src/telnyx/resources/email_threads.py">list</a>(\*\*<a href="src/telnyx/types/email_thread_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_inboxes/inbound_thread.py">SyncEmailBracketCursorPagination[InboundThread]</a></code>

# EmailUnsubscribeGroups

Types:

```python
from telnyx.types import GroupListMeta, UnsubscribeGroup, UnsubscribeGroupResponse
```

Methods:

- <code title="post /email_unsubscribe_groups">client.email_unsubscribe_groups.<a href="./src/telnyx/resources/email_unsubscribe_groups/email_unsubscribe_groups.py">create</a>(\*\*<a href="src/telnyx/types/email_unsubscribe_group_create_params.py">params</a>) -> <a href="./src/telnyx/types/unsubscribe_group_response.py">UnsubscribeGroupResponse</a></code>
- <code title="get /email_unsubscribe_groups/{id}">client.email_unsubscribe_groups.<a href="./src/telnyx/resources/email_unsubscribe_groups/email_unsubscribe_groups.py">retrieve</a>(id) -> <a href="./src/telnyx/types/unsubscribe_group_response.py">UnsubscribeGroupResponse</a></code>
- <code title="patch /email_unsubscribe_groups/{id}">client.email_unsubscribe_groups.<a href="./src/telnyx/resources/email_unsubscribe_groups/email_unsubscribe_groups.py">update</a>(id, \*\*<a href="src/telnyx/types/email_unsubscribe_group_update_params.py">params</a>) -> <a href="./src/telnyx/types/unsubscribe_group_response.py">UnsubscribeGroupResponse</a></code>
- <code title="get /email_unsubscribe_groups">client.email_unsubscribe_groups.<a href="./src/telnyx/resources/email_unsubscribe_groups/email_unsubscribe_groups.py">list</a>(\*\*<a href="src/telnyx/types/email_unsubscribe_group_list_params.py">params</a>) -> <a href="./src/telnyx/types/unsubscribe_group.py">SyncDefaultFlatPagination[UnsubscribeGroup]</a></code>
- <code title="delete /email_unsubscribe_groups/{id}">client.email_unsubscribe_groups.<a href="./src/telnyx/resources/email_unsubscribe_groups/email_unsubscribe_groups.py">delete</a>(id, \*\*<a href="src/telnyx/types/email_unsubscribe_group_delete_params.py">params</a>) -> None</code>

## Suppressions

Methods:

- <code title="post /email_unsubscribe_groups/{id}/suppressions">client.email_unsubscribe_groups.suppressions.<a href="./src/telnyx/resources/email_unsubscribe_groups/suppressions.py">create</a>(id, \*\*<a href="src/telnyx/types/email_unsubscribe_groups/suppression_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_block_response.py">EmailBlockResponse</a></code>
- <code title="get /email_unsubscribe_groups/{id}/suppressions">client.email_unsubscribe_groups.suppressions.<a href="./src/telnyx/resources/email_unsubscribe_groups/suppressions.py">list</a>(id, \*\*<a href="src/telnyx/types/email_unsubscribe_groups/suppression_list_params.py">params</a>) -> <a href="./src/telnyx/types/email_block.py">SyncDefaultFlatPagination[EmailBlock]</a></code>
- <code title="delete /email_unsubscribe_groups/{id}/suppressions/{email}">client.email_unsubscribe_groups.suppressions.<a href="./src/telnyx/resources/email_unsubscribe_groups/suppressions.py">delete</a>(email, \*, id) -> None</code>

# EmailValidations

Types:

```python
from telnyx.types import EmailValidationCheck, EmailValidationChecks, EmailValidationCreateResponse
```

Methods:

- <code title="post /email_validations">client.email_validations.<a href="./src/telnyx/resources/email_validations/email_validations.py">create</a>(\*\*<a href="src/telnyx/types/email_validation_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_validation_create_response.py">EmailValidationCreateResponse</a></code>

## Batch

Types:

```python
from telnyx.types.email_validations import (
    EmailValidationBatchStatus,
    BatchCreateResponse,
    BatchRetrieveResponse,
)
```

Methods:

- <code title="post /email_validations/batch">client.email_validations.batch.<a href="./src/telnyx/resources/email_validations/batch.py">create</a>(\*\*<a href="src/telnyx/types/email_validations/batch_create_params.py">params</a>) -> <a href="./src/telnyx/types/email_validations/batch_create_response.py">BatchCreateResponse</a></code>
- <code title="get /email_validations/batch/{id}">client.email_validations.batch.<a href="./src/telnyx/resources/email_validations/batch.py">retrieve</a>(id) -> <a href="./src/telnyx/types/email_validations/batch_retrieve_response.py">BatchRetrieveResponse</a></code>

# Pricing

## Products

Types:

```python
from telnyx.types.pricing import (
    PricingPaginationMeta,
    PricingTier,
    ProductRetrieveResponse,
    ProductListResponse,
)
```

Methods:

- <code title="get /pricing/products/{slug}">client.pricing.products.<a href="./src/telnyx/resources/pricing/products.py">retrieve</a>(slug, \*\*<a href="src/telnyx/types/pricing/product_retrieve_params.py">params</a>) -> <a href="./src/telnyx/types/pricing/product_retrieve_response.py">SyncDefaultFlatPagination[ProductRetrieveResponse]</a></code>
- <code title="get /pricing/products">client.pricing.products.<a href="./src/telnyx/resources/pricing/products.py">list</a>(\*\*<a href="src/telnyx/types/pricing/product_list_params.py">params</a>) -> <a href="./src/telnyx/types/pricing/product_list_response.py">SyncDefaultFlatPagination[ProductListResponse]</a></code>

# WebSearch

Types:

```python
from telnyx.types import WebSearchResult, WebSearchCreateResponse, WebSearchContentsResponse
```

Methods:

- <code title="post /web_search">client.web_search.<a href="./src/telnyx/resources/web_search/web_search.py">create</a>(\*\*<a href="src/telnyx/types/web_search_create_params.py">params</a>) -> <a href="./src/telnyx/types/web_search_create_response.py">WebSearchCreateResponse</a></code>
- <code title="post /web_search/contents">client.web_search.<a href="./src/telnyx/resources/web_search/web_search.py">contents</a>(\*\*<a href="src/telnyx/types/web_search_contents_params.py">params</a>) -> <a href="./src/telnyx/types/web_search_contents_response.py">WebSearchContentsResponse</a></code>

## Research

Types:

```python
from telnyx.types.web_search import (
    ResearchCitation,
    ResearchCreateResponse,
    ResearchRetrieveResponse,
)
```

Methods:

- <code title="post /web_search/research">client.web_search.research.<a href="./src/telnyx/resources/web_search/research.py">create</a>(\*\*<a href="src/telnyx/types/web_search/research_create_params.py">params</a>) -> <a href="./src/telnyx/types/web_search/research_create_response.py">ResearchCreateResponse</a></code>
- <code title="get /web_search/research/{task_id}">client.web_search.research.<a href="./src/telnyx/resources/web_search/research.py">retrieve</a>(task_id) -> <a href="./src/telnyx/types/web_search/research_retrieve_response.py">ResearchRetrieveResponse</a></code>

# MeetingSessions

Types:

```python
from telnyx.types import (
    MeetingSession,
    MeetingSessionLeavePolicy,
    MeetingSessionRecordingDestination,
    MeetingSessionRecordingExport,
    MeetingSessionResponse,
    MeetingSessionListResponse,
    MeetingSessionDeleteRecordingMediaResponse,
    MeetingSessionDeleteTranscriptResponse,
    MeetingSessionRetrieveEventsResponse,
    MeetingSessionRetrieveMeetingResponse,
    MeetingSessionRetrieveRecordingsResponse,
    MeetingSessionRetrieveTranscriptResponse,
)
```

Methods:

- <code title="post /meeting_sessions">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">create</a>(\*\*<a href="src/telnyx/types/meeting_session_create_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_session_response.py">MeetingSessionResponse</a></code>
- <code title="get /meeting_sessions/{id}">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">retrieve</a>(id) -> <a href="./src/telnyx/types/meeting_session_response.py">MeetingSessionResponse</a></code>
- <code title="patch /meeting_sessions/{id}">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">update</a>(id, \*\*<a href="src/telnyx/types/meeting_session_update_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_session_response.py">MeetingSessionResponse</a></code>
- <code title="get /meeting_sessions">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">list</a>(\*\*<a href="src/telnyx/types/meeting_session_list_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_session_list_response.py">MeetingSessionListResponse</a></code>
- <code title="delete /meeting_sessions/{id}">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">delete</a>(id) -> <a href="./src/telnyx/types/meeting_session_response.py">MeetingSessionResponse</a></code>
- <code title="delete /meeting_sessions/{id}/recording_media">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">delete_recording_media</a>(id) -> <a href="./src/telnyx/types/meeting_session_delete_recording_media_response.py">MeetingSessionDeleteRecordingMediaResponse</a></code>
- <code title="delete /meeting_sessions/{id}/transcript">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">delete_transcript</a>(id) -> <a href="./src/telnyx/types/meeting_session_delete_transcript_response.py">MeetingSessionDeleteTranscriptResponse</a></code>
- <code title="get /meeting_sessions/{id}/events">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">retrieve_events</a>(id, \*\*<a href="src/telnyx/types/meeting_session_retrieve_events_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_session_retrieve_events_response.py">MeetingSessionRetrieveEventsResponse</a></code>
- <code title="get /meeting_sessions/{id}/meeting">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">retrieve_meeting</a>(id) -> <a href="./src/telnyx/types/meeting_session_retrieve_meeting_response.py">MeetingSessionRetrieveMeetingResponse</a></code>
- <code title="get /meeting_sessions/{id}/recordings">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">retrieve_recordings</a>(id) -> <a href="./src/telnyx/types/meeting_session_retrieve_recordings_response.py">MeetingSessionRetrieveRecordingsResponse</a></code>
- <code title="get /meeting_sessions/{id}/transcript">client.meeting_sessions.<a href="./src/telnyx/resources/meeting_sessions/meeting_sessions.py">retrieve_transcript</a>(id, \*\*<a href="src/telnyx/types/meeting_session_retrieve_transcript_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_session_retrieve_transcript_response.py">MeetingSessionRetrieveTranscriptResponse</a></code>

## Actions

Types:

```python
from telnyx.types.meeting_sessions import ActionAcceptedResponse
```

Methods:

- <code title="post /meeting_sessions/{id}/actions/send_chat">client.meeting_sessions.actions.<a href="./src/telnyx/resources/meeting_sessions/actions.py">send_chat</a>(id, \*\*<a href="src/telnyx/types/meeting_sessions/action_send_chat_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_sessions/action_accepted_response.py">ActionAcceptedResponse</a></code>
- <code title="post /meeting_sessions/{id}/actions/speak">client.meeting_sessions.actions.<a href="./src/telnyx/resources/meeting_sessions/actions.py">speak</a>(id, \*\*<a href="src/telnyx/types/meeting_sessions/action_speak_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_sessions/action_accepted_response.py">ActionAcceptedResponse</a></code>
- <code title="post /meeting_sessions/{id}/actions/stop_speaking">client.meeting_sessions.actions.<a href="./src/telnyx/resources/meeting_sessions/actions.py">stop_speaking</a>(id) -> <a href="./src/telnyx/types/meeting_sessions/action_accepted_response.py">ActionAcceptedResponse</a></code>

## Artifacts

Types:

```python
from telnyx.types.meeting_sessions import (
    MeetingSessionArtifact,
    MeetingSessionArtifactResponse,
    ArtifactListResponse,
)
```

Methods:

- <code title="post /meeting_sessions/{id}/artifacts">client.meeting_sessions.artifacts.<a href="./src/telnyx/resources/meeting_sessions/artifacts.py">create</a>(id, \*\*<a href="src/telnyx/types/meeting_sessions/artifact_create_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_sessions/meeting_session_artifact_response.py">MeetingSessionArtifactResponse</a></code>
- <code title="get /meeting_sessions/{id}/artifacts/{artifact_id}">client.meeting_sessions.artifacts.<a href="./src/telnyx/resources/meeting_sessions/artifacts.py">retrieve</a>(artifact_id, \*, id) -> <a href="./src/telnyx/types/meeting_sessions/meeting_session_artifact_response.py">MeetingSessionArtifactResponse</a></code>
- <code title="get /meeting_sessions/{id}/artifacts">client.meeting_sessions.artifacts.<a href="./src/telnyx/resources/meeting_sessions/artifacts.py">list</a>(id) -> <a href="./src/telnyx/types/meeting_sessions/artifact_list_response.py">ArtifactListResponse</a></code>

# ExternalRequirements

## SubNumberOrders

Types:

```python
from telnyx.types.external_requirements import (
    SubNumberOrderRetrieveResponse,
    SubNumberOrderUpdateResponse,
)
```

Methods:

- <code title="get /external_requirements/{regulatory_requirement_id}/sub_number_orders/{sub_number_order_id}">client.external_requirements.sub_number_orders.<a href="./src/telnyx/resources/external_requirements/sub_number_orders.py">retrieve</a>(sub_number_order_id, \*, regulatory_requirement_id) -> <a href="./src/telnyx/types/external_requirements/sub_number_order_retrieve_response.py">SubNumberOrderRetrieveResponse</a></code>
- <code title="post /external_requirements/{regulatory_requirement_id}/sub_number_orders/{sub_number_order_id}">client.external_requirements.sub_number_orders.<a href="./src/telnyx/resources/external_requirements/sub_number_orders.py">update</a>(sub_number_order_id, \*, regulatory_requirement_id, \*\*<a href="src/telnyx/types/external_requirements/sub_number_order_update_params.py">params</a>) -> <a href="./src/telnyx/types/external_requirements/sub_number_order_update_response.py">SubNumberOrderUpdateResponse</a></code>

# Compute

Types:

```python
from telnyx.types import ComputeRetrieveResponse
```

Methods:

- <code title="get /compute/actors/{id}">client.compute.<a href="./src/telnyx/resources/compute/compute.py">retrieve</a>(id) -> <a href="./src/telnyx/types/compute_retrieve_response.py">ComputeRetrieveResponse</a></code>

## Funcs

Types:

```python
from telnyx.types.compute import (
    FunctionsObservabilityPaginationMeta,
    LogsMeta,
    FuncListResponse,
    FuncRetrieveLogsResponse,
    FuncRetrieveMetricAggregatesResponse,
    FuncRetrieveRevisionsResponse,
    FuncRetrieveShipInspectionResponse,
)
```

Methods:

- <code title="get /compute/funcs">client.compute.funcs.<a href="./src/telnyx/resources/compute/funcs/funcs.py">list</a>(\*\*<a href="src/telnyx/types/compute/func_list_params.py">params</a>) -> <a href="./src/telnyx/types/compute/func_list_response.py">SyncDefaultFlatPagination[FuncListResponse]</a></code>
- <code title="get /compute/funcs/{id}/logs">client.compute.funcs.<a href="./src/telnyx/resources/compute/funcs/funcs.py">retrieve_logs</a>(id, \*\*<a href="src/telnyx/types/compute/func_retrieve_logs_params.py">params</a>) -> <a href="./src/telnyx/types/compute/func_retrieve_logs_response.py">FuncRetrieveLogsResponse</a></code>
- <code title="get /compute/funcs/{id}/metric_aggregates">client.compute.funcs.<a href="./src/telnyx/resources/compute/funcs/funcs.py">retrieve_metric_aggregates</a>(id, \*\*<a href="src/telnyx/types/compute/func_retrieve_metric_aggregates_params.py">params</a>) -> <a href="./src/telnyx/types/compute/func_retrieve_metric_aggregates_response.py">FuncRetrieveMetricAggregatesResponse</a></code>
- <code title="get /compute/funcs/{id}/revisions">client.compute.funcs.<a href="./src/telnyx/resources/compute/funcs/funcs.py">retrieve_revisions</a>(id, \*\*<a href="src/telnyx/types/compute/func_retrieve_revisions_params.py">params</a>) -> <a href="./src/telnyx/types/compute/func_retrieve_revisions_response.py">FuncRetrieveRevisionsResponse</a></code>
- <code title="get /compute/funcs/{id}/ship_inspection">client.compute.funcs.<a href="./src/telnyx/resources/compute/funcs/funcs.py">retrieve_ship_inspection</a>(id) -> <a href="./src/telnyx/types/compute/func_retrieve_ship_inspection_response.py">FuncRetrieveShipInspectionResponse</a></code>

### Export

Types:

```python
from telnyx.types.compute.funcs import FuncLogExportConfig, FuncLogExportConfigResponse
```

Methods:

- <code title="put /compute/funcs/{id}/logs/export">client.compute.funcs.export.<a href="./src/telnyx/resources/compute/funcs/export.py">create</a>(id, \*\*<a href="src/telnyx/types/compute/funcs/export_create_params.py">params</a>) -> <a href="./src/telnyx/types/compute/funcs/func_log_export_config_response.py">FuncLogExportConfigResponse</a></code>
- <code title="get /compute/funcs/{id}/logs/export">client.compute.funcs.export.<a href="./src/telnyx/resources/compute/funcs/export.py">list</a>(id) -> <a href="./src/telnyx/types/compute/funcs/func_log_export_config_response.py">FuncLogExportConfigResponse</a></code>
- <code title="delete /compute/funcs/{id}/logs/export">client.compute.funcs.export.<a href="./src/telnyx/resources/compute/funcs/export.py">delete_all</a>(id) -> None</code>

# NoiseSuppressionEngines

Types:

```python
from telnyx.types import NoiseSuppressionEngineListResponse
```

Methods:

- <code title="get /noise_suppression_engines">client.noise_suppression_engines.<a href="./src/telnyx/resources/noise_suppression_engines.py">list</a>() -> <a href="./src/telnyx/types/noise_suppression_engine_list_response.py">NoiseSuppressionEngineListResponse</a></code>

# BotChallenge

Types:

```python
from telnyx.types import BotChallengeCreateResponse
```

Methods:

- <code title="post /bot_challenge">client.bot_challenge.<a href="./src/telnyx/resources/bot_challenge.py">create</a>(\*\*<a href="src/telnyx/types/bot_challenge_create_params.py">params</a>) -> <a href="./src/telnyx/types/bot_challenge_create_response.py">BotChallengeCreateResponse</a></code>

# BotSessions

Types:

```python
from telnyx.types import BotSessionListResponse
```

Methods:

- <code title="get /bot_sessions">client.bot_sessions.<a href="./src/telnyx/resources/bot_sessions.py">list</a>(\*\*<a href="src/telnyx/types/bot_session_list_params.py">params</a>) -> <a href="./src/telnyx/types/bot_session_list_response.py">BotSessionListResponse</a></code>

# BotSignup

Types:

```python
from telnyx.types import SuccessResponse
```

Methods:

- <code title="post /bot_signup">client.bot_signup.<a href="./src/telnyx/resources/bot_signup.py">create</a>(\*\*<a href="src/telnyx/types/bot_signup_create_params.py">params</a>) -> <a href="./src/telnyx/types/success_response.py">SuccessResponse</a></code>

# MachinePayments

Types:

```python
from telnyx.types import MachinePaymentAccountCreditResponse
```

Methods:

- <code title="post /machine-payments/account-credit">client.machine_payments.<a href="./src/telnyx/resources/machine_payments.py">account_credit</a>(\*\*<a href="src/telnyx/types/machine_payment_account_credit_params.py">params</a>) -> <a href="./src/telnyx/types/machine_payment_account_credit_response.py">MachinePaymentAccountCreditResponse</a></code>

# SpendLimits

Types:

```python
from telnyx.types import (
    SpendLimit,
    SpendLimitBlock,
    SpendLimitPeriod,
    SpendLimitResponse,
    SpendLimitListResponse,
)
```

Methods:

- <code title="post /spend_limits">client.spend_limits.<a href="./src/telnyx/resources/spend_limits.py">create</a>(\*\*<a href="src/telnyx/types/spend_limit_create_params.py">params</a>) -> <a href="./src/telnyx/types/spend_limit_response.py">SpendLimitResponse</a></code>
- <code title="patch /spend_limits/{product}">client.spend_limits.<a href="./src/telnyx/resources/spend_limits.py">update</a>(product, \*\*<a href="src/telnyx/types/spend_limit_update_params.py">params</a>) -> <a href="./src/telnyx/types/spend_limit_response.py">SpendLimitResponse</a></code>
- <code title="get /spend_limits">client.spend_limits.<a href="./src/telnyx/resources/spend_limits.py">list</a>() -> <a href="./src/telnyx/types/spend_limit_list_response.py">SpendLimitListResponse</a></code>
- <code title="delete /spend_limits/{product}">client.spend_limits.<a href="./src/telnyx/resources/spend_limits.py">delete</a>(product, \*\*<a href="src/telnyx/types/spend_limit_delete_params.py">params</a>) -> <a href="./src/telnyx/types/spend_limit_response.py">SpendLimitResponse</a></code>

# LlmTokenGateway

## Usage

Types:

```python
from telnyx.types.llm_token_gateway import (
    GuardrailFinding,
    UsageRetrieveExportResponse,
    UsageRetrieveSummaryResponse,
)
```

Methods:

- <code title="get /llm_token_gateway/usage/export">client.llm_token_gateway.usage.<a href="./src/telnyx/resources/llm_token_gateway/usage.py">retrieve_export</a>(\*\*<a href="src/telnyx/types/llm_token_gateway/usage_retrieve_export_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/usage_retrieve_export_response.py">UsageRetrieveExportResponse</a></code>
- <code title="get /llm_token_gateway/usage/summary">client.llm_token_gateway.usage.<a href="./src/telnyx/resources/llm_token_gateway/usage.py">retrieve_summary</a>(\*\*<a href="src/telnyx/types/llm_token_gateway/usage_retrieve_summary_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/usage_retrieve_summary_response.py">UsageRetrieveSummaryResponse</a></code>

## Spend

Types:

```python
from telnyx.types.llm_token_gateway import (
    SpendGroupBy,
    SpendRetrieveEventsResponse,
    SpendRetrieveSummaryResponse,
)
```

Methods:

- <code title="get /llm_token_gateway/spend/events">client.llm_token_gateway.spend.<a href="./src/telnyx/resources/llm_token_gateway/spend.py">retrieve_events</a>(\*\*<a href="src/telnyx/types/llm_token_gateway/spend_retrieve_events_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/spend_retrieve_events_response.py">SpendRetrieveEventsResponse</a></code>
- <code title="get /llm_token_gateway/spend/summary">client.llm_token_gateway.spend.<a href="./src/telnyx/resources/llm_token_gateway/spend.py">retrieve_summary</a>(\*\*<a href="src/telnyx/types/llm_token_gateway/spend_retrieve_summary_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/spend_retrieve_summary_response.py">SpendRetrieveSummaryResponse</a></code>

## TokenGroups

Types:

```python
from telnyx.types.llm_token_gateway import (
    AIGatewayResourcesPageMeta,
    BudgetDuration,
    TokenGroup,
    TokenGroupResponse,
)
```

Methods:

- <code title="post /llm_token_gateway/token_groups">client.llm_token_gateway.token_groups.<a href="./src/telnyx/resources/llm_token_gateway/token_groups.py">create</a>(\*\*<a href="src/telnyx/types/llm_token_gateway/token_group_create_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/token_group_response.py">TokenGroupResponse</a></code>
- <code title="get /llm_token_gateway/token_groups/{id}">client.llm_token_gateway.token_groups.<a href="./src/telnyx/resources/llm_token_gateway/token_groups.py">retrieve</a>(id) -> <a href="./src/telnyx/types/llm_token_gateway/token_group_response.py">TokenGroupResponse</a></code>
- <code title="patch /llm_token_gateway/token_groups/{id}">client.llm_token_gateway.token_groups.<a href="./src/telnyx/resources/llm_token_gateway/token_groups.py">update</a>(id, \*\*<a href="src/telnyx/types/llm_token_gateway/token_group_update_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/token_group_response.py">TokenGroupResponse</a></code>
- <code title="get /llm_token_gateway/token_groups">client.llm_token_gateway.token_groups.<a href="./src/telnyx/resources/llm_token_gateway/token_groups.py">list</a>(\*\*<a href="src/telnyx/types/llm_token_gateway/token_group_list_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/token_group.py">SyncDefaultFlatPagination[TokenGroup]</a></code>
- <code title="delete /llm_token_gateway/token_groups/{id}">client.llm_token_gateway.token_groups.<a href="./src/telnyx/resources/llm_token_gateway/token_groups.py">delete</a>(id) -> None</code>

## TokenKeys

Types:

```python
from telnyx.types.llm_token_gateway import TokenKey, TokenKeyResponse
```

Methods:

- <code title="post /llm_token_gateway/token_keys">client.llm_token_gateway.token_keys.<a href="./src/telnyx/resources/llm_token_gateway/token_keys.py">create</a>(\*\*<a href="src/telnyx/types/llm_token_gateway/token_key_create_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/token_key_response.py">TokenKeyResponse</a></code>
- <code title="get /llm_token_gateway/token_keys/{id}">client.llm_token_gateway.token_keys.<a href="./src/telnyx/resources/llm_token_gateway/token_keys.py">retrieve</a>(id) -> <a href="./src/telnyx/types/llm_token_gateway/token_key_response.py">TokenKeyResponse</a></code>
- <code title="patch /llm_token_gateway/token_keys/{id}">client.llm_token_gateway.token_keys.<a href="./src/telnyx/resources/llm_token_gateway/token_keys.py">update</a>(id, \*\*<a href="src/telnyx/types/llm_token_gateway/token_key_update_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/token_key_response.py">TokenKeyResponse</a></code>
- <code title="get /llm_token_gateway/token_keys">client.llm_token_gateway.token_keys.<a href="./src/telnyx/resources/llm_token_gateway/token_keys.py">list</a>(\*\*<a href="src/telnyx/types/llm_token_gateway/token_key_list_params.py">params</a>) -> <a href="./src/telnyx/types/llm_token_gateway/token_key.py">SyncDefaultFlatPagination[TokenKey]</a></code>
- <code title="delete /llm_token_gateway/token_keys/{id}">client.llm_token_gateway.token_keys.<a href="./src/telnyx/resources/llm_token_gateway/token_keys.py">delete</a>(id) -> None</code>

# SipRegistrationStatus

Types:

```python
from telnyx.types import SipRegistrationStatusListResponse
```

Methods:

- <code title="get /sip_registration_status">client.sip_registration_status.<a href="./src/telnyx/resources/sip_registration_status.py">list</a>(\*\*<a href="src/telnyx/types/sip_registration_status_list_params.py">params</a>) -> <a href="./src/telnyx/types/sip_registration_status_list_response.py">SipRegistrationStatusListResponse</a></code>

# DialMetrics

Types:

```python
from telnyx.types import DialMetricListResponse
```

Methods:

- <code title="get /dial_metrics">client.dial_metrics.<a href="./src/telnyx/resources/dial_metrics.py">list</a>(\*\*<a href="src/telnyx/types/dial_metric_list_params.py">params</a>) -> <a href="./src/telnyx/types/dial_metric_list_response.py">SyncCloudfsCursorPagination[DialMetricListResponse]</a></code>

# TailscaleSubnetRouters

Types:

```python
from telnyx.types import (
    TailscaleSubnetRouter,
    TailscaleSubnetRouterCreateResponse,
    TailscaleSubnetRouterRetrieveResponse,
    TailscaleSubnetRouterUpdateResponse,
    TailscaleSubnetRouterDeleteResponse,
)
```

Methods:

- <code title="post /tailscale_subnet_routers">client.tailscale_subnet_routers.<a href="./src/telnyx/resources/tailscale_subnet_routers.py">create</a>(\*\*<a href="src/telnyx/types/tailscale_subnet_router_create_params.py">params</a>) -> <a href="./src/telnyx/types/tailscale_subnet_router_create_response.py">TailscaleSubnetRouterCreateResponse</a></code>
- <code title="get /tailscale_subnet_routers/{id}">client.tailscale_subnet_routers.<a href="./src/telnyx/resources/tailscale_subnet_routers.py">retrieve</a>(id) -> <a href="./src/telnyx/types/tailscale_subnet_router_retrieve_response.py">TailscaleSubnetRouterRetrieveResponse</a></code>
- <code title="patch /tailscale_subnet_routers/{id}">client.tailscale_subnet_routers.<a href="./src/telnyx/resources/tailscale_subnet_routers.py">update</a>(id, \*\*<a href="src/telnyx/types/tailscale_subnet_router_update_params.py">params</a>) -> <a href="./src/telnyx/types/tailscale_subnet_router_update_response.py">TailscaleSubnetRouterUpdateResponse</a></code>
- <code title="get /tailscale_subnet_routers">client.tailscale_subnet_routers.<a href="./src/telnyx/resources/tailscale_subnet_routers.py">list</a>(\*\*<a href="src/telnyx/types/tailscale_subnet_router_list_params.py">params</a>) -> <a href="./src/telnyx/types/tailscale_subnet_router.py">SyncDefaultFlatPagination[TailscaleSubnetRouter]</a></code>
- <code title="delete /tailscale_subnet_routers/{id}">client.tailscale_subnet_routers.<a href="./src/telnyx/resources/tailscale_subnet_routers.py">delete</a>(id) -> <a href="./src/telnyx/types/tailscale_subnet_router_delete_response.py">TailscaleSubnetRouterDeleteResponse</a></code>

# ArtifactDownloads

Methods:

- <code title="get /artifact_downloads/{artifactId}">client.artifact_downloads.<a href="./src/telnyx/resources/artifact_downloads.py">retrieve</a>(artifact_id, \*\*<a href="src/telnyx/types/artifact_download_retrieve_params.py">params</a>) -> BinaryAPIResponse</code>

# Email

## DedicatedIPs

Types:

```python
from telnyx.types.email import DedicatedIP, DedicatedIPShowResponse, DedicatedIPListResponse
```

Methods:

- <code title="post /email/dedicated_ips">client.email.dedicated_ips.<a href="./src/telnyx/resources/email/dedicated_ips/dedicated_ips.py">create</a>(\*\*<a href="src/telnyx/types/email/dedicated_ip_create_params.py">params</a>) -> <a href="./src/telnyx/types/email/dedicated_ip_show_response.py">DedicatedIPShowResponse</a></code>
- <code title="get /email/dedicated_ips/{id}">client.email.dedicated_ips.<a href="./src/telnyx/resources/email/dedicated_ips/dedicated_ips.py">retrieve</a>(id) -> <a href="./src/telnyx/types/email/dedicated_ip_show_response.py">DedicatedIPShowResponse</a></code>
- <code title="patch /email/dedicated_ips/{id}">client.email.dedicated_ips.<a href="./src/telnyx/resources/email/dedicated_ips/dedicated_ips.py">update</a>(id, \*\*<a href="src/telnyx/types/email/dedicated_ip_update_params.py">params</a>) -> <a href="./src/telnyx/types/email/dedicated_ip_show_response.py">DedicatedIPShowResponse</a></code>
- <code title="get /email/dedicated_ips">client.email.dedicated_ips.<a href="./src/telnyx/resources/email/dedicated_ips/dedicated_ips.py">list</a>(\*\*<a href="src/telnyx/types/email/dedicated_ip_list_params.py">params</a>) -> <a href="./src/telnyx/types/email/dedicated_ip_list_response.py">DedicatedIPListResponse</a></code>
- <code title="delete /email/dedicated_ips/{id}">client.email.dedicated_ips.<a href="./src/telnyx/resources/email/dedicated_ips/dedicated_ips.py">delete</a>(id, \*\*<a href="src/telnyx/types/email/dedicated_ip_delete_params.py">params</a>) -> <a href="./src/telnyx/types/email/dedicated_ip_show_response.py">DedicatedIPShowResponse</a></code>

### Actions

Methods:

- <code title="post /email/dedicated_ips/{id}/actions/complete_warmup">client.email.dedicated_ips.actions.<a href="./src/telnyx/resources/email/dedicated_ips/actions.py">complete_warmup</a>(id) -> <a href="./src/telnyx/types/email/dedicated_ip_show_response.py">DedicatedIPShowResponse</a></code>
- <code title="post /email/dedicated_ips/{id}/actions/pause_warmup">client.email.dedicated_ips.actions.<a href="./src/telnyx/resources/email/dedicated_ips/actions.py">pause_warmup</a>(id) -> <a href="./src/telnyx/types/email/dedicated_ip_show_response.py">DedicatedIPShowResponse</a></code>
- <code title="post /email/dedicated_ips/{id}/actions/resume_warmup">client.email.dedicated_ips.actions.<a href="./src/telnyx/resources/email/dedicated_ips/actions.py">resume_warmup</a>(id) -> <a href="./src/telnyx/types/email/dedicated_ip_show_response.py">DedicatedIPShowResponse</a></code>
- <code title="post /email/dedicated_ips/{id}/actions/start_warmup">client.email.dedicated_ips.actions.<a href="./src/telnyx/resources/email/dedicated_ips/actions.py">start_warmup</a>(id) -> <a href="./src/telnyx/types/email/dedicated_ip_show_response.py">DedicatedIPShowResponse</a></code>

## IPPools

Types:

```python
from telnyx.types.email import IPPool, IPPoolShowResponse, IPPoolListResponse
```

Methods:

- <code title="post /email/ip_pools">client.email.ip_pools.<a href="./src/telnyx/resources/email/ip_pools/ip_pools.py">create</a>(\*\*<a href="src/telnyx/types/email/ip_pool_create_params.py">params</a>) -> <a href="./src/telnyx/types/email/ip_pool_show_response.py">IPPoolShowResponse</a></code>
- <code title="get /email/ip_pools/{id}">client.email.ip_pools.<a href="./src/telnyx/resources/email/ip_pools/ip_pools.py">retrieve</a>(id) -> <a href="./src/telnyx/types/email/ip_pool_show_response.py">IPPoolShowResponse</a></code>
- <code title="patch /email/ip_pools/{id}">client.email.ip_pools.<a href="./src/telnyx/resources/email/ip_pools/ip_pools.py">update</a>(id, \*\*<a href="src/telnyx/types/email/ip_pool_update_params.py">params</a>) -> <a href="./src/telnyx/types/email/ip_pool_show_response.py">IPPoolShowResponse</a></code>
- <code title="get /email/ip_pools">client.email.ip_pools.<a href="./src/telnyx/resources/email/ip_pools/ip_pools.py">list</a>() -> <a href="./src/telnyx/types/email/ip_pool_list_response.py">IPPoolListResponse</a></code>
- <code title="delete /email/ip_pools/{id}">client.email.ip_pools.<a href="./src/telnyx/resources/email/ip_pools/ip_pools.py">delete</a>(id, \*\*<a href="src/telnyx/types/email/ip_pool_delete_params.py">params</a>) -> None</code>

### IPs

Types:

```python
from telnyx.types.email.ip_pools import IPCreateResponse
```

Methods:

- <code title="post /email/ip_pools/{id}/ips">client.email.ip_pools.ips.<a href="./src/telnyx/resources/email/ip_pools/ips.py">create</a>(id, \*\*<a href="src/telnyx/types/email/ip_pools/ip_create_params.py">params</a>) -> <a href="./src/telnyx/types/email/ip_pools/ip_create_response.py">IPCreateResponse</a></code>
- <code title="delete /email/ip_pools/{id}/ips/{ip_id}">client.email.ip_pools.ips.<a href="./src/telnyx/resources/email/ip_pools/ips.py">delete</a>(ip_id, \*, id, \*\*<a href="src/telnyx/types/email/ip_pools/ip_delete_params.py">params</a>) -> None</code>

# NetworkRoutes

Types:

```python
from telnyx.types import (
    NetappsCursorPaginationMeta,
    NetworkRoute,
    NetworkRouteCreateResponse,
    NetworkRouteRetrieveResponse,
    NetworkRouteListResponse,
)
```

Methods:

- <code title="post /network_routes">client.network_routes.<a href="./src/telnyx/resources/network_routes.py">create</a>(\*\*<a href="src/telnyx/types/network_route_create_params.py">params</a>) -> <a href="./src/telnyx/types/network_route_create_response.py">NetworkRouteCreateResponse</a></code>
- <code title="get /network_routes/{id}">client.network_routes.<a href="./src/telnyx/resources/network_routes.py">retrieve</a>(id) -> <a href="./src/telnyx/types/network_route_retrieve_response.py">NetworkRouteRetrieveResponse</a></code>
- <code title="get /network_routes">client.network_routes.<a href="./src/telnyx/resources/network_routes.py">list</a>(\*\*<a href="src/telnyx/types/network_route_list_params.py">params</a>) -> <a href="./src/telnyx/types/network_route_list_response.py">NetworkRouteListResponse</a></code>
- <code title="delete /network_routes/{id}">client.network_routes.<a href="./src/telnyx/resources/network_routes.py">delete</a>(id) -> None</code>

# PayConnectors

Types:

```python
from telnyx.types import GenericPayConnectorConfig, PayConnector, PayConnectorResponse
```

Methods:

- <code title="post /pay_connectors">client.pay_connectors.<a href="./src/telnyx/resources/pay_connectors.py">create</a>(\*\*<a href="src/telnyx/types/pay_connector_create_params.py">params</a>) -> <a href="./src/telnyx/types/pay_connector_response.py">PayConnectorResponse</a></code>
- <code title="get /pay_connectors/{name}">client.pay_connectors.<a href="./src/telnyx/resources/pay_connectors.py">retrieve</a>(name) -> <a href="./src/telnyx/types/pay_connector_response.py">PayConnectorResponse</a></code>
- <code title="patch /pay_connectors/{name}">client.pay_connectors.<a href="./src/telnyx/resources/pay_connectors.py">update</a>(name, \*\*<a href="src/telnyx/types/pay_connector_update_params.py">params</a>) -> <a href="./src/telnyx/types/pay_connector_response.py">PayConnectorResponse</a></code>
- <code title="get /pay_connectors">client.pay_connectors.<a href="./src/telnyx/resources/pay_connectors.py">list</a>(\*\*<a href="src/telnyx/types/pay_connector_list_params.py">params</a>) -> <a href="./src/telnyx/types/pay_connector.py">SyncEmailBracketCursorPagination[PayConnector]</a></code>
- <code title="delete /pay_connectors/{name}">client.pay_connectors.<a href="./src/telnyx/resources/pay_connectors.py">delete</a>(name) -> None</code>

# Tunnels

Types:

```python
from telnyx.types import (
    Tunnel,
    TunnelWithToken,
    TunnelCreateResponse,
    TunnelRetrieveResponse,
    TunnelListResponse,
)
```

Methods:

- <code title="post /tunnels">client.tunnels.<a href="./src/telnyx/resources/tunnels/tunnels.py">create</a>(\*\*<a href="src/telnyx/types/tunnel_create_params.py">params</a>) -> <a href="./src/telnyx/types/tunnel_create_response.py">TunnelCreateResponse</a></code>
- <code title="get /tunnels/{id}">client.tunnels.<a href="./src/telnyx/resources/tunnels/tunnels.py">retrieve</a>(id) -> <a href="./src/telnyx/types/tunnel_retrieve_response.py">TunnelRetrieveResponse</a></code>
- <code title="get /tunnels">client.tunnels.<a href="./src/telnyx/resources/tunnels/tunnels.py">list</a>(\*\*<a href="src/telnyx/types/tunnel_list_params.py">params</a>) -> <a href="./src/telnyx/types/tunnel_list_response.py">TunnelListResponse</a></code>
- <code title="delete /tunnels/{id}">client.tunnels.<a href="./src/telnyx/resources/tunnels/tunnels.py">delete</a>(id) -> None</code>

## Actions

Types:

```python
from telnyx.types.tunnels import ActionRotateTokenResponse
```

Methods:

- <code title="post /tunnels/{id}/actions/rotate_token">client.tunnels.actions.<a href="./src/telnyx/resources/tunnels/actions.py">rotate_token</a>(id) -> <a href="./src/telnyx/types/tunnels/action_rotate_token_response.py">ActionRotateTokenResponse</a></code>

# UserProfile

Types:

```python
from telnyx.types import UserProfile, UserProfileListResponse, UserProfilePatchAllResponse
```

Methods:

- <code title="get /user_profile">client.user_profile.<a href="./src/telnyx/resources/user_profile.py">list</a>() -> <a href="./src/telnyx/types/user_profile_list_response.py">UserProfileListResponse</a></code>
- <code title="patch /user_profile">client.user_profile.<a href="./src/telnyx/resources/user_profile.py">patch_all</a>(\*\*<a href="src/telnyx/types/user_profile_patch_all_params.py">params</a>) -> <a href="./src/telnyx/types/user_profile_patch_all_response.py">UserProfilePatchAllResponse</a></code>

# AgentGateways

Types:

```python
from telnyx.types import (
    AgentGateway,
    AgentGatewayResponse,
    AgentGatewayRetrieveModelsResponse,
    AgentGatewayRetrieveSpendLogsResponse,
)
```

Methods:

- <code title="post /agent_gateways">client.agent_gateways.<a href="./src/telnyx/resources/agent_gateways/agent_gateways.py">create</a>(\*\*<a href="src/telnyx/types/agent_gateway_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateway_response.py">AgentGatewayResponse</a></code>
- <code title="get /agent_gateways/{instance_id}">client.agent_gateways.<a href="./src/telnyx/resources/agent_gateways/agent_gateways.py">retrieve</a>(instance_id) -> <a href="./src/telnyx/types/agent_gateway_response.py">AgentGatewayResponse</a></code>
- <code title="get /agent_gateways">client.agent_gateways.<a href="./src/telnyx/resources/agent_gateways/agent_gateways.py">list</a>(\*\*<a href="src/telnyx/types/agent_gateway_list_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateway.py">SyncDefaultFlatPagination[AgentGateway]</a></code>
- <code title="delete /agent_gateways/{instance_id}">client.agent_gateways.<a href="./src/telnyx/resources/agent_gateways/agent_gateways.py">delete</a>(instance_id) -> <a href="./src/telnyx/types/agent_gateway_response.py">AgentGatewayResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/models">client.agent_gateways.<a href="./src/telnyx/resources/agent_gateways/agent_gateways.py">retrieve_models</a>(instance_id) -> <a href="./src/telnyx/types/agent_gateway_retrieve_models_response.py">AgentGatewayRetrieveModelsResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/spend_logs">client.agent_gateways.<a href="./src/telnyx/resources/agent_gateways/agent_gateways.py">retrieve_spend_logs</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateway_retrieve_spend_logs_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateway_retrieve_spend_logs_response.py">AgentGatewayRetrieveSpendLogsResponse</a></code>

## APIs

Types:

```python
from telnyx.types.agent_gateways import (
    AgentGatewayAPI,
    AgentGatewayAPIResponse,
    AgentGatewayNoAuth,
    AgentGatewayOAuthClientCredentials,
    AgentGatewayPassthroughAuth,
    AgentGatewayShownAuth,
    AgentGatewayStaticAuth,
    APIListResponse,
)
```

Methods:

- <code title="post /agent_gateways/{instance_id}/apis">client.agent_gateways.apis.<a href="./src/telnyx/resources/agent_gateways/apis.py">create</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/api_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_api_response.py">AgentGatewayAPIResponse</a></code>
- <code title="patch /agent_gateways/{instance_id}/apis/{api_id}">client.agent_gateways.apis.<a href="./src/telnyx/resources/agent_gateways/apis.py">update</a>(api_id, \*, instance_id, \*\*<a href="src/telnyx/types/agent_gateways/api_update_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_api_response.py">AgentGatewayAPIResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/apis">client.agent_gateways.apis.<a href="./src/telnyx/resources/agent_gateways/apis.py">list</a>(instance_id) -> <a href="./src/telnyx/types/agent_gateways/api_list_response.py">APIListResponse</a></code>
- <code title="delete /agent_gateways/{instance_id}/apis/{api_id}">client.agent_gateways.apis.<a href="./src/telnyx/resources/agent_gateways/apis.py">delete</a>(api_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_api_response.py">AgentGatewayAPIResponse</a></code>

## Guardrails

Types:

```python
from telnyx.types.agent_gateways import (
    AgentGatewayGuardrail,
    AgentGatewayGuardrailResponse,
    GuardrailListResponse,
)
```

Methods:

- <code title="post /agent_gateways/{instance_id}/guardrails">client.agent_gateways.guardrails.<a href="./src/telnyx/resources/agent_gateways/guardrails.py">create</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/guardrail_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_guardrail_response.py">AgentGatewayGuardrailResponse</a></code>
- <code title="patch /agent_gateways/{instance_id}/guardrails/{guardrail_id}">client.agent_gateways.guardrails.<a href="./src/telnyx/resources/agent_gateways/guardrails.py">update</a>(guardrail_id, \*, instance_id, \*\*<a href="src/telnyx/types/agent_gateways/guardrail_update_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_guardrail_response.py">AgentGatewayGuardrailResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/guardrails">client.agent_gateways.guardrails.<a href="./src/telnyx/resources/agent_gateways/guardrails.py">list</a>(instance_id) -> <a href="./src/telnyx/types/agent_gateways/guardrail_list_response.py">GuardrailListResponse</a></code>
- <code title="delete /agent_gateways/{instance_id}/guardrails/{guardrail_id}">client.agent_gateways.guardrails.<a href="./src/telnyx/resources/agent_gateways/guardrails.py">delete</a>(guardrail_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_guardrail_response.py">AgentGatewayGuardrailResponse</a></code>

## Keys

Types:

```python
from telnyx.types.agent_gateways import (
    AgentGatewayKey,
    AgentGatewayKeyResponse,
    KeyCreateResponse,
    KeyListResponse,
)
```

Methods:

- <code title="post /agent_gateways/{instance_id}/keys">client.agent_gateways.keys.<a href="./src/telnyx/resources/agent_gateways/keys/keys.py">create</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/key_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/key_create_response.py">KeyCreateResponse</a></code>
- <code title="patch /agent_gateways/{instance_id}/keys/{key_id}">client.agent_gateways.keys.<a href="./src/telnyx/resources/agent_gateways/keys/keys.py">update</a>(key_id, \*, instance_id, \*\*<a href="src/telnyx/types/agent_gateways/key_update_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_key_response.py">AgentGatewayKeyResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/keys">client.agent_gateways.keys.<a href="./src/telnyx/resources/agent_gateways/keys/keys.py">list</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/key_list_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/key_list_response.py">KeyListResponse</a></code>
- <code title="delete /agent_gateways/{instance_id}/keys/{key_id}">client.agent_gateways.keys.<a href="./src/telnyx/resources/agent_gateways/keys/keys.py">delete</a>(key_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_key_response.py">AgentGatewayKeyResponse</a></code>

### ToolPermissions

Types:

```python
from telnyx.types.agent_gateways.keys import (
    AgentGatewayToolPermissions,
    AgentGatewayToolPermissionsResponse,
)
```

Methods:

- <code title="put /agent_gateways/{instance_id}/keys/{key_id}/tool_permissions">client.agent_gateways.keys.tool_permissions.<a href="./src/telnyx/resources/agent_gateways/keys/tool_permissions.py">create</a>(key_id, \*, instance_id, \*\*<a href="src/telnyx/types/agent_gateways/keys/tool_permission_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/keys/agent_gateway_tool_permissions_response.py">AgentGatewayToolPermissionsResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/keys/{key_id}/tool_permissions">client.agent_gateways.keys.tool_permissions.<a href="./src/telnyx/resources/agent_gateways/keys/tool_permissions.py">list</a>(key_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/keys/agent_gateway_tool_permissions_response.py">AgentGatewayToolPermissionsResponse</a></code>

## McpServers

Types:

```python
from telnyx.types.agent_gateways import (
    AgentGatewayAwsSigV4Auth,
    AgentGatewayMcpServer,
    AgentGatewayMcpServerResponse,
    McpServerListResponse,
)
```

Methods:

- <code title="post /agent_gateways/{instance_id}/mcp_servers">client.agent_gateways.mcp_servers.<a href="./src/telnyx/resources/agent_gateways/mcp_servers.py">create</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/mcp_server_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_mcp_server_response.py">AgentGatewayMcpServerResponse</a></code>
- <code title="patch /agent_gateways/{instance_id}/mcp_servers/{server_id}">client.agent_gateways.mcp_servers.<a href="./src/telnyx/resources/agent_gateways/mcp_servers.py">update</a>(server_id, \*, instance_id, \*\*<a href="src/telnyx/types/agent_gateways/mcp_server_update_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_mcp_server_response.py">AgentGatewayMcpServerResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/mcp_servers">client.agent_gateways.mcp_servers.<a href="./src/telnyx/resources/agent_gateways/mcp_servers.py">list</a>(instance_id) -> <a href="./src/telnyx/types/agent_gateways/mcp_server_list_response.py">McpServerListResponse</a></code>
- <code title="delete /agent_gateways/{instance_id}/mcp_servers/{server_id}">client.agent_gateways.mcp_servers.<a href="./src/telnyx/resources/agent_gateways/mcp_servers.py">delete</a>(server_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_mcp_server_response.py">AgentGatewayMcpServerResponse</a></code>

## Policies

Types:

```python
from telnyx.types.agent_gateways import (
    AgentGatewayPolicy,
    AgentGatewayPolicyGuardrails,
    AgentGatewayPolicyPipeline,
    AgentGatewayPolicyResponse,
    AgentGatewayPolicyStep,
    PolicyListResponse,
)
```

Methods:

- <code title="post /agent_gateways/{instance_id}/policies">client.agent_gateways.policies.<a href="./src/telnyx/resources/agent_gateways/policies.py">create</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/policy_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_policy_response.py">AgentGatewayPolicyResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/policies/{name}">client.agent_gateways.policies.<a href="./src/telnyx/resources/agent_gateways/policies.py">retrieve</a>(name, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_policy_response.py">AgentGatewayPolicyResponse</a></code>
- <code title="patch /agent_gateways/{instance_id}/policies/{name}">client.agent_gateways.policies.<a href="./src/telnyx/resources/agent_gateways/policies.py">update</a>(name, \*, instance_id, \*\*<a href="src/telnyx/types/agent_gateways/policy_update_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_policy_response.py">AgentGatewayPolicyResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/policies">client.agent_gateways.policies.<a href="./src/telnyx/resources/agent_gateways/policies.py">list</a>(instance_id) -> <a href="./src/telnyx/types/agent_gateways/policy_list_response.py">PolicyListResponse</a></code>
- <code title="delete /agent_gateways/{instance_id}/policies/{name}">client.agent_gateways.policies.<a href="./src/telnyx/resources/agent_gateways/policies.py">delete</a>(name, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_policy_response.py">AgentGatewayPolicyResponse</a></code>

## PolicyAttachments

Types:

```python
from telnyx.types.agent_gateways import (
    AgentGatewayPolicyAttachment,
    AgentGatewayPolicyAttachmentResponse,
    PolicyAttachmentListResponse,
)
```

Methods:

- <code title="post /agent_gateways/{instance_id}/policy_attachments">client.agent_gateways.policy_attachments.<a href="./src/telnyx/resources/agent_gateways/policy_attachments.py">create</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/policy_attachment_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_policy_attachment_response.py">AgentGatewayPolicyAttachmentResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/policy_attachments">client.agent_gateways.policy_attachments.<a href="./src/telnyx/resources/agent_gateways/policy_attachments.py">list</a>(instance_id) -> <a href="./src/telnyx/types/agent_gateways/policy_attachment_list_response.py">PolicyAttachmentListResponse</a></code>
- <code title="delete /agent_gateways/{instance_id}/policy_attachments/{attachment_id}">client.agent_gateways.policy_attachments.<a href="./src/telnyx/resources/agent_gateways/policy_attachments.py">delete</a>(attachment_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_policy_attachment_response.py">AgentGatewayPolicyAttachmentResponse</a></code>

## Teams

Types:

```python
from telnyx.types.agent_gateways import AgentGatewayTeam, AgentGatewayTeamResponse, TeamListResponse
```

Methods:

- <code title="post /agent_gateways/{instance_id}/teams">client.agent_gateways.teams.<a href="./src/telnyx/resources/agent_gateways/teams/teams.py">create</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/team_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_team_response.py">AgentGatewayTeamResponse</a></code>
- <code title="patch /agent_gateways/{instance_id}/teams/{team_id}">client.agent_gateways.teams.<a href="./src/telnyx/resources/agent_gateways/teams/teams.py">update</a>(team_id, \*, instance_id, \*\*<a href="src/telnyx/types/agent_gateways/team_update_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_team_response.py">AgentGatewayTeamResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/teams">client.agent_gateways.teams.<a href="./src/telnyx/resources/agent_gateways/teams/teams.py">list</a>(instance_id) -> <a href="./src/telnyx/types/agent_gateways/team_list_response.py">TeamListResponse</a></code>
- <code title="delete /agent_gateways/{instance_id}/teams/{team_id}">client.agent_gateways.teams.<a href="./src/telnyx/resources/agent_gateways/teams/teams.py">delete</a>(team_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_team_response.py">AgentGatewayTeamResponse</a></code>

### ToolPermissions

Methods:

- <code title="put /agent_gateways/{instance_id}/teams/{team_id}/tool_permissions">client.agent_gateways.teams.tool_permissions.<a href="./src/telnyx/resources/agent_gateways/teams/tool_permissions.py">create</a>(team_id, \*, instance_id, \*\*<a href="src/telnyx/types/agent_gateways/teams/tool_permission_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/keys/agent_gateway_tool_permissions_response.py">AgentGatewayToolPermissionsResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/teams/{team_id}/tool_permissions">client.agent_gateways.teams.tool_permissions.<a href="./src/telnyx/resources/agent_gateways/teams/tool_permissions.py">list</a>(team_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/keys/agent_gateway_tool_permissions_response.py">AgentGatewayToolPermissionsResponse</a></code>

## CaCertificates

Types:

```python
from telnyx.types.agent_gateways import AgentGatewayCaCertificate, AgentGatewayCaCertificateResponse
```

Methods:

- <code title="post /agent_gateways/{instance_id}/ca_certificates">client.agent_gateways.ca_certificates.<a href="./src/telnyx/resources/agent_gateways/ca_certificates.py">create</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/ca_certificate_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_ca_certificate_response.py">AgentGatewayCaCertificateResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/ca_certificates/{certificate_id}">client.agent_gateways.ca_certificates.<a href="./src/telnyx/resources/agent_gateways/ca_certificates.py">retrieve</a>(certificate_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_ca_certificate_response.py">AgentGatewayCaCertificateResponse</a></code>
- <code title="get /agent_gateways/{instance_id}/ca_certificates">client.agent_gateways.ca_certificates.<a href="./src/telnyx/resources/agent_gateways/ca_certificates.py">list</a>(instance_id, \*\*<a href="src/telnyx/types/agent_gateways/ca_certificate_list_params.py">params</a>) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_ca_certificate.py">SyncDefaultFlatPagination[AgentGatewayCaCertificate]</a></code>
- <code title="delete /agent_gateways/{instance_id}/ca_certificates/{certificate_id}">client.agent_gateways.ca_certificates.<a href="./src/telnyx/resources/agent_gateways/ca_certificates.py">delete</a>(certificate_id, \*, instance_id) -> <a href="./src/telnyx/types/agent_gateways/agent_gateway_ca_certificate_response.py">AgentGatewayCaCertificateResponse</a></code>

# CalendarConnections

Types:

```python
from telnyx.types import (
    CalendarConnection,
    CalendarConnectionResponse,
    MeetingSessionAssistant,
    CalendarConnectionCreateResponse,
    CalendarConnectionUpdateResponse,
    CalendarConnectionListResponse,
)
```

Methods:

- <code title="post /calendar_connections">client.calendar_connections.<a href="./src/telnyx/resources/calendar_connections/calendar_connections.py">create</a>(\*\*<a href="src/telnyx/types/calendar_connection_create_params.py">params</a>) -> <a href="./src/telnyx/types/calendar_connection_create_response.py">CalendarConnectionCreateResponse</a></code>
- <code title="get /calendar_connections/{id}">client.calendar_connections.<a href="./src/telnyx/resources/calendar_connections/calendar_connections.py">retrieve</a>(id) -> <a href="./src/telnyx/types/calendar_connection_response.py">CalendarConnectionResponse</a></code>
- <code title="patch /calendar_connections/{id}">client.calendar_connections.<a href="./src/telnyx/resources/calendar_connections/calendar_connections.py">update</a>(id, \*\*<a href="src/telnyx/types/calendar_connection_update_params.py">params</a>) -> <a href="./src/telnyx/types/calendar_connection_update_response.py">CalendarConnectionUpdateResponse</a></code>
- <code title="get /calendar_connections">client.calendar_connections.<a href="./src/telnyx/resources/calendar_connections/calendar_connections.py">list</a>() -> <a href="./src/telnyx/types/calendar_connection_list_response.py">CalendarConnectionListResponse</a></code>
- <code title="delete /calendar_connections/{id}">client.calendar_connections.<a href="./src/telnyx/resources/calendar_connections/calendar_connections.py">delete</a>(id) -> <a href="./src/telnyx/types/calendar_connection_response.py">CalendarConnectionResponse</a></code>

## Meetings

Types:

```python
from telnyx.types.calendar_connections import (
    CalendarMeeting,
    MeetingUpdateResponse,
    MeetingListResponse,
)
```

Methods:

- <code title="patch /calendar_connections/{id}/meetings/{meeting_id}">client.calendar_connections.meetings.<a href="./src/telnyx/resources/calendar_connections/meetings.py">update</a>(meeting_id, \*, id, \*\*<a href="src/telnyx/types/calendar_connections/meeting_update_params.py">params</a>) -> <a href="./src/telnyx/types/calendar_connections/meeting_update_response.py">MeetingUpdateResponse</a></code>
- <code title="get /calendar_connections/{id}/meetings">client.calendar_connections.meetings.<a href="./src/telnyx/resources/calendar_connections/meetings.py">list</a>(id, \*\*<a href="src/telnyx/types/calendar_connections/meeting_list_params.py">params</a>) -> <a href="./src/telnyx/types/calendar_connections/meeting_list_response.py">MeetingListResponse</a></code>

# MeetingBot

## Calendar

Types:

```python
from telnyx.types.meeting_bot import CalendarRetrieveOAuthCallbackResponse
```

Methods:

- <code title="get /meeting_bot/calendar/oauth_callback">client.meeting_bot.calendar.<a href="./src/telnyx/resources/meeting_bot/calendar.py">retrieve_oauth_callback</a>(\*\*<a href="src/telnyx/types/meeting_bot/calendar_retrieve_oauth_callback_params.py">params</a>) -> str</code>

# DNSServers

Types:

```python
from telnyx.types import (
    DNSForwardZone,
    DNSServer,
    DNSServerCreateResponse,
    DNSServerRetrieveResponse,
    DNSServerUpdateResponse,
    DNSServerDeleteResponse,
)
```

Methods:

- <code title="post /dns_servers">client.dns_servers.<a href="./src/telnyx/resources/dns_servers.py">create</a>(\*\*<a href="src/telnyx/types/dns_server_create_params.py">params</a>) -> <a href="./src/telnyx/types/dns_server_create_response.py">DNSServerCreateResponse</a></code>
- <code title="get /dns_servers/{id}">client.dns_servers.<a href="./src/telnyx/resources/dns_servers.py">retrieve</a>(id) -> <a href="./src/telnyx/types/dns_server_retrieve_response.py">DNSServerRetrieveResponse</a></code>
- <code title="patch /dns_servers/{id}">client.dns_servers.<a href="./src/telnyx/resources/dns_servers.py">update</a>(id, \*\*<a href="src/telnyx/types/dns_server_update_params.py">params</a>) -> <a href="./src/telnyx/types/dns_server_update_response.py">DNSServerUpdateResponse</a></code>
- <code title="get /dns_servers">client.dns_servers.<a href="./src/telnyx/resources/dns_servers.py">list</a>(\*\*<a href="src/telnyx/types/dns_server_list_params.py">params</a>) -> <a href="./src/telnyx/types/dns_server.py">SyncDefaultFlatPagination[DNSServer]</a></code>
- <code title="delete /dns_servers/{id}">client.dns_servers.<a href="./src/telnyx/resources/dns_servers.py">delete</a>(id) -> <a href="./src/telnyx/types/dns_server_delete_response.py">DNSServerDeleteResponse</a></code>

# Iam

Types:

```python
from telnyx.types import (
    IamDecision,
    IamExplainResponse,
    IamRetrieveAccessLogsResponse,
    IamSimulateResponse,
)
```

Methods:

- <code title="post /iam/explain">client.iam.<a href="./src/telnyx/resources/iam/iam.py">explain</a>(\*\*<a href="src/telnyx/types/iam_explain_params.py">params</a>) -> <a href="./src/telnyx/types/iam_explain_response.py">IamExplainResponse</a></code>
- <code title="get /iam/access_logs">client.iam.<a href="./src/telnyx/resources/iam/iam.py">retrieve_access_logs</a>(\*\*<a href="src/telnyx/types/iam_retrieve_access_logs_params.py">params</a>) -> <a href="./src/telnyx/types/iam_retrieve_access_logs_response.py">IamRetrieveAccessLogsResponse</a></code>
- <code title="post /iam/simulate">client.iam.<a href="./src/telnyx/resources/iam/iam.py">simulate</a>(\*\*<a href="src/telnyx/types/iam_simulate_params.py">params</a>) -> <a href="./src/telnyx/types/iam_simulate_response.py">IamSimulateResponse</a></code>

## Actions

Types:

```python
from telnyx.types.iam import IamAction, IamPaginationMeta, ActionRetrieveResponse
```

Methods:

- <code title="get /iam/actions/{id}">client.iam.actions.<a href="./src/telnyx/resources/iam/actions.py">retrieve</a>(id) -> <a href="./src/telnyx/types/iam/action_retrieve_response.py">ActionRetrieveResponse</a></code>
- <code title="get /iam/actions">client.iam.actions.<a href="./src/telnyx/resources/iam/actions.py">list</a>(\*\*<a href="src/telnyx/types/iam/action_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_action.py">SyncDefaultFlatPagination[IamAction]</a></code>

## APIKeys

Types:

```python
from telnyx.types.iam import IamAPIKey, IamAPIKeyResponse
```

Methods:

- <code title="get /iam/api_keys">client.iam.api_keys.<a href="./src/telnyx/resources/iam/api_keys/api_keys.py">list</a>(\*\*<a href="src/telnyx/types/iam/api_key_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_api_key.py">SyncDefaultFlatPagination[IamAPIKey]</a></code>
- <code title="delete /iam/api_keys/{id}">client.iam.api_keys.<a href="./src/telnyx/resources/iam/api_keys/api_keys.py">delete</a>(id) -> <a href="./src/telnyx/types/iam/iam_api_key_response.py">IamAPIKeyResponse</a></code>

### Actions

Methods:

- <code title="post /iam/api_keys/{id}/actions/activate">client.iam.api_keys.actions.<a href="./src/telnyx/resources/iam/api_keys/actions.py">activate</a>(id) -> <a href="./src/telnyx/types/iam/iam_api_key_response.py">IamAPIKeyResponse</a></code>
- <code title="post /iam/api_keys/{id}/actions/deactivate">client.iam.api_keys.actions.<a href="./src/telnyx/resources/iam/api_keys/actions.py">deactivate</a>(id) -> <a href="./src/telnyx/types/iam/iam_api_key_response.py">IamAPIKeyResponse</a></code>

### Scopes

Types:

```python
from telnyx.types.iam.api_keys import IamAPIKeyScope, IamAPIKeyScopeResponse
```

Methods:

- <code title="post /iam/api_keys/{id}/scopes">client.iam.api_keys.scopes.<a href="./src/telnyx/resources/iam/api_keys/scopes.py">create</a>(id, \*\*<a href="src/telnyx/types/iam/api_keys/scope_create_params.py">params</a>) -> <a href="./src/telnyx/types/iam/api_keys/iam_api_key_scope_response.py">IamAPIKeyScopeResponse</a></code>
- <code title="put /iam/api_keys/{id}/scopes/{scope_id}">client.iam.api_keys.scopes.<a href="./src/telnyx/resources/iam/api_keys/scopes.py">update</a>(scope_id, \*, id, \*\*<a href="src/telnyx/types/iam/api_keys/scope_update_params.py">params</a>) -> <a href="./src/telnyx/types/iam/api_keys/iam_api_key_scope_response.py">IamAPIKeyScopeResponse</a></code>
- <code title="get /iam/api_keys/{id}/scopes">client.iam.api_keys.scopes.<a href="./src/telnyx/resources/iam/api_keys/scopes.py">list</a>(id, \*\*<a href="src/telnyx/types/iam/api_keys/scope_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/api_keys/iam_api_key_scope.py">SyncDefaultFlatPagination[IamAPIKeyScope]</a></code>
- <code title="delete /iam/api_keys/{id}/scopes/{scope_id}">client.iam.api_keys.scopes.<a href="./src/telnyx/resources/iam/api_keys/scopes.py">delete</a>(scope_id, \*, id) -> <a href="./src/telnyx/types/iam/api_keys/iam_api_key_scope_response.py">IamAPIKeyScopeResponse</a></code>

## Grants

Types:

```python
from telnyx.types.iam import IamGrant, IamGrantResponse
```

Methods:

- <code title="post /iam/grants">client.iam.grants.<a href="./src/telnyx/resources/iam/grants.py">create</a>(\*\*<a href="src/telnyx/types/iam/grant_create_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_grant_response.py">IamGrantResponse</a></code>
- <code title="get /iam/grants">client.iam.grants.<a href="./src/telnyx/resources/iam/grants.py">list</a>(\*\*<a href="src/telnyx/types/iam/grant_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_grant.py">SyncDefaultFlatPagination[IamGrant]</a></code>
- <code title="delete /iam/grants/{id}">client.iam.grants.<a href="./src/telnyx/resources/iam/grants.py">delete</a>(id) -> <a href="./src/telnyx/types/iam/iam_grant_response.py">IamGrantResponse</a></code>

## Roles

Types:

```python
from telnyx.types.iam import IamRole, IamRoleResponse
```

Methods:

- <code title="post /iam/roles">client.iam.roles.<a href="./src/telnyx/resources/iam/roles/roles.py">create</a>(\*\*<a href="src/telnyx/types/iam/role_create_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_role_response.py">IamRoleResponse</a></code>
- <code title="get /iam/roles/{id}">client.iam.roles.<a href="./src/telnyx/resources/iam/roles/roles.py">retrieve</a>(id) -> <a href="./src/telnyx/types/iam/iam_role_response.py">IamRoleResponse</a></code>
- <code title="patch /iam/roles/{id}">client.iam.roles.<a href="./src/telnyx/resources/iam/roles/roles.py">update</a>(id, \*\*<a href="src/telnyx/types/iam/role_update_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_role_response.py">IamRoleResponse</a></code>
- <code title="get /iam/roles">client.iam.roles.<a href="./src/telnyx/resources/iam/roles/roles.py">list</a>(\*\*<a href="src/telnyx/types/iam/role_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_role.py">SyncDefaultFlatPagination[IamRole]</a></code>
- <code title="delete /iam/roles/{id}">client.iam.roles.<a href="./src/telnyx/resources/iam/roles/roles.py">delete</a>(id) -> <a href="./src/telnyx/types/iam/iam_role_response.py">IamRoleResponse</a></code>

### Statements

Types:

```python
from telnyx.types.iam.roles import (
    IamRoleStatement,
    IamRoleStatementConditions,
    IamRoleStatementResponse,
)
```

Methods:

- <code title="post /iam/roles/{role_id}/statements">client.iam.roles.statements.<a href="./src/telnyx/resources/iam/roles/statements.py">create</a>(role_id, \*\*<a href="src/telnyx/types/iam/roles/statement_create_params.py">params</a>) -> <a href="./src/telnyx/types/iam/roles/iam_role_statement_response.py">IamRoleStatementResponse</a></code>
- <code title="put /iam/roles/{role_id}/statements/{statement_id}">client.iam.roles.statements.<a href="./src/telnyx/resources/iam/roles/statements.py">update</a>(statement_id, \*, role_id, \*\*<a href="src/telnyx/types/iam/roles/statement_update_params.py">params</a>) -> <a href="./src/telnyx/types/iam/roles/iam_role_statement_response.py">IamRoleStatementResponse</a></code>
- <code title="get /iam/roles/{role_id}/statements">client.iam.roles.statements.<a href="./src/telnyx/resources/iam/roles/statements.py">list</a>(role_id, \*\*<a href="src/telnyx/types/iam/roles/statement_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/roles/iam_role_statement.py">SyncDefaultFlatPagination[IamRoleStatement]</a></code>
- <code title="delete /iam/roles/{role_id}/statements/{statement_id}">client.iam.roles.statements.<a href="./src/telnyx/resources/iam/roles/statements.py">delete</a>(statement_id, \*, role_id) -> <a href="./src/telnyx/types/iam/roles/iam_role_statement_response.py">IamRoleStatementResponse</a></code>

## ServiceAccounts

Types:

```python
from telnyx.types.iam import IamServiceAccount, IamServiceAccountResponse
```

Methods:

- <code title="post /iam/service_accounts">client.iam.service_accounts.<a href="./src/telnyx/resources/iam/service_accounts/service_accounts.py">create</a>(\*\*<a href="src/telnyx/types/iam/service_account_create_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_service_account_response.py">IamServiceAccountResponse</a></code>
- <code title="get /iam/service_accounts/{id}">client.iam.service_accounts.<a href="./src/telnyx/resources/iam/service_accounts/service_accounts.py">retrieve</a>(id) -> <a href="./src/telnyx/types/iam/iam_service_account_response.py">IamServiceAccountResponse</a></code>
- <code title="patch /iam/service_accounts/{id}">client.iam.service_accounts.<a href="./src/telnyx/resources/iam/service_accounts/service_accounts.py">update</a>(id, \*\*<a href="src/telnyx/types/iam/service_account_update_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_service_account_response.py">IamServiceAccountResponse</a></code>
- <code title="get /iam/service_accounts">client.iam.service_accounts.<a href="./src/telnyx/resources/iam/service_accounts/service_accounts.py">list</a>(\*\*<a href="src/telnyx/types/iam/service_account_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_service_account.py">SyncDefaultFlatPagination[IamServiceAccount]</a></code>
- <code title="delete /iam/service_accounts/{id}">client.iam.service_accounts.<a href="./src/telnyx/resources/iam/service_accounts/service_accounts.py">delete</a>(id) -> <a href="./src/telnyx/types/iam/iam_service_account_response.py">IamServiceAccountResponse</a></code>

### Actions

Methods:

- <code title="post /iam/service_accounts/{id}/actions/disable">client.iam.service_accounts.actions.<a href="./src/telnyx/resources/iam/service_accounts/actions.py">disable</a>(id) -> <a href="./src/telnyx/types/iam/iam_service_account_response.py">IamServiceAccountResponse</a></code>
- <code title="post /iam/service_accounts/{id}/actions/enable">client.iam.service_accounts.actions.<a href="./src/telnyx/resources/iam/service_accounts/actions.py">enable</a>(id) -> <a href="./src/telnyx/types/iam/iam_service_account_response.py">IamServiceAccountResponse</a></code>

### Tokens

Types:

```python
from telnyx.types.iam.service_accounts import (
    IamServiceAccountToken,
    IamServiceAccountTokenResponse,
    TokenCreateResponse,
)
```

Methods:

- <code title="post /iam/service_accounts/{id}/tokens">client.iam.service_accounts.tokens.<a href="./src/telnyx/resources/iam/service_accounts/tokens/tokens.py">create</a>(id, \*\*<a href="src/telnyx/types/iam/service_accounts/token_create_params.py">params</a>) -> <a href="./src/telnyx/types/iam/service_accounts/token_create_response.py">TokenCreateResponse</a></code>
- <code title="get /iam/service_accounts/{id}/tokens/{token_id}">client.iam.service_accounts.tokens.<a href="./src/telnyx/resources/iam/service_accounts/tokens/tokens.py">retrieve</a>(token_id, \*, id) -> <a href="./src/telnyx/types/iam/service_accounts/iam_service_account_token_response.py">IamServiceAccountTokenResponse</a></code>
- <code title="patch /iam/service_accounts/{id}/tokens/{token_id}">client.iam.service_accounts.tokens.<a href="./src/telnyx/resources/iam/service_accounts/tokens/tokens.py">update</a>(token_id, \*, id, \*\*<a href="src/telnyx/types/iam/service_accounts/token_update_params.py">params</a>) -> <a href="./src/telnyx/types/iam/service_accounts/iam_service_account_token_response.py">IamServiceAccountTokenResponse</a></code>
- <code title="get /iam/service_accounts/{id}/tokens">client.iam.service_accounts.tokens.<a href="./src/telnyx/resources/iam/service_accounts/tokens/tokens.py">list</a>(id, \*\*<a href="src/telnyx/types/iam/service_accounts/token_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/service_accounts/iam_service_account_token.py">SyncDefaultFlatPagination[IamServiceAccountToken]</a></code>
- <code title="delete /iam/service_accounts/{id}/tokens/{token_id}">client.iam.service_accounts.tokens.<a href="./src/telnyx/resources/iam/service_accounts/tokens/tokens.py">delete</a>(token_id, \*, id) -> <a href="./src/telnyx/types/iam/service_accounts/iam_service_account_token_response.py">IamServiceAccountTokenResponse</a></code>

#### Actions

Methods:

- <code title="post /iam/service_accounts/{id}/tokens/{token_id}/actions/activate">client.iam.service_accounts.tokens.actions.<a href="./src/telnyx/resources/iam/service_accounts/tokens/actions.py">activate</a>(token_id, \*, id) -> <a href="./src/telnyx/types/iam/service_accounts/iam_service_account_token_response.py">IamServiceAccountTokenResponse</a></code>
- <code title="post /iam/service_accounts/{id}/tokens/{token_id}/actions/deactivate">client.iam.service_accounts.tokens.actions.<a href="./src/telnyx/resources/iam/service_accounts/tokens/actions.py">deactivate</a>(token_id, \*, id) -> <a href="./src/telnyx/types/iam/service_accounts/iam_service_account_token_response.py">IamServiceAccountTokenResponse</a></code>

### FederatedCredentials

Types:

```python
from telnyx.types.iam.service_accounts import (
    IamServiceAccountFederatedCredential,
    IamServiceAccountFederatedCredentialGitHubParams,
    IamServiceAccountFederatedCredentialResponse,
)
```

Methods:

- <code title="post /iam/service_accounts/{id}/federated_credentials">client.iam.service_accounts.federated_credentials.<a href="./src/telnyx/resources/iam/service_accounts/federated_credentials.py">create</a>(id, \*\*<a href="src/telnyx/types/iam/service_accounts/federated_credential_create_params.py">params</a>) -> <a href="./src/telnyx/types/iam/service_accounts/iam_service_account_federated_credential_response.py">IamServiceAccountFederatedCredentialResponse</a></code>
- <code title="get /iam/service_accounts/{id}/federated_credentials">client.iam.service_accounts.federated_credentials.<a href="./src/telnyx/resources/iam/service_accounts/federated_credentials.py">list</a>(id, \*\*<a href="src/telnyx/types/iam/service_accounts/federated_credential_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/service_accounts/iam_service_account_federated_credential.py">SyncDefaultFlatPagination[IamServiceAccountFederatedCredential]</a></code>
- <code title="delete /iam/service_accounts/{id}/federated_credentials/{credential_id}">client.iam.service_accounts.federated_credentials.<a href="./src/telnyx/resources/iam/service_accounts/federated_credentials.py">delete</a>(credential_id, \*, id) -> <a href="./src/telnyx/types/iam/service_accounts/iam_service_account_federated_credential_response.py">IamServiceAccountFederatedCredentialResponse</a></code>

## Settings

Types:

```python
from telnyx.types.iam import (
    IamServiceAccountTokenRules,
    IamSettings,
    IamSettingsResponse,
    IamV2APIKeyRules,
)
```

Methods:

- <code title="get /iam/settings">client.iam.settings.<a href="./src/telnyx/resources/iam/settings/settings.py">list</a>() -> <a href="./src/telnyx/types/iam/iam_settings_response.py">IamSettingsResponse</a></code>
- <code title="patch /iam/settings">client.iam.settings.<a href="./src/telnyx/resources/iam/settings/settings.py">patch_all</a>(\*\*<a href="src/telnyx/types/iam/setting_patch_all_params.py">params</a>) -> <a href="./src/telnyx/types/iam/iam_settings_response.py">IamSettingsResponse</a></code>

### Actions

Types:

```python
from telnyx.types.iam.settings import IamError, ActionApplyTemplateResponse
```

Methods:

- <code title="post /iam/settings/actions/apply_template">client.iam.settings.actions.<a href="./src/telnyx/resources/iam/settings/actions.py">apply_template</a>(\*\*<a href="src/telnyx/types/iam/settings/action_apply_template_params.py">params</a>) -> <a href="./src/telnyx/types/iam/settings/action_apply_template_response.py">ActionApplyTemplateResponse</a></code>

## Guardrail

Methods:

- <code title="delete /iam/guardrail">client.iam.guardrail.<a href="./src/telnyx/resources/iam/guardrail/guardrail.py">delete_all</a>() -> None</code>

### Statements

Types:

```python
from telnyx.types.iam.guardrail import (
    IamGuardrailStatement,
    IamGuardrailStatementConditions,
    IamGuardrailStatementResponse,
)
```

Methods:

- <code title="post /iam/guardrail/statements">client.iam.guardrail.statements.<a href="./src/telnyx/resources/iam/guardrail/statements.py">create</a>(\*\*<a href="src/telnyx/types/iam/guardrail/statement_create_params.py">params</a>) -> <a href="./src/telnyx/types/iam/guardrail/iam_guardrail_statement_response.py">IamGuardrailStatementResponse</a></code>
- <code title="put /iam/guardrail/statements/{statement_id}">client.iam.guardrail.statements.<a href="./src/telnyx/resources/iam/guardrail/statements.py">update</a>(statement_id, \*\*<a href="src/telnyx/types/iam/guardrail/statement_update_params.py">params</a>) -> <a href="./src/telnyx/types/iam/guardrail/iam_guardrail_statement_response.py">IamGuardrailStatementResponse</a></code>
- <code title="get /iam/guardrail/statements">client.iam.guardrail.statements.<a href="./src/telnyx/resources/iam/guardrail/statements.py">list</a>(\*\*<a href="src/telnyx/types/iam/guardrail/statement_list_params.py">params</a>) -> <a href="./src/telnyx/types/iam/guardrail/iam_guardrail_statement.py">SyncDefaultFlatPagination[IamGuardrailStatement]</a></code>
- <code title="delete /iam/guardrail/statements/{statement_id}">client.iam.guardrail.statements.<a href="./src/telnyx/resources/iam/guardrail/statements.py">delete</a>(statement_id) -> <a href="./src/telnyx/types/iam/guardrail/iam_guardrail_statement_response.py">IamGuardrailStatementResponse</a></code>

# SttIntegrations

Types:

```python
from telnyx.types import (
    CommunitySttEngine,
    CommunitySttEngineListMeta,
    CommunitySttEngineModel,
    CommunitySttEngineStatus,
    CommunitySttEngineVisibility,
    UpdateCommunitySttEngineRequest,
    SttIntegrationListResponse,
    SttIntegrationRetrieveDiscoverableResponse,
)
```

Methods:

- <code title="post /stt_integrations">client.stt_integrations.<a href="./src/telnyx/resources/stt_integrations.py">create</a>(\*\*<a href="src/telnyx/types/stt_integration_create_params.py">params</a>) -> <a href="./src/telnyx/types/community_stt_engine.py">CommunitySttEngine</a></code>
- <code title="get /stt_integrations/{id}">client.stt_integrations.<a href="./src/telnyx/resources/stt_integrations.py">retrieve</a>(id) -> <a href="./src/telnyx/types/community_stt_engine.py">CommunitySttEngine</a></code>
- <code title="patch /stt_integrations/{id}">client.stt_integrations.<a href="./src/telnyx/resources/stt_integrations.py">update</a>(id, \*\*<a href="src/telnyx/types/stt_integration_update_params.py">params</a>) -> <a href="./src/telnyx/types/community_stt_engine.py">CommunitySttEngine</a></code>
- <code title="get /stt_integrations">client.stt_integrations.<a href="./src/telnyx/resources/stt_integrations.py">list</a>(\*\*<a href="src/telnyx/types/stt_integration_list_params.py">params</a>) -> <a href="./src/telnyx/types/stt_integration_list_response.py">SttIntegrationListResponse</a></code>
- <code title="delete /stt_integrations/{id}">client.stt_integrations.<a href="./src/telnyx/resources/stt_integrations.py">delete</a>(id) -> None</code>
- <code title="post /stt_integrations/{id}/disable">client.stt_integrations.<a href="./src/telnyx/resources/stt_integrations.py">disable</a>(id) -> <a href="./src/telnyx/types/community_stt_engine.py">CommunitySttEngine</a></code>
- <code title="post /stt_integrations/{id}/enable">client.stt_integrations.<a href="./src/telnyx/resources/stt_integrations.py">enable</a>(id) -> <a href="./src/telnyx/types/community_stt_engine.py">CommunitySttEngine</a></code>
- <code title="put /stt_integrations/{id}">client.stt_integrations.<a href="./src/telnyx/resources/stt_integrations.py">replace</a>(id, \*\*<a href="src/telnyx/types/stt_integration_replace_params.py">params</a>) -> <a href="./src/telnyx/types/community_stt_engine.py">CommunitySttEngine</a></code>
- <code title="get /stt_integrations/discoverable">client.stt_integrations.<a href="./src/telnyx/resources/stt_integrations.py">retrieve_discoverable</a>(\*\*<a href="src/telnyx/types/stt_integration_retrieve_discoverable_params.py">params</a>) -> <a href="./src/telnyx/types/stt_integration_retrieve_discoverable_response.py">SttIntegrationRetrieveDiscoverableResponse</a></code>

# AudioWatermarkDetections

Types:

```python
from telnyx.types import AudioWatermarkDetectionCreateResponse
```

Methods:

- <code title="post /audio_watermark_detections">client.audio_watermark_detections.<a href="./src/telnyx/resources/audio_watermark_detections.py">create</a>(\*\*<a href="src/telnyx/types/audio_watermark_detection_create_params.py">params</a>) -> <a href="./src/telnyx/types/audio_watermark_detection_create_response.py">AudioWatermarkDetectionCreateResponse</a></code>

# AgentRepos

Types:

```python
from telnyx.types import Envelope, AgentRepoRetrieveEventsResponse
```

Methods:

- <code title="get /agent_repos/events">client.agent_repos.<a href="./src/telnyx/resources/agent_repos/agent_repos.py">retrieve_events</a>(\*\*<a href="src/telnyx/types/agent_repo_retrieve_events_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repo_retrieve_events_response.py">AgentRepoRetrieveEventsResponse</a></code>

## Maintenance

Types:

```python
from telnyx.types.agent_repos import MaintenanceSweepResponse
```

Methods:

- <code title="post /agent_repos/maintenance/sweep">client.agent_repos.maintenance.<a href="./src/telnyx/resources/agent_repos/maintenance.py">sweep</a>() -> <a href="./src/telnyx/types/agent_repos/maintenance_sweep_response.py">MaintenanceSweepResponse</a></code>

## Namespaces

Types:

```python
from telnyx.types.agent_repos import (
    NamespaceCreateResponse,
    NamespaceRetrieveResponse,
    NamespaceListResponse,
)
```

Methods:

- <code title="post /agent_repos/namespaces">client.agent_repos.namespaces.<a href="./src/telnyx/resources/agent_repos/namespaces/namespaces.py">create</a>(\*\*<a href="src/telnyx/types/agent_repos/namespace_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespace_create_response.py">NamespaceCreateResponse</a></code>
- <code title="get /agent_repos/namespaces/{namespace}">client.agent_repos.namespaces.<a href="./src/telnyx/resources/agent_repos/namespaces/namespaces.py">retrieve</a>(namespace) -> <a href="./src/telnyx/types/agent_repos/namespace_retrieve_response.py">NamespaceRetrieveResponse</a></code>
- <code title="get /agent_repos/namespaces">client.agent_repos.namespaces.<a href="./src/telnyx/resources/agent_repos/namespaces/namespaces.py">list</a>(\*\*<a href="src/telnyx/types/agent_repos/namespace_list_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespace_list_response.py">NamespaceListResponse</a></code>
- <code title="delete /agent_repos/namespaces/{namespace}">client.agent_repos.namespaces.<a href="./src/telnyx/resources/agent_repos/namespaces/namespaces.py">delete</a>(namespace) -> None</code>

### Repos

Types:

```python
from telnyx.types.agent_repos.namespaces import (
    RepoCreateResponse,
    RepoRetrieveResponse,
    RepoUpdateResponse,
    RepoListResponse,
    RepoDeleteResponse,
    RepoCommitsResponse,
    RepoCompactResponse,
    RepoForkResponse,
    RepoImportResponse,
    RepoRetrieveGetResponse,
    RepoRetrieveGet3Response,
    RepoRetrieveLogResponse,
    RepoRetrieveRefsResponse,
    RepoRetrieveTokensResponse,
)
```

Methods:

- <code title="post /agent_repos/namespaces/{namespace}/repos">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">create</a>(namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repo_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_create_response.py">RepoCreateResponse</a></code>
- <code title="get /agent_repos/namespaces/{namespace}/repos/{name}">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">retrieve</a>(name, \*, namespace) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_retrieve_response.py">RepoRetrieveResponse</a></code>
- <code title="patch /agent_repos/namespaces/{namespace}/repos/{name}">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">update</a>(name, \*, namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repo_update_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_update_response.py">RepoUpdateResponse</a></code>
- <code title="get /agent_repos/namespaces/{namespace}/repos">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">list</a>(namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repo_list_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_list_response.py">RepoListResponse</a></code>
- <code title="delete /agent_repos/namespaces/{namespace}/repos/{name}">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">delete</a>(name, \*, namespace) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_delete_response.py">RepoDeleteResponse</a></code>
- <code title="post /agent_repos/namespaces/{namespace}/repos/{name}/commits">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">commits</a>(name, \*, namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repo_commits_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_commits_response.py">RepoCommitsResponse</a></code>
- <code title="post /agent_repos/namespaces/{namespace}/repos/{name}/compact">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">compact</a>(name, \*, namespace) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_compact_response.py">RepoCompactResponse</a></code>
- <code title="post /agent_repos/namespaces/{namespace}/repos/{name}/fork">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">fork</a>(path_name, \*, namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repo_fork_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_fork_response.py">RepoForkResponse</a></code>
- <code title="post /agent_repos/namespaces/{namespace}/repos/{name}/import">client.agent*repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">import*</a>(name, \*, namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repo_import_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_import_response.py">RepoImportResponse</a></code>
- <code title="get /agent_repos/namespaces/{namespace}/repos/{name}/blob/{hash}">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">retrieve_blob</a>(hash, \*, namespace, name) -> BinaryAPIResponse</code>
- <code title="get /agent_repos/namespaces/{namespace}/repos/{name}/file">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">retrieve_file</a>(name, \*, namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repo_retrieve_file_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /agent_repos/namespaces/{namespace}/repos/{name}/commit/{hash}">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">retrieve_get</a>(hash, \*, namespace, name) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_retrieve_get_response.py">RepoRetrieveGetResponse</a></code>
- <code title="get /agent_repos/namespaces/{namespace}/repos/{name}/tree/{hash}">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">retrieve_get_3</a>(hash, \*, namespace, name) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_retrieve_get_3_response.py">RepoRetrieveGet3Response</a></code>
- <code title="get /agent_repos/namespaces/{namespace}/repos/{name}/log">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">retrieve_log</a>(name, \*, namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repo_retrieve_log_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_retrieve_log_response.py">RepoRetrieveLogResponse</a></code>
- <code title="get /agent_repos/namespaces/{namespace}/repos/{name}/raw/{ref}/{path}">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">retrieve_raw</a>(name, \*, namespace, ref, path) -> BinaryAPIResponse</code>
- <code title="get /agent_repos/namespaces/{namespace}/repos/{name}/refs">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">retrieve_refs</a>(name, \*, namespace) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_retrieve_refs_response.py">RepoRetrieveRefsResponse</a></code>
- <code title="get /agent_repos/namespaces/{namespace}/repos/{name}/tokens">client.agent_repos.namespaces.repos.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/repos.py">retrieve_tokens</a>(name, \*, namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repo_retrieve_tokens_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/repo_retrieve_tokens_response.py">RepoRetrieveTokensResponse</a></code>

#### Branches

Types:

```python
from telnyx.types.agent_repos.namespaces.repos import BranchCreateResponse
```

Methods:

- <code title="post /agent_repos/namespaces/{namespace}/repos/{name}/branches">client.agent_repos.namespaces.repos.branches.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/branches.py">create</a>(path_name, \*, namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/repos/branch_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/repos/branch_create_response.py">BranchCreateResponse</a></code>
- <code title="delete /agent_repos/namespaces/{namespace}/repos/{name}/branches/{branch}">client.agent_repos.namespaces.repos.branches.<a href="./src/telnyx/resources/agent_repos/namespaces/repos/branches.py">delete</a>(branch, \*, namespace, name) -> None</code>

### Tokens

Types:

```python
from telnyx.types.agent_repos.namespaces import TokenCreateResponse, TokenDeleteResponse
```

Methods:

- <code title="post /agent_repos/namespaces/{namespace}/tokens">client.agent_repos.namespaces.tokens.<a href="./src/telnyx/resources/agent_repos/namespaces/tokens.py">create</a>(namespace, \*\*<a href="src/telnyx/types/agent_repos/namespaces/token_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/namespaces/token_create_response.py">TokenCreateResponse</a></code>
- <code title="delete /agent_repos/namespaces/{namespace}/tokens/{id}">client.agent_repos.namespaces.tokens.<a href="./src/telnyx/resources/agent_repos/namespaces/tokens.py">delete</a>(id, \*, namespace) -> <a href="./src/telnyx/types/agent_repos/namespaces/token_delete_response.py">TokenDeleteResponse</a></code>

## Storage

Types:

```python
from telnyx.types.agent_repos import StorageCreateResponse, StorageListResponse
```

Methods:

- <code title="put /agent_repos/storage">client.agent_repos.storage.<a href="./src/telnyx/resources/agent_repos/storage.py">create</a>(\*\*<a href="src/telnyx/types/agent_repos/storage_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/storage_create_response.py">StorageCreateResponse</a></code>
- <code title="get /agent_repos/storage">client.agent_repos.storage.<a href="./src/telnyx/resources/agent_repos/storage.py">list</a>() -> <a href="./src/telnyx/types/agent_repos/storage_list_response.py">StorageListResponse</a></code>
- <code title="delete /agent_repos/storage">client.agent_repos.storage.<a href="./src/telnyx/resources/agent_repos/storage.py">delete_all</a>() -> None</code>

## Usage

Types:

```python
from telnyx.types.agent_repos import UsageListResponse, UsageRetrieveOperationsResponse
```

Methods:

- <code title="get /agent_repos/usage">client.agent_repos.usage.<a href="./src/telnyx/resources/agent_repos/usage.py">list</a>() -> <a href="./src/telnyx/types/agent_repos/usage_list_response.py">UsageListResponse</a></code>
- <code title="get /agent_repos/usage/operations">client.agent_repos.usage.<a href="./src/telnyx/resources/agent_repos/usage.py">retrieve_operations</a>(\*\*<a href="src/telnyx/types/agent_repos/usage_retrieve_operations_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/usage_retrieve_operations_response.py">UsageRetrieveOperationsResponse</a></code>

## Webhook

Types:

```python
from telnyx.types.agent_repos import (
    WebhookCreateResponse,
    WebhookListResponse,
    WebhookDeliverResponse,
)
```

Methods:

- <code title="put /agent_repos/webhook">client.agent_repos.webhook.<a href="./src/telnyx/resources/agent_repos/webhook.py">create</a>(\*\*<a href="src/telnyx/types/agent_repos/webhook_create_params.py">params</a>) -> <a href="./src/telnyx/types/agent_repos/webhook_create_response.py">WebhookCreateResponse</a></code>
- <code title="get /agent_repos/webhook">client.agent_repos.webhook.<a href="./src/telnyx/resources/agent_repos/webhook.py">list</a>() -> <a href="./src/telnyx/types/agent_repos/webhook_list_response.py">WebhookListResponse</a></code>
- <code title="delete /agent_repos/webhook">client.agent_repos.webhook.<a href="./src/telnyx/resources/agent_repos/webhook.py">delete_all</a>() -> None</code>
- <code title="post /agent_repos/webhook/deliver">client.agent_repos.webhook.<a href="./src/telnyx/resources/agent_repos/webhook.py">deliver</a>() -> <a href="./src/telnyx/types/agent_repos/webhook_deliver_response.py">WebhookDeliverResponse</a></code>

# MeetingBotLoginGroups

Types:

```python
from telnyx.types import (
    MeetingBotLoginGroup,
    MeetingBotLoginGroupResponse,
    MeetingBotLoginGroupListResponse,
)
```

Methods:

- <code title="post /meeting_bot_login_groups">client.meeting_bot_login_groups.<a href="./src/telnyx/resources/meeting_bot_login_groups/meeting_bot_login_groups.py">create</a>(\*\*<a href="src/telnyx/types/meeting_bot_login_group_create_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_bot_login_group_response.py">MeetingBotLoginGroupResponse</a></code>
- <code title="get /meeting_bot_login_groups/{id}">client.meeting_bot_login_groups.<a href="./src/telnyx/resources/meeting_bot_login_groups/meeting_bot_login_groups.py">retrieve</a>(id) -> <a href="./src/telnyx/types/meeting_bot_login_group_response.py">MeetingBotLoginGroupResponse</a></code>
- <code title="get /meeting_bot_login_groups">client.meeting_bot_login_groups.<a href="./src/telnyx/resources/meeting_bot_login_groups/meeting_bot_login_groups.py">list</a>() -> <a href="./src/telnyx/types/meeting_bot_login_group_list_response.py">MeetingBotLoginGroupListResponse</a></code>
- <code title="delete /meeting_bot_login_groups/{id}">client.meeting_bot_login_groups.<a href="./src/telnyx/resources/meeting_bot_login_groups/meeting_bot_login_groups.py">delete</a>(id) -> None</code>

## Logins

Types:

```python
from telnyx.types.meeting_bot_login_groups import MeetingBotLogin, LoginCreateResponse
```

Methods:

- <code title="post /meeting_bot_login_groups/{id}/logins">client.meeting_bot_login_groups.logins.<a href="./src/telnyx/resources/meeting_bot_login_groups/logins.py">create</a>(id, \*\*<a href="src/telnyx/types/meeting_bot_login_groups/login_create_params.py">params</a>) -> <a href="./src/telnyx/types/meeting_bot_login_groups/login_create_response.py">LoginCreateResponse</a></code>
- <code title="delete /meeting_bot_login_groups/{id}/logins/{login_id}">client.meeting_bot_login_groups.logins.<a href="./src/telnyx/resources/meeting_bot_login_groups/logins.py">delete</a>(login_id, \*, id) -> None</code>

# VoiceSamples

Types:

```python
from telnyx.types import VoiceSampleData, VoiceSampleResponse, VoiceSampleRetrieveReferenceResponse
```

Methods:

- <code title="post /voice_samples">client.voice_samples.<a href="./src/telnyx/resources/voice_samples.py">create</a>(\*\*<a href="src/telnyx/types/voice_sample_create_params.py">params</a>) -> <a href="./src/telnyx/types/voice_sample_response.py">VoiceSampleResponse</a></code>
- <code title="get /voice_samples/{id}">client.voice_samples.<a href="./src/telnyx/resources/voice_samples.py">retrieve</a>(id) -> <a href="./src/telnyx/types/voice_sample_response.py">VoiceSampleResponse</a></code>
- <code title="get /voice_samples">client.voice_samples.<a href="./src/telnyx/resources/voice_samples.py">list</a>(\*\*<a href="src/telnyx/types/voice_sample_list_params.py">params</a>) -> <a href="./src/telnyx/types/voice_sample_data.py">SyncDefaultFlatPagination[VoiceSampleData]</a></code>
- <code title="delete /voice_samples/{id}">client.voice_samples.<a href="./src/telnyx/resources/voice_samples.py">delete</a>(id) -> None</code>
- <code title="post /voice_samples/from_clone">client.voice_samples.<a href="./src/telnyx/resources/voice_samples.py">from_clone</a>(\*\*<a href="src/telnyx/types/voice_sample_from_clone_params.py">params</a>) -> <a href="./src/telnyx/types/voice_sample_response.py">VoiceSampleResponse</a></code>
- <code title="get /voice_samples/{id}/audio">client.voice_samples.<a href="./src/telnyx/resources/voice_samples.py">retrieve_audio</a>(id, \*\*<a href="src/telnyx/types/voice_sample_retrieve_audio_params.py">params</a>) -> BinaryAPIResponse</code>
- <code title="get /voice_samples/{id}/reference">client.voice_samples.<a href="./src/telnyx/resources/voice_samples.py">retrieve_reference</a>(id, \*\*<a href="src/telnyx/types/voice_sample_retrieve_reference_params.py">params</a>) -> <a href="./src/telnyx/types/voice_sample_retrieve_reference_response.py">VoiceSampleRetrieveReferenceResponse</a></code>
