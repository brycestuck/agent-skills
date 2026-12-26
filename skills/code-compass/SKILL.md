---
name: code-compass
description: Audit a codebase against approved product goals, evaluate coding-agent instructions, and review proposed features for scope and fit before anyone builds them. Covers product fit, not security.
license: MIT
metadata:
  author: Trailblaze Labs
  source: https://github.com/brycestuck/agent-skills
---

# Code Compass

## Establish the product baseline

Confirm the project, repository, revision, and review scope. Find the current approved PRD (the document that says what the product is for) or an equivalent. It should establish the purpose, intended users and outcomes, core workflows, and meaningful boundaries. One page saying who it is for, what it must do and what it will not do is enough. Identify its source, date, and evidence of approval. Separate amendments and authorized decisions from assumptions found in code, tickets, or draft notes.

If approval is missing or unclear, verify the available project context and draft a short PRD from the strongest evidence. Mark inferred goals, current behavior, possible non-goals, and unresolved choices. Ask the owner to approve or correct the draft. When the user owns the product, five lines is enough: who it serves, the result they get, what it does, what it won't do and what is still undecided. A clear yes from them is approval. Continue descriptive inventory and independent checks in the meantime. Defer alignment verdicts and feature approval recommendations until a baseline is approved.

A goal or brief that an agent wrote in this session is a draft until the owner approves it. Approving the baseline does not approve a patch, a feature or a release.

## Audit the existing codebase

1. **Map the product.** Reuse a map from this session if it covers the same revision, and fill only what is missing. Start from real entry points, including user roles, routes, jobs, and integrations where they matter. Trace core workflows to their implementing modules, data and interface boundaries, and existing checks. Classify features by their role in the approved product and show where the code hierarchy reinforces or obscures that role. Identify missing capabilities, competing flows, duplicated ownership, and scope drift with source paths, user impact, and uncertainty.
2. **Read what the agents read.** Inventory what coding agents actually receive or discover. Check inherited and path-scoped instructions, skills, project context, workflow prompts, and duplicate copies. Record what loads by default, what can be retrieved on demand, and which audience needs it. For each proposed move or reduction, preserve discoverability, human documentation, and required policy. Leave approval, authorization, data handling, safety rules, and necessary discovery guidance in force.
3. **Turn repeat mistakes into checks.** Tie repeatable failures to observable checks. Reuse an existing test, lint rule, schema validation, CI job, or other executable check if it covers the behavior. If a gap warrants a new check, show what failure it detects and where it runs. Keep human judgment in prose where a mechanical rule cannot express it. Demonstrate the check against the failure and a valid case when feasible.
4. **Test instruction changes before recommending them.** When the audit proposes adding, removing or rewriting instruction text, use [the evaluation protocol](references/paired-evaluation.md) to compare the current text with the final candidate using identical code and controls. The default size is 12 agent runs plus grading, or a two-run smoke check for a small wording change, so state the number and get a yes first. If nothing in the instructions is changing, there is nothing to compare: say the evaluation was not needed. If the owner declines, call the change untested. The evaluation can run while the PRD is awaiting approval, limited to grounded behavior and objective checks. Defer any product alignment score until baseline approval. Report observed results, limitations, and what remains unverified.

## Review a proposed feature

With the approved baseline and current code, identify the intended user outcome, where it fits in the product, the workflow or code boundary it should extend, and the change to scope or priority. Compare with existing capabilities and follow the normal entry points to check where ownership and behavior already live. Recommend proceeding, narrowing, deferring, or explicitly amending the PRD. State the smallest acceptable scope and the evidence or check that would verify success. Recommend an explicit decision before implementation when the feature would change the approved product direction.

## Deliver a reviewable change

Lead with the recommendation, then the most consequential evidence behind it and its effect on the product or the agent's work. Name one boundary worth protecting and show the owner how to spot the next change that would cross it. Unless a security review in the same request limits you to describing changes, provide a reviewable patch for supported changes. Explain in plain English why each change is there, what was checked, and what decision is left to the owner. Identify text kept, moved, proposed for removal, or backed by executable checks. Stage authorized changes in an isolated workspace. A proposal, an evaluation result, and approval to apply a patch are separate states. Keep `main` and external systems read-only during the audit and feature review.

## Stacking it with other skills

- **Before a build.** Hand the builder the decision, the smallest acceptable scope, the boundary to protect and the check that proves it worked.
- **Alongside a security review.** Share one map of users, workflows, data and entry points at the same revision. This skill answers "does it belong?" The security review answers "who could see or change what?" If security says hold, the hold leads the combined reply. The security review's limits cover the shared work: describe code changes by file and function, leave patches and new checks for a separate step, and send one reply of about 700 words with a shared list of what was checked.
- **Inside a long build loop.** Run before and after the loop, not every round.
- **When someone wants to think bigger.** An idea that outgrows the approved goals becomes a proposed change to those goals, not a quiet feature.

## Make it yours

Point the baseline step at wherever your team keeps approved decisions, such as a wiki, a tracker or a signed scope document. Name who can approve a change in product direction. Keep one good past audit as the example of the depth you want.

## About this skill

A [Trailblaze Labs](https://trailblazelabs.ai) skill by Bryce Stuckenschneider, shaped by reviews of the products we build with clients. [Related reading](references/paired-evaluation.md#related-reading) points to public work on the same problems. MIT licensed.
