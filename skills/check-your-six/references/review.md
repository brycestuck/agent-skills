# Review the customer's workflow

Start with a promise someone could recognize. “Each manager can export only their own location's approved hours.” Follow a normal use of that promise through the product. Who signs in? Who makes the decision? What gets saved or sent? What happens when someone changes roles?

For code, locate the promised behavior in the supplied version. Compare the policy, implementation, relevant tests, recorded results and deployment record. Use project documentation and existing defensive checks. Explain a difference in terms of the outcome it changes. Do not infer that a documented feature ran, that a passing local check applies to production, or that a setting is absent because it sits outside the repository.

Before saying “only that person” or “only that customer”, identify what ties the record to its owner. A matching display label may tell you less than a stable account or membership ID. If names can coincide or change, request an acceptance check for two different members with the same name. Until then describe exactly which examples passed.

## Choose the relevant questions

Use all seven areas to orient a project review. Go deep where a wrong assumption would matter. Group unrelated areas in a brief scope note. Avoid forcing a fixed number of findings.

| Area | What to establish | What a useful check would show |
| --- | --- | --- |
| Identity and permissions | How invitations, sign-in, roles, approval and offboarding work. Which service enforces a decision after a role changes? | A current approver can sign off. A reassigned colleague who can still view the item cannot approve it. Hiding a button alone establishes only what appears on screen. |
| Customer separation | Whose organization, account and record each action belongs to, including administrator support, exports and shared caches. | An intended customer gets the right records. A second fictional organization gets only its own, including in background output. |
| Data handling | What enters through forms, uploads or connectors. Where copies land in logs, generated documents, downloads, analytics and backups. Who can retain or remove them? | A restricted field stays out of the shared output. A role change limits future access. Explain which copies remain with recipients. |
| Agents and AI | Which inputs are untrusted, what private context the agent can read, which actions the tools permit, and where people approve consequential work. | A draft stays a draft. A downstream service enforces user authority. A change to the recipient or content requires fresh approval when policy requires that exact action. |
| Integrations and jobs | Whose account a connector uses, what it can read or write, which environment it touches, what an incoming event authorizes and what happens on retry. | An approved update happens once. A canceled request stays canceled. An unattended task honors current scope and the intended recipient. |
| Dependencies and infrastructure | Who owns maintenance, updates and credentials. What review results apply to this build, including dependency and secret-handling reports. How inputs, uploads and production settings are managed. | The release owner can connect the deployed build to its reviewed dependencies and settings. Demo services use approved test resources. No secret values are needed in a report. |
| Recovery and accountability | Who can stop a job, revoke access, explain a change or restore records and files. What survives an app rollback? | The recovery owner has a dated rehearsal for the relevant data and can explain lost work and downtime. A backup schedule alone doesn't demonstrate restoration. |

## Decisions that come up in client work

- **Public website and form.** Separate public copy from submitted details. A public landing page can be correct while the form responses need a restricted inbox, a retention decision and a named owner.
- **Leadership meeting.** A facilitator may edit decisions, a guest may read selected notes, and a recurring agenda may carry last week's items forward. Compare each audience with the generated handout and the next meeting, not just the current screen.
- **Customer dashboard.** A connector may read every customer's totals to refresh a nightly report. That authority doesn't transfer to the person opening a chart. Identify which service applies the customer's scope to saved data and exports.
- **Assistant with business tools.** When untrusted messages, private data and external communication meet (Simon Willison calls this the [lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)), consider a draft-only tool, narrower data access or independent approval of the specific action. Explain any slower handoff. A prompt asking the model to behave is not an enforced permission.

## Set a proportionate condition

For each material issue connect the rule, the observation, the business effect and the decision. Select the least disruptive option that still fulfills the rule. An internal rehearsal with invented records, a read-only pilot or postponing one integration may preserve most of the value. Explain what remains untested. Never suggest a workaround that violates the same promise.

Use before and after examples with expected outcomes, including a case that should still succeed. If the team has a matching check, reference it by name and revision. Otherwise describe the acceptance criterion for an authorized owner. A reported mismatch is a reason to review a control. It doesn't establish that anyone received data.
