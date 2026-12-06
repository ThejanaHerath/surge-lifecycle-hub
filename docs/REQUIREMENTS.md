# Requirements

The criteria below summarize the Sprint 1 Jira stories. Use the linked issue for the approved version and its subtasks for decisions still in progress.

## EDELP-3 — Login

A hub user signs in and receives access for their assigned role.

1. Sign-in requires work email and password. Valid credentials start a session and open `/hub` with the user's assigned role, including after a protected-page redirect.
2. Missing or malformed inputs show field feedback. An unknown email and an incorrect password show the same generic error and create no session.
3. Signed-out browser visits to protected pages redirect to `/login`. The server enforces the HR restriction on both the hire form and submission endpoint. Denied submissions create no employee records or events.
4. Signing out ends the session and returns the user to `/login`. Opening a protected page again requires a fresh sign-in.

### Sprint 1 route access

| Route or action | Signed out | Signed in as HR | Signed in with another assigned role |
| --- | --- | --- | --- |
| `GET /login` | Show sign-in form | Redirect to `/hub` | Redirect to `/hub` |
| `GET /hub` | Redirect to `/login` | Allow | Allow |
| `GET /hub/hires/new` | Redirect to `/login` | Allow and show hire navigation | Deny with 403 and hide hire navigation |
| `POST /api/hires` | Deny with 401 | Allow the request to reach hire validation | Deny with 403 |

Read the assigned role from a trusted server-side identity source. Deny protected access if the user has no recognized role. [EDELP-15](https://t12thejana.atlassian.net/browse/EDELP-15) covers broader role and record permissions.

See [EDELP-3's Jira criteria](https://t12thejana.atlassian.net/browse/EDELP-3), [EDELP-11's sign-in decision](https://t12thejana.atlassian.net/browse/EDELP-11), [EDELP-14's access decision](https://t12thejana.atlassian.net/browse/EDELP-14), and the [BA handoff for Developer and QA](https://t12thejana.atlassian.net/browse/EDELP-3?focusedCommentId=10000).

## EDELP-10 — Register New Hire

An authorized HR user registers a new hire and can confirm that the employee and hire event were stored.

1. The form captures name, work email, role, team, and start date.
2. Missing or invalid required fields and duplicate work emails are rejected. A rejected submission creates zero employee records and zero events.
3. A valid submission produces one employee record and one `EmployeeHired` event. The event includes a unique event ID, employee ID, timestamp, and schema version.
4. The hub confirms success only after both records commit. If either write fails, both roll back.

Source and validation details are tracked in [EDELP-10](https://t12thejana.atlassian.net/browse/EDELP-10) and [EDELP-13](https://t12thejana.atlassian.net/browse/EDELP-13). The story depends on Login, an employee data model, and the hire event schema.

## Later product scope

| Area | Expected behavior | Jira |
| --- | --- | --- |
| Employee lifecycle | Find employee records and record team, role, manager, leave, and exit changes | [EDELP-4](https://t12thejana.atlassian.net/browse/EDELP-4) |
| Events and ownership | Publish committed events durably. Handle duplicate and older deliveries and one inbound event with field ownership checks. | [EDELP-5](https://t12thejana.atlassian.net/browse/EDELP-5) |
| Platform access | Configure rules, prove the mock, grant and revoke managed access, and reconcile lifecycle changes | [EDELP-2](https://t12thejana.atlassian.net/browse/EDELP-2) |
| Monitoring and recovery | Show event outcomes, recover a selected failure, support selected replay, and audit access changes | [EDELP-9](https://t12thejana.atlassian.net/browse/EDELP-9) |
| Access views | Limit an employee to their own record and a manager to their team's access | [EDELP-8](https://t12thejana.atlassian.net/browse/EDELP-8) |
| Payroll | Create or update profiles from hire and exit, maintain pay inputs, finalize one monthly run, and show payslips and history | [EDELP-7](https://t12thejana.atlassian.net/browse/EDELP-7) |
| Security and demo | Provide repeatable setup with synthetic fixtures, verify authorization, and run end-to-end acceptance | [EDELP-6](https://t12thejana.atlassian.net/browse/EDELP-6) |

The [sprint plan](SPRINT_PLAN.md) gives build order. Confirm changes to scope with the team and record the outcome in Jira.
