# Requirements

The criteria below summarize the Sprint 1 Jira stories. Use the linked issue for the approved version and its subtasks for decisions still in progress.

## EDELP-3 — Login

A hub user signs in and receives access for their assigned role.

1. Valid credentials start a session and open the hub under the assigned role.
2. Invalid credentials produce a generic error and leave the user signed out.
3. Protected routes deny signed-out access or redirect to sign-in. The server denies a signed-in non-HR user access to both the hire form and the submission endpoint.
4. Signing out invalidates the session and protects restricted pages again.

Source and open decisions are recorded in [EDELP-3](https://t12thejana.atlassian.net/browse/EDELP-3), [EDELP-11](https://t12thejana.atlassian.net/browse/EDELP-11) for inputs and destinations, and [EDELP-14](https://t12thejana.atlassian.net/browse/EDELP-14) for role access.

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
