# Field tests for games

Pick the test that could change your decision. Establish the starting state, input, build, device, graphics setting and pass condition before tuning. Choose thresholds from the game’s goals and measured baseline.

## What brings someone back?

| Question | Try this | What to watch |
| --- | --- | --- |
| Does the opening invite action? | Launch from a clean profile. Hand over the controls without explaining the goal. | Time to the first deliberate choice. Where does the player hesitate or ask for help? |
| Can a player learn from a miss? | Repeat the same start. Act early, on time and late. Retry immediately. | Can the player predict what to change? Do they try a different approach voluntarily? |
| Can players invent something? | Try two tools separately, together and in reverse order. Let someone experiment without a demonstration. | Each tool has a consistent effect. A new combination follows from the same rules and can be repeated. |
| Does a new mode add a decision? | Describe the choice that disappears if the new mode is removed. Test one short round, then swap roles or take another route. | A different strategy, relationship or discovery. In co-op, each player can change the outcome. |
| Does exploration pay off? | Notice a distant landmark, get there, interact, turn around and return later. | A readable route, a worthwhile discovery and a way back. Any promised change survives the return. |

### The same test in a turn-based game

Give a player one shield and two turns against an opponent who signals a heavy attack. From the same opening, defend now or save the shield. Check the preview, damage and remaining resources. Undo or restart and change one choice. If the player keeps guessing, improve the warning before adding another enemy. If one option always wins regardless of the warning, revisit the tradeoff.

## Does it feel right?

- **Input and camera.** Hold movement while looking and acting. Release in different orders, pause and reconnect. Approach a corner or crest at speed. Check the next decision stays visible. Log camera and player motion separately before blaming a frame drop.
- **Weight and contact.** Track approach, impact, follow-through and recovery at normal speed, then step through the contact. Compare a near miss with a hit. Match grip, planted feet, wheel load or buoyancy to the support actually being touched.
- **Sound and feedback.** Listen with music off. Cross a threshold, act once and cancel once. Count audible events and watch their timing against contact. Try muted play for essential cues. Check the exported audio separately if delivering footage.
- **Interfaces.** Use the smallest supported screen with real prompts and a busy background. Try simultaneous inputs. A world marker should stay attached through a camera turn. A reward animation can be interrupted without losing or duplicating the reward.

## Does the world hold up?

- **Visual direction.** Pick a reference for a specific quality. Match eye height, lens, silhouette and movement first. Check the normal approach, contact, reverse view and most awkward reachable angle. Put the detail where a player can get close.
- **Materials and light.** Compare the same moving view with one effect enabled and disabled. Lock exposure. Check reflected objects, shadow boundaries and response to a moving light. Precompute stable lighting where useful. Revisit it when geometry or daylight changes.
- **Assets and animation.** Prove one asset in the target build before producing a set. Verify units, pivot, collision, silhouettes, rig, motion transitions, materials and loading cost. Swap a placeholder back in. The action should still work.
- **Life and scale.** Give one inhabitant a destination, interruption and recovery. Check that an approaching landmark stays put when detail changes. Keep procedural layouts stable when the camera turns. Try the same route at low detail.

## Is the engineering holding up?

1. **Inspect a single event.** Record input, simulation time, relevant state, contact, camera, frame interval and result on a short local trace. Make the starting state reproducible. Use ordinary controls to confirm anything found with a debug shortcut.
2. **Find the expensive moment.** Compare first visit, repeat visit, sustained play and a sudden reversal. Report the slowest frame, the p95 frame time (95% of frames are at least this fast) and the count above the project budget over equal durations. Check work before and after the visible hitch. Turn one suspect off, repeat and check instrumentation cost.
3. **Protect the rules.** Change frame cadence, inject a stall and lower rendering quality. A hit, near miss, timer, score and save should retain their meaning. Keep existing geometry until its replacement is ready. Profile cancelled work, retained resources and upload bursts.
4. **Break and resume.** Use disposable profiles. Interrupt before and after a reward, retry, leave and reload. Check a second profile and any older save or replay affected. Test offline launch or multiple controllers when promised. Label simulation and physical hardware separately.
5. **Leave a reproducible result.** Save a working revision, launch instructions, controls, test route and evidence of any remaining failure. For parallel work, set clear file ownership and rerun the combined route on the integrated build. For paid generation, identify the missing asset, cost, authorization and stopping point before spending.

Several checks here build on ideas in GAME.md and other shared work. See the [source notes](source-lessons.md) for credits.
