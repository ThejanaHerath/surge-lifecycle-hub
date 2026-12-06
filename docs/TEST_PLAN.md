# Test plan

## Sprint 1 acceptance checks

| Issue | Scenario | Expected result |
| --- | --- | --- |
| EDELP-3 | Active HR user signs in with valid credentials | A session starts with the assigned role |
| EDELP-3 | Invalid credentials | A generic error is shown and the visitor remains signed out |
| EDELP-3 | Signed-out user opens a protected route, including after sign-out | The request is redirected or denied and the former session provides no restricted access |
| EDELP-3 / EDELP-10 | Signed-in non-HR user opens the hire form and submits a hire request | Both are denied by the server and neither record is created |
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
