# Surge Lifecycle Hub

Surge Global Scenario 04 (COMP50074) is an event-driven web application for managing employee lifecycle changes. The hub owns the core employee record, records changes as events, and coordinates access updates across connected platforms. See the [project context](docs/PROJECT_CONTEXT.md) for users, product scope, and terminology.

## Start here

1. Open [AGENTS.md](AGENTS.md) for the common instructions and the four role files. Open the [handoff guide](agents/HANDOFFS.md) for what agents send each other and where it goes.
2. Read the [scenario brief and proposal scope](docs/SCENARIO_04.md) and the [six user roles, personas, and proposed interfaces](docs/USERS_AND_INTERFACES.md).
3. Start with [EDELP-3 — Login](https://t12thejana.atlassian.net/browse/EDELP-3), then [EDELP-10 — Register New Hire](https://t12thejana.atlassian.net/browse/EDELP-10). The first demo target is an HR user signing in and saving exactly one employee and one `EmployeeHired` event.
4. Read the [requirements](docs/REQUIREMENTS.md) and [current decisions](docs/DECISIONS.md). Confirm approved criteria and live status on the Jira issue before working.

## Run an agent

In Codex, open this repository and ask for a named custom agent. For the first task, try `Use surge_business_analyst to check EDELP-3 and draft the Developer and QA handoff.` The definitions in `.codex/agents/` point to the same role files used by other tools.

In ChatGPT Work or Gemini, point the agent to this repository, [AGENTS.md](AGENTS.md), the relevant role file, and the Jira issue. Supply a dated issue snapshot if the agent lacks Jira access. Keep approved handoffs in Jira and link the PR or tested commit so the next agent can continue in a separate session.

## Engineering references

- [Sprint plan](docs/SPRINT_PLAN.md) for work order and checkpoints
- [Architecture](docs/ARCHITECTURE.md) for data and event boundaries
- [Test plan](docs/TEST_PLAN.md) and [security requirements](docs/SECURITY_REQUIREMENTS.md) for verification and evidence

Application code belongs in `src/` and verification code in `tests/`. The repository currently contains the project and agent setup. App implementation begins with Login.
