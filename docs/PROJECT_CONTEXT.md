# Project context

Surge Global Scenario 04 asks for a working Event-Driven Employee Lifecycle Hub. Employees' records and access are currently handled separately across platforms such as email, collaboration, source control, and payroll. Manual changes delay onboarding, leave access out of sync, and make failures hard to trace.

The hub keeps the core employee record. An approved lifecycle change is saved with an event. Downstream connectors process the events relevant to them, apply configured actions, and report outcomes. Administrators see what happened and can recover a failed action. A single inbound pilot demonstrates that authorized external changes can update platform-owned fields while the hub protects fields it owns.

## Users and responsibilities

The hub serves HR, IT and platform administrators, security and audit, managers, employees, and payroll administrators. See [user roles, personas, and proposed interfaces](USERS_AND_INTERFACES.md) for their workflows, record boundaries, and Sprint 1 screen states.

## What the demonstration needs to show

Sprint 1 demonstrates sign-in, HR-only hire registration, and an atomic employee and event save. The full build should demonstrate hire to access grant, lifecycle changes, exit to revocation, recovery and audit, one inbound ownership decision, and one monthly payroll run with a payslip. Prove event delivery with a mock first and evaluate GitHub with an approved test organization or sandbox. See [EDELP-47](https://t12thejana.atlassian.net/browse/EDELP-47) for real integration and mock fallback, and [EDELP-80](https://t12thejana.atlassian.net/browse/EDELP-80) for final acceptance.

## Where to look for decisions

The [scenario brief and proposal scope](SCENARIO_04.md) describe the product and link to the original Scenario 04 page. The [sprint plan](SPRINT_PLAN.md) sequences the work. Jira holds current scope, criteria, assignments, and progress. This repository holds the implementation context, [technical decisions](DECISIONS.md), role instructions, and GitHub review evidence. The application connectors above are part of the product. GitHub and Jira are also the channels the project team uses to build it.
