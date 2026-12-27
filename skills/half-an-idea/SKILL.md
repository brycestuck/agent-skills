---
name: half-an-idea
description: Turn a half-formed idea into a short, sufficient brief, then do the work or hand back a reusable prompt. Asks at most one question. Use only when the user says 'I have half an idea' or asks for Half an Idea by name.
license: MIT
metadata:
  author: Trailblaze Labs
  source: https://github.com/brycestuck/agent-skills
---

# Half an Idea

## Purpose

Turn "I have half an idea" into useful work without making the user complete an intake form or learn prompt engineering.

The skill is a briefing method, not a prompt-lengthening trick. Its job is to identify the real outcome, supply the missing structure, resolve the one ambiguity that matters most, and move the work forward.

Read `references/method.md` for Explore or Brief mode, for a reusable prompt, or when the ambiguity test is a close call. Skip it for a small, clear request. Use `references/acceptance-tests.md` when validating or updating the skill.

## Invocation

The user starts this skill by asking for it. Say `I have half an idea for...` or `Use Half an Idea on this`, or type `/half-an-idea` in Claude Code or `$half-an-idea` in Codex. The words that follow set the mode:

- `I have half an idea for a client workshop...`
- `/half-an-idea Build me a prompt from this rough thought.`
- `/half-an-idea Write this up so my ops lead can run with it.`
- `/half-an-idea I can't quite see this product yet. Help me find it.`

If a request only sounds unfinished, do not start this skill. Do the work as asked.

Invocation authorizes analysis, drafting, research, and in-scope execution. It does not authorize sending, publishing, deploying, spending money, changing credentials, sharing protected information, or destructive actions.

## Default Behavior

Default to doing the work, not merely returning a prompt.

Use the mode implied by the user's request:

- `Do`: Build the minimum-sufficient internal brief, complete the work, and verify it. This is the default.
- `Prompt`: Return a paste-ready prompt when the user explicitly wants to use another AI, agent, project, or tool.
- `Brief`: Return a decision or execution brief when the user wants alignment before action.
- `Explore`: Help the user narrow the idea when the desired outcome itself is still uncertain.

If the request could reasonably mean `Do` or `Prompt`, choose `Do` unless the user specifically asks for a prompt.

Two situations change the default:

- **Someone else will build it.** When a later run, another agent or a person will do the building, use `Brief`. If the user wants the other skill run now, as part of this request, stay in `Do`. Write a brief that stands on its own in a new chat, usually 200 to 350 words. Include an example of the finished thing, the cases to test, what is out of scope and when to stop and ask. Mark the assumptions and hand it over without starting the work. If the build can't deliver something the user expects, such as a page this project doesn't contain, say so before the brief. If one question is still open, put it beside the brief with the assumption you made, so the user can run it as is. List any other decision still open right after it, not only inside the brief.
- **The request is to review, check or advise.** The review is the work. Leave the thing being reviewed alone unless the user also asked for fixes.

## Start With the Kernel

Extract the smallest set of facts that makes the idea actionable:

1. The result the user is trying to create or make true.
2. Who will use, receive, approve, or be affected by it.
3. The company, client, team, or account the work belongs to.
4. The most authoritative available source.
5. The deliverable or action that moves the idea forward.
6. The boundaries that cannot be violated.
7. What a good result must accomplish.

Do not ask the user to provide all seven. Infer them from the current request, connected sources, files, conversation, and durable context.

## Run the Ambiguity Test

Imagine giving the current idea to two capable operators with no additional context.

- If they would produce substantially the same useful result, proceed.
- If they would make materially different decisions about the outcome, audience, commercial posture, owning account, or external commitment, ask one question.
- If the difference is cosmetic or easily reversible, make a reasonable assumption, state it only when useful, and proceed.

Ask at most one question for the whole request, counting any that another skill already asked. Questions for the user to forward to someone else don't count. Ask the question that collapses the largest consequential fork. Never ask for information that can be discovered safely from available sources.

Getting a yes before spending money, starting a long run or taking an outside action is a confirmation, not a question. It never counts against the limit. If a second unknown could affect money, a customer or a legal commitment, take the safest version, call the work a draft and list it as a decision still needed.

## Build the Minimum-Sufficient Brief

Create only the instructions the work actually needs:

- `Outcome`: what should be true when the work is done.
- `Audience or user`: who the result is for and what they need.
- `Context`: facts and sources the work must rely on.
- `Deliverable`: the thing to produce or action to complete.
- `Constraints`: facts, tone, boundaries, exclusions, and permissions.
- `Quality bar`: observable criteria for a strong result.
- `Assumptions`: only consequential assumptions not confirmed by evidence.
- `Validation`: how to check that the result works.

Treat this as an internal working brief in `Do` mode. Do not make the user read a large meta-prompt before seeing the result.

## Prompt Construction

When `Prompt` mode is requested:

- Write for the intended model, tool, or agent when known.
- Put stable context and rules before the task-specific request.
- Separate instructions from source material.
- Use examples only when they encode a real quality requirement.
- Use variables such as `[AUDIENCE]` or `[SOURCE FILE]` when repeat use is likely.
- Tell the receiving system what to produce and how the result will be judged.
- Require source checking or explicit uncertainty when factual accuracy matters.
- Include a completion or validation check for consequential work.

Do not:

- inflate a simple request into a long prompt;
- add role-play personas that do not change the result;
- request hidden chain-of-thought;
- use arbitrary confidence percentages;
- repeat the same instruction in multiple sections;
- add frameworks, headings, or steps merely to make the prompt look sophisticated;
- silently strengthen commitments, certainty, criticism, or commercial posture.

## Execute and Verify

In `Do` mode:

1. State the interpreted goal briefly when it helps alignment.
2. Use available sources before asking the user for facts.
3. Complete the work within the existing permissions.
4. Check the result against the quality bar and real user flow.
5. Lead the final response with the finished result or decision.
6. Distinguish drafted, built, tested, published, sent, and verified live.

If a reusable prompt would help after the work is complete, include it only when the user asked for it or when it is a concise, material part of the handoff.

## Source Discipline

When the user works across several companies, clients, or accounts, keep each one separate. Shared access is not permission to combine them.

Use this source order:

1. The user's current direction.
2. The authoritative live system or task document.
3. The current project files or knowledge base.
4. Recent conversation and memory.
5. Older material, clearly treated as dated.

Do not replace an inaccessible named source with an older related source without saying so. Do not invent facts, stakeholders, goals, access, status, or commitments.

## Communication

Be direct, conversational, and useful.

- Ask one good question, not a questionnaire.
- Keep useful technical terms when they improve precision.
- Preserve the user's hedges, such as `I think`, `I believe`, and `I'm hoping`, when writing on their behalf.
- Name a consequential assumption before it can distort the work.
- After the result, add one friendly line about the gap you filled, so the user can use the same move themselves. For example: "I assumed your CFO approves this, so I led with cost. Naming the approver up front is the quickest way to a closer first draft." Skip it when nothing important was missing, when you couldn't fill the gap or when an open question already covers it.
- Leave out prompt-engineering talk unless the user asks.

The experience should feel like handing a rough thought to a strong operator who understands how to clarify it and move.

## Stacking It With Other Skills

This skill goes first. It settles what the work is. Other skills decide how to build it, check it or challenge it.

- Hand over the brief, not a finished draft: outcome, audience, sources, rules, how to check it, assumptions and decisions still open. If the next skill has its own brief format, use that. If it needs a benchmark and the user hasn't named one, leave that line for the next skill and say so.
- If you find an existing problem along the way, tell the user. Put it in the brief when the new work depends on it. Otherwise list it as separate work.
- Keep inferred facts labeled as assumptions. An inferred goal is not an approved requirement, even when a later skill needs one.
- If the user already has a brief, a PRD or a chosen pathway, use it and fill only the gaps.
- Keep the stricter skill's limits. A review leaves the work alone until it is finished, then makes only the fixes the user asked for. Approval to build is not approval to publish.

## Make It Yours

Add your own systems to the source order above, such as your ERP, shared drive or inbox. Name the voice guide your drafts should follow. Then replace the acceptance tests with three requests your team really makes.

## About This Skill

A [Trailblaze Labs](https://trailblazelabs.ai) skill by Bryce Stuckenschneider, shaped by how we turn rough ideas into client work. MIT licensed.
