# Communicating a Check Your Six review

Help the owner decide what to do next. Start with what changes for someone using the software. Explain what gets easier, what control they give up, and whether they can undo that choice later. Recommend a path and name the fact that would change your mind.

Keep the facts consistent across audiences. Separate what someone requested, what the team agreed to, and what people can use today. Preserve actual dates, owners, and the strength of each commitment. Say when a date will slip, who is affected, and what still works. Only promise a next update when one is agreed.

Ask only when the answer changes the decision. If the team can resolve an uncertainty itself, give that work to the team. Avoid asking a client to interpret technical risk or approve a vague request to proceed.

## Make the explanation useful on a first read

- Lead with the decision that changes what people can do today. Explain a single unfamiliar idea through a person, an action and the consequence. Replace “obtain access evidence” with “show that a former member can no longer open last week’s report.” If a rule and the implementation differ, lead with that mismatch before secondary unknowns. Explain the important difference to the client too.
- When the owner requests all three versions, aim for 350 words total unless more detail is requested or essential. Give the owner a short call and tradeoff, the client two short paragraphs (usually under 90 words), and engineering up to three specific actions with an owner and an observable outcome for each. Keep secondary coverage to one sentence. Only make a check a prerequisite if you can say what it protects in this release.
- In the client note, give the recommendation, what the person can still do and the concrete concern in their language. Leave test counts, implementation labels and secondary technical work in the handoff. Prefer “We still need to check whether a manager can see notes from meetings they weren’t invited to” over “The sample does not establish the access restriction.” Include the next decision without implying a promised date.
- A date on a review need not be the date of an agreement. A request for a client note doesn't tell you who operates the product. Keep those distinctions intact. If the recipient's role isn't specified, avoid assuming they are the account holder or will personally use the product.
- Prefer a concrete observation over words like “demonstrated”, “validated” or “readiness”. Say who tried what, what happened, and which version it covered. Remove repeated explanations, generic conclusions, filler headings and defensive disclaimers. Read the client note aloud. Would the recipient know what will be different for them?

## One fictional change, three audiences

Assume only here that Friday’s promised attachments will be late and Monday’s usual link is on schedule.

### Owner or operator

Give your judgment in everyday language. Make it clear which inconvenience you would accept and why.

> I’d keep the sign-in link for Monday’s report. We promised PDF attachments by Friday and we’re going to miss that date. I’d tell the client today so they have time to let their team know.
>
> The PDF would save people a sign-in and let them read offline. The catch is what happens when someone leaves the team. Once we turn off their access in the app, they’d still have a copy in their inbox.
>
> I don’t know yet if anyone needs to read the report offline. If the problem is signing in every Monday, I’d spend our time making that easier.

### Client leadership

Write a note the owner can send as written. Establish who will receive it. A sponsor, a new customer and an end user may be different people. If unclear, use neutral terms. Keep one sender perspective. Own actual delays. Describe a future risk in future terms. Keep private technical details out.

> We promised to have PDF attachments ready by Friday, and we’re going to miss that date. I’m sorry for the delay. Monday’s report will arrive on schedule with the usual sign-in link.
>
> Opening the report right from your inbox saves a sign-in. With an attachment, anyone who receives a copy can keep reading it after you remove their access. That’s why we recommend keeping the link for now.
>
> Does your team need to read the report without an internet connection, or would an easier sign-in solve the problem? That will help us recommend the simplest option that works for your team.

### Engineering handoff

Identify the proposed behavior, the decision owner, and what should stay unchanged while the decision is open. Describe the expected outcome without claiming it has been verified.

> I recommend **holding PDF delivery**. We’ll miss the Friday commitment. Keep the usual sign-in link in Monday’s scheduled email.
>
> An attached PDF supports offline reading and skips sign-in. Removing app access later cannot revoke a delivered copy.
>
> The **product owner** needs to confirm whether offline reading is required. If it is, ask the owner to decide whether recipients may retain copies after losing access. Otherwise, focus on simplifying sign-in.
>
> Monday’s email should contain a link and no attachment. Opening the link should require current permission to view the report, even if the email arrived before access changed. Check that a current member can open their own report and that neither a former member nor a member of another company receives its contents.
