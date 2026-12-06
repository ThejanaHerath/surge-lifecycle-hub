# Test plan

## Sprint 1 acceptance checks

| Issue | Scenario | Expected result |
| --- | --- | --- |
| EDELP-3 | Sign in with valid work email and password using synthetic HR and non-HR accounts | Both users reach `/hub` with a session for their assigned role. Opening `/login` while signed in redirects back to `/hub`. |
| EDELP-3 | Omit a required field or enter a malformed email | The form shows field feedback and creates no session. |
| EDELP-3 | Sign in with an unknown email or a wrong password | Both attempts show the same generic error and create no session. |
| EDELP-3 | Open `/hub` or `/hub/hires/new` and submit directly to `POST /api/hires` while signed out | Browser pages redirect to `/login`. The endpoint returns 401 and creates no employee or event records. |
| EDELP-3 / EDELP-10 | Open the hire form and submit to the hire endpoint as a signed-in non-HR user | The hire navigation is hidden. Both direct requests return 403 and create no employee or event records. |
| EDELP-3 | Sign out, then reopen a protected page | The session ends, sign-out returns the user to `/login`, and the protected page requires fresh sign-in. |
| EDELP-10 | HR submits valid hire details | One employee and one linked `EmployeeHired` event exist, with success confirmed after commit |
| EDELP-10 | Missing or invalid hire fields | Field feedback is shown and no records are created |
| EDELP-10 | The same work email is submitted again and in concurrent requests | One employee and one event in total |
| EDELP-10 | Employee write fails or event write fails | No partial record is committed and no success is shown |

The test run records its environment, fixture, criterion, tested commit, expected and observed results, and evidence link. Use **pass**, **fail**, or **unverified**. Give the next role the findings through the [handoff guide](../agents/HANDOFFS.md).

## Later checkpoints

- Check mock connector success, duplicate delivery, stale events after exit, and a failure followed by a targeted retry. Check that selected replay preserves later revocation and that outcomes can be audited.
- Verify that the inbound pilot accepts an allowed field, rejects an HR-owned change, and produces no sync loop.
- Check that repeated hire events leave one payroll profile, verify a sample payroll against manual calculations, and check duplicate finalization, payslip history, and denied payroll access.
- On [EDELP-80](https://t12thejana.atlassian.net/browse/EDELP-80), rehearse the full workflow on a fresh setup with synthetic records and link the results to the tested build.
