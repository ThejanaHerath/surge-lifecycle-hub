# Decision log

| Status | Decision or question | Where to check |
| --- | --- | --- |
| Roadmap | Sprint 1 covers Login and Register New Hire | EDELP-3 and EDELP-10 |
| Jira criteria | A valid hire commits an employee and one `EmployeeHired` event together | EDELP-10 |
| Roadmap | Prove mock routing and duplicate handling before real access changes | EDELP-19, EDELP-38, and EDELP-22 |
| Roadmap | Evaluate GitHub as the first real connector and document feasibility by 18 Dec | EDELP-47 |
| Recorded 6 Dec 2026 | Sign in with work email and password. Successful sign-in opens `/hub`. Signed-out visits to protected pages and completed sign-outs go to `/login`. | BA, [EDELP-11](https://t12thejana.atlassian.net/browse/EDELP-11) and [EDELP-3](https://t12thejana.atlassian.net/browse/EDELP-3) |
| Recorded 6 Dec 2026 | HR and other signed-in roles can open `/hub`. The hire form and submission endpoint are HR-only. See the [Sprint 1 route table](REQUIREMENTS.md#sprint-1-route-access) for redirects and denials. | BA, [EDELP-14](https://t12thejana.atlassian.net/browse/EDELP-14) and [EDELP-3](https://t12thejana.atlassian.net/browse/EDELP-3) |
| Open | Final validation formats, allowed values, and feedback for hire fields | BA, [EDELP-13](https://t12thejana.atlassian.net/browse/EDELP-13) |
| Approved 6 Dec 2026 | Django 5.2 LTS and PostgreSQL for the web app, with Django password authentication, database-backed sessions, and server-side group assignments for Login | Human developer, [EDELP-18](https://t12thejana.atlassian.net/browse/EDELP-18). See the [local setup](../README.md#run-the-edelp-3-login-flow). |
| Open | Event field types | Developer and team before the event implementation |
| Open | Client demo, handover date, and confirmed team capacity | Scrum Master and team at the 11 Dec review |

When a decision changes, record its date, owner, decision, and affected Jira issue. Link team-approved technical decisions here and put story acceptance changes on the affected Jira issue. Give Dev and QA the updated decision in the next handoff.
