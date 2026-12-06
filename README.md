# Surge Lifecycle Hub

A working web application for Surge Global Scenario 04 (COMP50074). The hub keeps the core employee record, records lifecycle changes as events, and coordinates access updates across connected platforms.

## Sprint 1

- [EDELP-3 — Login](https://t12thejana.atlassian.net/browse/EDELP-3)
- [EDELP-10 — Register New Hire](https://t12thejana.atlassian.net/browse/EDELP-10)

The 11 December 2026 checkpoint is an HR user signing in and registering a hire, with exactly one employee record and one `EmployeeHired` event committed. The [sprint plan](docs/SPRINT_PLAN.md) gives the remaining checkpoints.

## Working in this repository

- Start with the [project context](docs/PROJECT_CONTEXT.md), [requirements](docs/REQUIREMENTS.md), and [working instructions](AGENTS.md).
- Record decisions and open questions in the [decision log](docs/DECISIONS.md). See [architecture](docs/ARCHITECTURE.md) for the planned implementation boundaries.
- Put application code in `src/` and verification code in `tests/`. See the [security requirements](docs/SECURITY_REQUIREMENTS.md) and [test plan](docs/TEST_PLAN.md).
- Keep stories, tasks, bugs, status, and acceptance evidence in Jira. Link pull requests and tested commits from the corresponding Jira issue.
- Use the [Developer](agents/DEVELOPER.md), [QA](agents/QA.md), [Business Analyst](agents/BUSINESS_ANALYST.md), and [Scrum Master](agents/SCRUM_MASTER.md) instructions in private pilot sessions.

This initial commit establishes the project structure and working documents. Application implementation begins with EDELP-3.
