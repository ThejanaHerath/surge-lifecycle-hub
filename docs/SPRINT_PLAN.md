# Sprint plan

The revised roadmap uses the EDELP Jira board and five sprints with weekly checkpoints. These are planning dates except for the assessment deadlines shown below. Use Jira for live commitments, assignments, and progress.

| Sprint | Window | Build order and checkpoint |
| --- | --- | --- |
| 1 | 7–11 Dec 2026 | **EDELP-3** Login, then **EDELP-10** Register New Hire. On 11 Dec, demo HR sign-in and one hire plus one stored event. QA verifies sign-out, denied non-HR access, duplicate email, and rollback. |
| 2 | 14–24 Dec 2026 | Repeatable setup and shared access policy (EDELP-12, 15), then durable publication (16), connector routing, mock, and duplicates (19, 38, 22). On 18 Dec, a teammate runs the app and worker and the team records real GitHub test access or the reason to use the mock. On 24 Dec, two deliveries produce one mock account and a recorded outcome. |
| 3 | 28 Dec 2026–8 Jan 2027 | Directory and exit (EDELP-20, 35), then event ordering and admin rules (33, 41) before grant/revoke (47). Follow with outcomes, retry, audit (46, 49, 55), and payroll profiles (57). On 31 Dec, demo exit revocation and stale-event handling. On 8 Jan, demo a traced retry and hire/exit updates to one payroll profile. |
| 4 | 11–15 Jan 2027 | Complete the agreed feature scope with pay inputs, monthly runs, and payslips (EDELP-62, 71, 74). QA checks the calculations, duplicate finalization, and denied payroll access. Proposed feature cutoff is 15 Jan. |
| 5 | 18–22 Jan 2027 | Security review and end-to-end acceptance (EDELP-70, 80), blocker fixes, retest, and rehearsal. Internal release review is 22 Jan. |

## Work to size at the first review

| Work | Placement in the roadmap |
| --- | --- |
| Team, role, manager, and leave changes (EDELP-25, 26, 29, 30) | Sprint 3 or 4 once the directory and event path work |
| Inbound pilot (EDELP-40) | Sprint 3 or 4 after routing and duplicate handling, required for final demo |
| Access reconciliation and views (EDELP-43, 52, 61, 64) | Sprint 4 after lifecycle events, access policy, and recorded outcomes |
| Selected replay (EDELP-56) | Sprint 4 after targeted retry and ordering |
| Microsoft 365 feasibility (EDELP-51) | After the first connector, if capacity permits |

## Capacity and evidence

At 20 development hours per week over six build weeks, the roadmap sets aside 24 hours for fixes and leaves 96 hours for planned work. Its 121-hour estimate leaves a 25-hour gap before sizing connector configuration or allowing for holidays. Confirm real capacity at the 11 December review and take scope, staffing, or date changes to the team for decision.

Post sprint status, blockers and owners, actual hours, remaining estimates, and linked QA evidence in Jira. The [handoff guide](../agents/HANDOFFS.md) defines readiness and completion. Save a scope snapshot, test results, and short demo after each review.

The group report is due 25 January 2027 and the individual report is due 1 February 2027. The client demo and software handover dates still need confirmation.
