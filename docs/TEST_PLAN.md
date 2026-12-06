# Test plan

## Sprint 1 acceptance checks

| Jira issue | Check | Expected evidence |
| --- | --- | --- |
| EDELP-3 | Valid sign-in, invalid sign-in, and sign-out | Correct session behavior and access after sign-out |
| EDELP-3 / EDELP-10 | Non-HR attempts the hire action | Server denies the request and creates neither record |
| EDELP-10 | HR registers a valid hire | One employee and one matching `EmployeeHired` record |
| EDELP-10 | Same email submitted again and concurrently | One employee and one event in total |
| EDELP-10 | Simulate failure of each write in the test environment | Neither record is present after rollback |

Record the test dataset, commit, actual result, and evidence link in Jira. Mark a check unverified until it runs. Use synthetic data.

## Later verification

Verify mock connector retries, duplicate deliveries, stale events after exit, inbound field ownership, and audit records. Verify payroll calculations against a manual sample, duplicate-finalization protection, and role-restricted access. Run a complete demo rehearsal on a fresh setup before internal release review.
