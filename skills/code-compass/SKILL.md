---
name: code-compass
description: Audit codebases against approved product goals, evaluate coding-agent instructions, and review proposed features for scope and architectural fit before implementation.
---

# Code Compass

## Establish the product baseline

Confirm the project, repository, revision, and review scope. Find the current approved PRD or equivalent. It should establish the purpose, intended users and outcomes, core workflows, and meaningful boundaries. Identify its source, date, and evidence of approval. Separate amendments and authorized decisions from assumptions found in code, tickets, or draft notes.

If approval is missing or unclear, verify the available project context and draft a short PRD from the strongest evidence. Mark inferred goals, current behavior, possible non-goals, and unresolved choices. Ask the owner to approve or correct the draft. Continue descriptive inventory and independent checks in the meantime. Defer alignment verdicts and feature approval recommendations until a baseline is approved.

## Audit the existing codebase

1. Map the product surface from real entry points, including user roles, routes, jobs, and integrations where they matter. Trace core workflows to their implementing modules, data and interface boundaries, and existing checks. Classify features by their role in the approved product and show where the code hierarchy reinforces or obscures that role. Identify missing capabilities, competing flows, duplicated ownership, and scope drift with source paths, user impact, and uncertainty.
2. Inventory what coding agents actually receive or discover. Check inherited and path-scoped instructions, skills, project context, workflow prompts, and duplicate copies. Record what loads by default, what can be retrieved on demand, and which audience needs it. For each proposed move or reduction, preserve discoverability, human documentation, and required policy. Leave approval, authorization, data handling, safety rules, and necessary discovery guidance in force.
3. Tie repeatable failures to observable checks. Reuse an existing test, lint rule, schema validation, CI job, or other executable check if it covers the behavior. If a gap warrants a new check, show what failure it detects and where it runs. Keep human judgment in prose where a mechanical rule cannot express it. Demonstrate the check against the failure and a valid case when feasible.
4. Run a paired evaluation for every authorized audit, including when the PRD is awaiting approval. Use [the evaluation protocol](references/paired-evaluation.md) to compare current instruction text with the candidate using identical code and controls. An eval during PRD review may assess grounded behavior and objective checks. Defer any product alignment score until baseline approval. Report observed results, limitations, and what remains unverified.

## Review a proposed feature

With the approved baseline and current code, identify the intended user outcome, where it fits in the product, the workflow or code boundary it should extend, and the change to scope or priority. Compare with existing capabilities and follow the normal entry points to check where ownership and behavior already live. Recommend proceeding, narrowing, deferring, or explicitly amending the PRD. State the smallest acceptable scope and the evidence or check that would verify success. Recommend an explicit decision before implementation when the feature would change the approved product direction.

## Deliver a reviewable change

Lead with the most consequential evidence and its effect on the product or the agent's work. Provide a reviewable patch for supported changes and explain in plain English why each change is there, what was checked, and what decision is left to the owner. Identify text kept, moved, proposed for removal, or backed by executable checks. Stage authorized changes in an isolated workspace. A proposal, an evaluation result, and approval to apply a patch are separate states. Keep `main` and external systems read-only during the audit and feature review.
