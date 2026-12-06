# Architecture

## Sprint 1 design

1. The web app authenticates the user and establishes a session. The server checks the session and assigned role on each protected action.
2. The hire endpoint checks the caller's HR permission and validates the request. A database uniqueness rule guards against duplicate and concurrent work-email submissions.
3. The employee and `EmployeeHired` event are written in one database transaction. Successful commit releases the success response. A failed write rolls back both records.

The Sprint 1 event needs a unique event ID, employee ID, timestamp, and schema version as stated in [EDELP-10](https://t12thejana.atlassian.net/browse/EDELP-10). The wider versioned envelope adds event type and employee record revision under [EDELP-16](https://t12thejana.atlassian.net/browse/EDELP-16). Keep the API shape, field types, authentication provider, and database choices in the [decision log](DECISIONS.md) once agreed.

## Delivery and recovery design

```mermaid
flowchart LR
    Hub[Employee hub] --> Store[Employee and event store]
    Store --> Worker[Event worker]
    Worker --> Adapter[Platform adapter]
    Adapter --> Outcome[Outcome and audit]
```

| Boundary | Expected behavior |
| --- | --- |
| Event worker | Publish committed events to matching subscribers. Keep pending work available after a restart. Document supported schema versions. |
| Connector contract | Route by subscribed event and action. Normalize success, retryable failure, and permanent failure. Save an external correlation reference when available. |
| Duplicate and ordering controls | Repeated delivery must preserve the result of a single delivery. An old event or replay must preserve a revocation made by a later exit. |
| Inbound pilot | Verify source identity and payload, deduplicate delivery, accept only approved platform-owned fields, record rejected fields or changes, and prevent a sync loop. |
| Recovery and payroll | Show the outcome per event and connector. Target retries and selected replay. Use committed hire and exit events to create or update one payroll profile. |

Prove delivery, duplicate handling, and recovery with the mock adapter. Evaluate the GitHub integration separately under [EDELP-47](https://t12thejana.atlassian.net/browse/EDELP-47) using approved test access. The code repository and the connector's test target serve different purposes.
