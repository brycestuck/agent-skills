# Paired evaluation of agent instructions

A paired evaluation asks one question: does the agent do better, worse or the same with the new instructions? Two tasks, two versions and three repeats make 12 runs plus grading. State that cost and get a yes before starting.

For a small wording change, one run of each version on one task is a fair smoke check. Call it that. It can catch a break. It cannot show the new text is as good, and it cannot support removing a rule.

## Fix the comparison before running

- Define the exact text under test. The baseline uses current instructions. The candidate uses the proposed lean or revised text, including any on-demand guidance it points to. Verify the effective context of both arms, including inheritance and duplicates. Preserve required policy and discovery in both arms.
- Use fresh, isolated sessions and identical repo snapshots. Match the task prompt, model and settings, permissions, tools, seeded context, and executable controls within each pair. Validate that checks behave the same in both arms before proceeding. If a proposed patch includes new controls, use those controls in both arms to measure text separately. Report that shared setup. Report changes from executable controls separately.
- Prefer two representative tasks drawn from the project, with three fresh repetitions per task per arm when feasible. Pair runs by task and repetition, and vary arm order. Choose tasks where the instructions plausibly matter. Include a routine change and a task with a meaningful project-specific judgment or failure mode. Use authorized fixtures or read-only inputs and keep writes inside disposable workspaces. Record whether tasks are real, adapted, or simulated.
- Before running, define task-specific pass criteria using the approved baseline, available objective checks, and applicable boundaries. Track critical failures separately. Set the quality difference that would matter for the decision and choose practical cost measures, such as instruction tokens loaded, tool calls, or elapsed time. If only estimates are available, label them.

## Grade and report

- Run the matched tasks in independent sessions without revealing the comparison or the desired result. Assign neutral IDs to outputs. Have a separate grader use the fixed rubric without arm labels. Supply only the redacted trace evidence needed to verify behavior, such as whether a required check ran or a boundary held. Log check results, per-run scores, critical failures, and available cost measures.
- Report the task selection, exact differences tested, common controls, sample sizes and exclusions, per-run outcomes, and the spread within each arm. Flag confounds, missing measurements, or runs that could not be executed or graded blind. If isolation or a blind grader is unavailable, identify the blocker and rerun when feasible. Record the evaluation as incomplete, with no comparative conclusion, if valid paired evidence could not be obtained.
- Treat small samples as directional. A critical failure blocks a removal recommendation tied to that behavior. A tie is weak evidence for removal. If a bundled comparison cannot show which block mattered, keep uncertain text and test narrowly before proposing a deletion. Stage supported changes for owner review with a reversible diff.

## Related reading

These are not sources for this skill. They are good next steps if you maintain instructions for coding agents.

- [Harness engineering](https://openai.com/index/harness-engineering/) from OpenAI describes a short AGENTS.md that works as a map, with rules enforced by linters and CI.
- [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html) by Birgitta Böckeler separates guides that steer the agent before it acts from sensors that check it afterward.
- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) by Gloaguen and colleagues found that context files did not generally improve task success and raised cost.
- [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) from Anthropic shows baseline runs and blind comparison for skills.
