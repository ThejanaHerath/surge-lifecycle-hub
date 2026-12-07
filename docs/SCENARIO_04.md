# Scenario 04 — Event-driven employee lifecycle hub

The [original Surge Global brief](sources/surge-scenario-04.pdf) is page 5 of the Project Scenarios PDF. The group proposal applies the brief to a working web application for COMP50074.

## Client brief

HR teams currently repeat the same employee update across separate systems. A hire can wait for accounts, a team move can leave outdated permissions in place, and a departing employee can retain access. The hub holds the core employee record and publishes lifecycle events for hires, role and manager changes, team moves, leave starts, and exits.

Connectors subscribe to relevant events and carry out actions such as provisioning accounts, changing group membership, or revoking access. Authorized changes from connected platforms can also arrive as events. Administrators need a per-event view of platform outcomes and controls to retry a failure or replay a selected event.

## Team proposal and demo scope

| Area | Team scope |
| --- | --- |
| Employee records | HR registers hires and records lifecycle changes. Save each change with its versioned event. |
| Platform access | Prove grant and revocation with a reusable connector. Use a mock to prove delivery and recovery. Evaluate GitHub first for a real integration with approved test access and Microsoft 365 if feasible. |
| Inbound sync | Demonstrate one inbound event. Check which system owns each affected field and show the outcome. |
| Recovery and audit | Show delivery results and failures by event and connector. Demonstrate a targeted retry and a timestamped audit trail. The roadmap also tracks selected replay. |
| Payroll | Use hire and exit events to create or update payroll profiles. Demonstrate base pay, allowances, deductions, net pay, one monthly run, payslips, and history. |
| Security | Protect employee and payroll data with sign-in, server-side permissions, input validation, and an OWASP-guided review. Use synthetic records for demonstrations. |

The client brief names HR, IT/platform administrators, security and audit personnel, managers, and employees. The team proposal adds payroll administrators for the payroll workflow. See the [user roles and proposed interfaces](USERS_AND_INTERFACES.md).

## Design questions from the brief

- Which system owns each field, and what happens when a connected platform tries to change it?
- How does a repeated delivery preserve the outcome of one delivery? How does a late event preserve the result of a newer change, such as an exit?
- Where does failed work wait during a platform outage, what can administrators see, and which operations can they retry or replay?
- How can the team add a connector or evolve an event schema while existing subscribers continue to work?
- Which integration scenarios can be demonstrated safely with mocks, and which need an approved test environment?

## Sprint 1 starting point

Sprint 1 covers [EDELP-3 Login](https://t12thejana.atlassian.net/browse/EDELP-3) and [EDELP-10 Register New Hire](https://t12thejana.atlassian.net/browse/EDELP-10). The demo is an HR user signing in and registering a hire, with one employee and one `EmployeeHired` event stored together. Use the [requirements](REQUIREMENTS.md) and Jira for task criteria, the [decision log](DECISIONS.md) for open decisions, and the [sprint plan](SPRINT_PLAN.md) for later demonstrations.
