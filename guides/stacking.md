# How these skills work together

Each skill is useful alone. Together they cover a whole piece of work: figure out what you mean, decide how much AI should own, check that it belongs, build it well, and know what's safe to share.

The order matters more than the number. Two skills in the right order beat five at once.

## What each one decides

| The question | The skill that answers it | What it leaves to others |
| --- | --- | --- |
| What am I actually trying to do? | [Half an Idea](../skills/half-an-idea/SKILL.md) | How to build it |
| How much of this could AI own? | [AI Ambition Coach](../skills/ai-ambition-coach/SKILL.md) | Whether it's safe or in scope |
| Does this belong in our product? | [Code Compass](../skills/code-compass/SKILL.md) | Security and release |
| Who could see, change or share what? | [Check Your Six](../skills/check-your-six/SKILL.md) | Fixing what it finds |
| How good can we make it? | [Gauntlet Loop](../skills/gauntlet-loop/SKILL.md) | Whether to publish it |
| What would make this video better? | [Creative Studio](../skills/creative-studio/SKILL.md) | Everything that isn't video, motion, 3D or sound |
| What will the player try next? | [Game Development](../skills/game-development/SKILL.md) | Trailers and footage |

## Five house rules

The skills already follow these. They're worth knowing because they're also how good teams hand off work.

1. **One brief.** Whoever goes first writes it. Everyone after uses it and fills the gaps.
2. **One question.** If a skill already asked you something, the next one counts it. A yes before spending money or taking an outside action is separate, and you'll always be asked.
3. **The stricter limit wins.** A review leaves things alone until it's finished, even when the skill before it said "do the work." If you also asked for fixes, they come next, as their own step. A yes to one step isn't a yes to the next.
4. **A hold goes first.** If one skill says "go" and another says "wait," you'll hear "wait" at the top, with what can still move.
5. **Expensive checks run once.** Loop on the work, then audit the finished version. Don't audit every draft.

## Combinations worth using

### Add a feature to something people already use

**Half an Idea → Code Compass → build → Check Your Six**

The brief says what the feature is for. Code Compass finds the smallest version that belongs. Check Your Six then reviews only what will ship.

```text
/half-an-idea We should let customers share a report with a link. Write the brief only.
```

```text
Use Code Compass to check that brief against our approved product goals.
Give me the smallest version worth building and the check that proves it works.
```

After the build:

```text
Use Check Your Six on this change. Customers will use it Monday.
Tell me what can go ahead, what should wait and why.
```

### Build something ambitious that touches customer data

**Half an Idea → Check Your Six (design) → Gauntlet Loop → Check Your Six (release)**

Access rules are cheap to add at the start and painful to discover at the end. Check Your Six writes them as rules the builders can't break, then checks the finished version once.

```text
Use Check Your Six in design mode on this brief. Write the access rules
as requirements a builder can test.
```

```text
/gauntlet-loop Build this. Use the brief as the goal and the access rules
as the rules you can't break. Our benchmark is [something you admire].
```

### Give AI a bigger job

**AI Ambition Coach → you pick one pathway → Check Your Six (design) → a small experiment**

Nobody can review what AI is allowed to do until you've chosen what it will do.

```text
Use AI Ambition Coach on how we prepare our weekly customer report.
Recommend one pathway and write the prompt for it.
```

```text
I'm going with that pathway. Use Check Your Six to review what the AI
could read, change and send, before we try it on real customers.
```

### Look over a product before a pilot

**Code Compass → Check Your Six**

The first maps who uses the product and for what. The second reuses that map and asks what happens when the wrong person tries.

### Make a video

**Reference Analysis (if you have a reference) → Creative Director → Cinematographer and Product Rendering → Motion Designer → Sound Designer → Render QA**

One shot table travels the whole way. You won't need every specialist, and [Creative Studio](creative-studio.md) will tell you which ones to skip.

### Put a product on the web in 3D

**Product Rendering → 3D Web Pipeline → Render QA**

The web version needs an approved look to match, or every difference turns into an argument.

### Sharpen a game

**Game Development → Gauntlet Loop on one moment → Game Development**

Fix the test first: same start, same inputs, same device. Without that, the loop polishes something nobody wants to replay.

## One project, start to finish

A made-up example. Harbor Supply is a 90-person distributor. Customers call all day asking where their orders are.

1. **Half an Idea.** "I want some kind of order status thing for customers." The brief comes back with a sharper goal: *cut "where's my order" calls by letting a customer check for themselves.* It marks one assumption, that customers already have logins.
2. **AI Ambition Coach.** The team planned to have AI draft replies to status emails. That's useful, but a person still sends each one. The coach suggests a bigger job: AI spots late orders each morning and prepares the notice before the customer asks. They choose that for later and start with the status page.
3. **Code Compass.** Their approved goals say the portal is for reordering. Order status fits. Live chat, which someone added to the wish list, doesn't. It goes back to the owner as a proposed change in direction.
4. **Check Your Six, design.** One rule matters most: a customer sees only their own company's orders, including in exports. It becomes a requirement with a test, using two fictional customers.
5. **Gauntlet Loop.** The benchmark is the tracking page of a parcel carrier everyone at Harbor already likes. The critics reject the first version because the delivery date sits below the fold.
6. **Check Your Six, release.** The page can open to customers. CSV export waits, because nobody has checked it with a second customer's login.

Notice what the owner decided: which pathway to start with, whether chat belongs, and when to open the page. The skills did the legwork and put the decision in front of the right person.

## Combinations to skip

- **AI Ambition Coach straight into Gauntlet Loop.** That spends a lot on an idea nobody has tested. Run the small experiment first.
- **Code Compass or Check Your Six on every round of a loop.** Use them before and after.
- **Gauntlet Loop to "match this video exactly."** Study the reference for a principle, then make your own.
- **All nine video skills on a short clip.** Fix the weakest part and stop.
- **Everything at once.** If you can't say what a skill will hand to the next one, leave it out.

## Starting them

Half an Idea and Gauntlet Loop only start when you ask for them. For Gauntlet Loop, say "Gauntlet this." For Half an Idea, type `/half-an-idea` at the start of your message in Claude Code, or `$half-an-idea` in Codex. You can ask for any of the others by name. The [README](../README.md#install) covers what to type for each install method.

## Make the stack yours

Write one page about your company and hand it to whichever skill goes first:

- Who approves product direction, spending and releases.
- Where approved goals, brand rules and past reviews live.
- The five kinds of information you'd least like shared.
- Two or three examples of work you're proud of. They're your benchmarks.

That page will improve your results more than any wording change to the skills.
