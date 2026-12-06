# Agent handoffs

Agents can run in separate chats, tools, or accounts. Pass work through the same Jira issue and its linked GitHub PR so the next role can work from the current record. A statement in a private chat becomes a handoff when the operator records it in Jira or explicitly passes it to the receiving agent. Use an authorized Jira connector when one is available. Otherwise, return a paste-ready note for the operator.

## Who sends what

| From | To | Send when | Include |
| --- | --- | --- | --- |
| Business Analyst | Developer and QA | A story is ready for implementation or a criterion changes | Jira issue, numbered criteria, approved decisions, open questions and owners |
| Developer | QA | The change can be run and checked | PR, exact commit SHA, setup or seed instructions, checks run and limitations |
| QA | Developer and Scrum Master | A check fails or the tested version is ready for review | Criteria checked, tested SHA, observed results, evidence, linked defects and recommended next action |
| Scrum Master | Human issue owner and affected roles | A blocker, capacity issue, changed scope, or readiness decision needs action | Jira key, blocker or decision, impact, owner, and due date if known |

The Developer and QA can work in parallel after the BA handoff. QA can write test cases from the criteria before code is ready. If QA finds a product ambiguity, route the question to BA. If QA finds a defect, link it from the story and send it to Dev. When Dev provides a new commit, QA records which earlier evidence applies and what needs retesting. The Scrum Master reads those records when reporting progress.

## Copy-ready handoff

```text
Issue: <Jira key and link>
From → To: <role(s)>
Outcome: <ready for implementation | ready for QA | blocked | retest | ready for human review>
Criteria or decision source: <Jira section or decision link>
PR and commit: <PR URL and exact SHA, or pending>
Evidence: <commands, expected vs actual, result and links, or unverified>
Open items: <decision, blocker, or defect with impact and owner>
Next action: <one concrete action, role or person, date if known>
```

## Jira status and review

Use the existing **To Do → In Progress → Done** workflow. Use `ready-for-qa` when a runnable build and QA notes are available. Use `blocked` with a next action and owner, then clear the label when resolved. Check the issue for the latest handoff before sending another update. Keep detailed code-review discussion on the PR and link it from Jira.

The human owner closes a story when its agreed criteria pass on a shared build, the evidence identifies the commit, and the blockers affecting the demo are resolved. A missing environment or missing evidence is **unverified**. A changed commit triggers review of affected checks before completion.

## First handoff example

For [EDELP-3](https://t12thejana.atlassian.net/browse/EDELP-3), BA passes the recorded criteria plus the outcome of EDELP-11 and EDELP-14 to Dev and QA. Dev links a runnable build and SHA. QA checks HR and non-HR behavior, invalid sign-in, sign-out, and protected access. The Scrum Master reports outstanding decisions or missing evidence to the issue owner.
