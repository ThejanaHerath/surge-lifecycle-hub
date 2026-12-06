# Architecture

## Sprint 1 design

1. The web app authenticates the user and establishes a session.
2. The hire endpoint checks the caller's HR permission and validates the request.
3. The employee record and `EmployeeHired` event record commit in one database transaction. A database uniqueness rule protects employee email against duplicate and concurrent submissions. The design must handle rollback if either write fails.

Use a single database transaction boundary for this first slice. The authentication provider, framework, database, accepted event fields, and versioning details still require review in the [decision log](DECISIONS.md).

## Planned event processing

The hub owns core employee fields. Sprint 2 adds durable publication, routing, a mock platform, and duplicate-delivery handling. Later sprints add ordering, grant and revoke rules, per-connector outcomes, retry, audit, and payroll. An older event or replay must preserve revocation from a later exit. The inbound pilot accepts an allowed external field and rejects an update to an HR-owned field.
