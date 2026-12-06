# Requirements

## Sprint 1

| Jira story | Observable result |
| --- | --- |
| [EDELP-3 — Login](https://t12thejana.atlassian.net/browse/EDELP-3) | A test user can sign in and sign out. The server denies access to HR-only hire operations for a signed-in non-HR user. Confirm final role and navigation rules on the Jira issue. |
| [EDELP-10 — Register New Hire](https://t12thejana.atlassian.net/browse/EDELP-10) | An authorized HR user submits valid details and saves one employee and one `EmployeeHired` event. Duplicate emails cannot create another hire or event. If the write fails, roll back both records. Confirm the field list and validation rules on the Jira issue. |

Use EDELP-11, EDELP-13, and EDELP-14 to resolve Sprint 1 requirements before implementation.

## Later scope

Support role, manager, team, leave, and exit changes. Route relevant events to connectors for access grants and revocation. Support an inbound connector pilot with field ownership rules, per-connector outcomes, targeted retry, selected replay, audit history, and role-appropriate access views. Demonstrate a basic monthly payroll run with inputs, calculations, an on-screen payslip, and history.

Prove the mock event path with duplicate and out-of-order delivery. Evaluate GitHub as the first real connector. The roadmap puts Microsoft 365 feasibility after the first connector, if time permits.
