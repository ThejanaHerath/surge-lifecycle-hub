# Project context

Surge Global Scenario 04 asks for a working Event-Driven Employee Lifecycle Hub. Employees' records and access are currently handled separately across platforms such as email, collaboration, source control, and payroll. Manual changes delay onboarding, leave access out of sync, and make failures hard to trace.

The hub keeps the core employee record. An approved lifecycle change is saved with an event. Downstream connectors process the events relevant to them, apply configured actions, and report outcomes. Administrators see what happened and can recover a failed action. A single inbound pilot demonstrates that authorized external changes can update platform-owned fields while the hub protects fields it owns.

## Users and responsibilities

| User | Job in the hub |
| --- | --- |
| HR | Register hires and record role, team, manager, leave, and exit changes |
| IT and platform admins | Configure connector rules, inspect outcomes, retry failures, and replay selected events |
| Security and audit | Trace which access changed, when, and why |
| Managers | View their team's managed platform access |
| Employees | View their own record and assigned platform accounts |
| Payroll admins | Maintain pay inputs, finalize a monthly run, and view payslips and history |

## What the demonstration needs to show

Sprint 1 demonstrates sign-in, HR-only hire registration, and an atomic employee and event save. The full build should demonstrate hire to access grant, lifecycle changes, exit to revocation, recovery and audit, one inbound ownership decision, and one monthly payroll run with a payslip. Prove event delivery with a mock first and evaluate GitHub with an approved test organization or sandbox. See [EDELP-47](https://t12thejana.atlassian.net/browse/EDELP-47) for real integration and mock fallback, and [EDELP-80](https://t12thejana.atlassian.net/browse/EDELP-80) for final acceptance.

## Where to look for decisions

The scope is based on the Surge Project Scenarios brief (Scenario 04, p. 5), the team proposal, and the revised sprint roadmap. Jira holds current scope, criteria, assignments, and progress. This repository holds the implementation context, [technical decisions](DECISIONS.md), role instructions, and GitHub review evidence. The application connectors above are part of the product. GitHub and Jira are also the channels the project team uses to build it.
