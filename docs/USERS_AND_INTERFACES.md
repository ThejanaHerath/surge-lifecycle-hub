# Users and interfaces

Use this page to start wireframes and review coverage across the six product user groups. The user needs come from the [Scenario 04 brief and team proposal](SCENARIO_04.md). The screen names and layouts are design proposals. Confirm detailed permissions and record boundaries in [EDELP-15](https://t12thejana.atlassian.net/browse/EDELP-15) and use Jira for approved story criteria.

## Product users

| User | What they need to do | Screens to sketch | Record or action boundary |
| --- | --- | --- | --- |
| HR personnel | Register hires, find records, and record role, team, manager, leave, and exit changes | Employee directory, employee detail, register new hire, and lifecycle change forms | Sprint 1 hire form and submission are HR-only. Later workflows follow the agreed employee access policy. |
| IT / platform administrator | Configure connector rules, see which actions succeeded, and recover failures | Connector settings, event monitor, and event detail with retry and replay controls | Show the event, target platform, outcome, and action scope before recovery. Apply the agreed connector permissions. |
| Security and audit personnel | Verify who had access, what changed, and when | Audit search and access change detail | Design a review view under the agreed audit policy. |
| Department manager | See managed platform access for members of their team | Team access list and team member access detail | Limit visible employee records to the manager's team. |
| Employee | View their own record and assigned platform accounts and access | My profile and My access | Limit records to the signed-in employee. |
| Payroll administrator | Maintain payroll inputs, finalize a monthly run, and view payslips and history | Payroll profiles and pay inputs, monthly run, run history, and payslip detail | Limit payroll functions and data to authorized users under the approved policy. |

## Proposal personas

- **Nadeesha Perera, fictional HR officer.** She coordinates onboarding, transfers, and exits at a mid-sized firm. Spreadsheets and separate IT requests obscure progress. She needs to record a hire once and confirm access is ready before the start date.
- **Kavindu Silva, fictional IT / platform administrator.** He manages staff access and supports connectors. Separate logs make it difficult to see which actions already succeeded. He needs to identify a failed action, see whether it can be safely retried, and verify the outcome.

## Sprint 1 screens and states

| Screen | What the wireframe should show | Jira |
| --- | --- | --- |
| Sign in (`/login`) | Work email and password, required and malformed input feedback, pending submission, and one generic error for an unknown email or incorrect password | [EDELP-3](https://t12thejana.atlassian.net/browse/EDELP-3) |
| Hub (`/hub`) | One signed-in landing screen, sign-out, and two navigation variants showing how HR and another recognized role differ. Only HR sees the hire action. | [EDELP-3](https://t12thejana.atlassian.net/browse/EDELP-3) |
| Register new hire (`/hub/hires/new`) | Name, work email, role, team, and start date. Cover input errors, duplicate email, pending save, save failure, and success after both records commit. The BA confirms detailed field formats and feedback. | [EDELP-10](https://t12thejana.atlassian.net/browse/EDELP-10) and [EDELP-13](https://t12thejana.atlassian.net/browse/EDELP-13) |
| Restricted access | A signed-out browser visit returns to sign-in. A signed-in non-HR visit to the hire page receives a 403. Use the route table for API behavior and server checks. | [Sprint 1 route access](REQUIREMENTS.md#sprint-1-route-access) |

Treat the hire form's role field as an employee record input. The operator's permission to register a hire comes from their signed-in hub role.

## Design review and handoff

Prepare the sign-in, hub, and hire flows at implementation detail for Sprint 1. Sketch the remaining role journeys at overview level so the team can agree on navigation and responsibilities before later work. In each design, label the role, task, linked story, applicable access boundary, and key states. Show keyboard focus, useful field errors, and status feedback without relying on color alone.

BA checks the flows against the scenario and Jira. Developer checks them against the route, permissions, and data contracts. QA uses the agreed states and the [test plan](TEST_PLAN.md) to derive observable cases. Scrum Master tracks review decisions and blockers in Jira. Use the [shared handoff format](../agents/HANDOFFS.md).
