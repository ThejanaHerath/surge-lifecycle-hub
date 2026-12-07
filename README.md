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

Application code belongs in `src/` and verification code in `tests/`.

## Run the EDELP-3 login flow

Use Python 3.12 and PostgreSQL 14 or later. Create a local PostgreSQL database owned by a development database user. Give that user permission to create databases on the local instance if you plan to run Django's test suite. The runner creates and removes its own test database.

From the repository root in PowerShell 7, install the dependencies and configure the local process. Replace `surge_dev` with your database and account names if they differ. Set `SURGE_DB_HOST` and `SURGE_DB_PORT` if PostgreSQL uses a different host or port from `127.0.0.1:5432`.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:DJANGO_SECRET_KEY = .\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(50))"
$env:DJANGO_DEBUG = '1'
$env:SURGE_DB_NAME = 'surge_dev'
$env:SURGE_DB_USER = 'surge_dev'
$env:SURGE_DB_PASSWORD = Read-Host -MaskInput 'Local database password'
.\.venv\Scripts\python.exe src/manage.py migrate
```

On macOS or Linux, use `.venv/bin/python` and set the same environment variables in your shell. Set `DJANGO_ALLOWED_HOSTS` to a comma-separated list if your development or test host differs from `localhost` or `127.0.0.1`. Keep `DJANGO_DEBUG` unset on shared HTTPS instances so session and CSRF cookies require HTTPS.

Choose two passwords locally and seed the synthetic QA accounts. The command can be rerun to refresh the passwords and role assignments.

```powershell
$env:SURGE_HR_TEST_PASSWORD = Read-Host -MaskInput 'Synthetic HR password'
$env:SURGE_EMPLOYEE_TEST_PASSWORD = Read-Host -MaskInput 'Synthetic employee password'
.\.venv\Scripts\python.exe src/manage.py seed_login_test_users
.\.venv\Scripts\python.exe src/manage.py runserver
```

Open [the local sign-in page](http://127.0.0.1:8000/login). Use `hr@surge.example` for the HR account and `employee@surge.example` for the employee account. Use the passwords you set when seeding. The HR account can open the hire form and reach required-field validation. Detailed hire validation and saving the employee and event are tracked in [EDELP-10](https://t12thejana.atlassian.net/browse/EDELP-10).

```powershell
.\.venv\Scripts\python.exe src/manage.py check
.\.venv\Scripts\python.exe src/manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe src/manage.py test tests
```

Authentication uses email-based Django users and database-backed sessions. The server reads the current role from Django groups on protected requests. The recognized Sprint 1 group names are `hr`, `employee`, `manager`, `it-admin`, `security-audit`, and `payroll-admin`. Assign one recognized group per hub account. [EDELP-15](https://t12thejana.atlassian.net/browse/EDELP-15) covers permissions beyond the Sprint 1 routes.
