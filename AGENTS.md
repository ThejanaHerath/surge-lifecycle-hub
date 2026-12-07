# Working on Surge Lifecycle Hub

This repository is the product and engineering reference for Surge Global Scenario 04. Read the [project context](docs/PROJECT_CONTEXT.md), [scenario brief and proposal scope](docs/SCENARIO_04.md), and [user roles, personas, and interface map](docs/USERS_AND_INTERFACES.md) for shared product context. The [handoff guide](agents/HANDOFFS.md) gives the workflow and message format for all four agent roles.

## Start a task

1. Identify your assigned role and Jira issue. Open the corresponding role file below, then read the issue, its acceptance criteria, and its latest relevant handoff. Check its dependencies and the [decision log](docs/DECISIONS.md) for open decisions.
2. Use the [requirements](docs/REQUIREMENTS.md) for product scope, the [roadmap](docs/SPRINT_PLAN.md) for sequencing, and the [architecture](docs/ARCHITECTURE.md) for technical constraints. Jira provides current status and approved story criteria. If two sources disagree, cite the difference and route it to the owner before assuming a resolution.
3. Work within the assigned issue. Sprint 1 starts with EDELP-3 Login and continues with EDELP-10 Register New Hire. Use an issue branch for implementation, such as `edelp-3-login`, and link the PR in the Jira issue. Use the [test plan](docs/TEST_PLAN.md) and record the results actually observed.
4. End with the handoff for the receiving role. Use the Jira key throughout. Include the approved criteria or their source, any PR and exact commit, results or blockers, and the next action with an owner. If you have read-only or no Jira access, return the formatted handoff to the operator and state which inputs are missing.

## Role files

| Role | Instructions | Codex custom agent |
| --- | --- | --- |
| Business Analyst | [BUSINESS_ANALYST.md](agents/BUSINESS_ANALYST.md) | `surge_business_analyst` |
| Developer | [DEVELOPER.md](agents/DEVELOPER.md) | `surge_developer` |
| QA | [QA.md](agents/QA.md) | `surge_qa` |
| Scrum Master | [SCRUM_MASTER.md](agents/SCRUM_MASTER.md) | `surge_scrum_master` |

Keep code, tests, design decisions, and PR review in GitHub. Keep story status, assignments, blockers, and coordination in Jira. Team members approve requirements, changes to scope, merges, story completion, and releases. Use synthetic fixtures and follow the [security requirements](docs/SECURITY_REQUIREMENTS.md) when recording evidence in this public repository.
