# How to learn from game references

For each useful post, keep the original link, what was actually available to inspect, one technique to try, and one result that would make you drop or revise it. A tutorial can explain a method. A clip can suggest a feeling. Claims about speed, budget and hardware need their own evidence.

**Example.** A racing clip makes an upcoming turn look easy to read. The road may be clearer because the camera looks ahead, because the buildings frame the corner, or because the driver already knows the track. Keep the route and speed fixed. Change only camera aim. Check whether an unfamiliar player begins steering earlier without losing sight of the car. If the view hides a hazard, revise it.

Keep a new observation as a candidate. Make it a project rule when a repeatable test supports it there. Carry the method to other games when it works in another context. Keep numeric targets, art direction and tuning with the game that earned them.

## Credits and examples

Thanks to the people who shared their games, prompts and development notes. The first column links to their work. The other columns suggest ways to test those ideas in your own game. A creator’s budget or performance target may make little sense on your hardware.

The five questions in this skill grew out of [PJ Accetturo’s GAME.md](https://gist.github.com/theatlas-hub/3b0c9acff4ae13ce65025151faa184ae). PJ credits his conversation with [Shikhar Mishra](https://x.com/xikhar/status/2131710174582960467) and [Başak’s breakdown](https://x.com/basakzsy/status/2132809882143522865). GAME.md is public but states no license. We kept its five-part structure and wrote our own questions. This repository’s MIT license covers our text, not his, so go to the original for the full guide.

### Getting to play

| Reference | Technique to try | How to challenge it |
| --- | --- | --- |
| [PJ Ace’s write-up](https://x.com/PJaccetturo/status/2133321658165539088), [Shikhar’s city](https://x.com/xikhar/status/2131710174582960467) and [GAME.md](https://gist.github.com/theatlas-hub/3b0c9acff4ae13ce65025151faa184ae) | Finish a small playable area that sets the quality bar. Use plain geometry to prove interaction before buying or generating assets. | Enter from the wrong side, miss, recover and repeat. Identify where the playable area actually ends. |
| [Thariq on the game loop](https://x.com/trq212/status/2102549030303867257) | Spend the first experiment on the choice that makes a second attempt interesting. | Remove new art and rewards. Observe whether the player still tries a new tactic. |
| [Binkg’s pirate game](https://x.com/dummerspast39/status/2129534835030982904), shared by [Emmet Peppers](https://x.com/EmmetPeppers/status/2129615842405138507) | Make it easy to get from opening the game to doing something worth showing someone. | Start fresh, time the first meaningful action and watch an uninterrupted session beyond the opening. |
| [Matt Shumer’s Aftershock](https://x.com/mattshumer_/status/2131474253505573013) and [Jake Fitzgerald’s movement example](https://x.com/earthtojake/status/2131870709098107222) | Find the single action that communicates the game’s appeal in motion. | Repeat with different timing or aim. Check whether the world responds differently and the result invites a follow-up. |

### Building a convincing world

| Reference | Technique to try | How to challenge it |
| --- | --- | --- |
| [Thomas Ricouard’s X post](https://x.com/Dimillian/status/2099177965259014202) and [Void Explorer](https://developers.openai.com/blog/how-to-build-games-with-astra) | Describe the intended journey first. Inspect the changing state along it. Scale rendering work with what is visible and retain a working surface through transitions. | Rush toward the target, turn away, return and land. Look for discarded work, stalls or disagreement between the visible and solid ground. |
| [Sunwake and Hollowflux](https://developers.openai.com/blog/how-to-build-games-with-astra#experiment-with-procedural-water) | Let visible environmental forces affect play. The same principle can work in 3D or 2D. | Cross and follow a current. Check direction, timing and the boundary where the force stops. |
| [Ricouard’s Afterlight post](https://x.com/Dimillian/status/2132533137335103908) and [lighting walkthrough](https://developers.openai.com/blog/building-afterlight-with-astra) | Establish the view, then walk through it. Use location to explain surface wear and separate stable lighting from moving effects. | Turn around, approach a background object and move sideways across a reflection. Compare one lighting change with exposure held constant. |
| [Token Gremlin’s racing game](https://x.com/TokenGremlin/status/2132062028676112460) and [both prompts](https://x.com/TokenGremlin/status/2132063169350615307) | Separate driving and handling from a second pass on world identity, traffic, weather and polish. | Drive the identical route after the art pass. Check turn visibility, grip, camera and frame times. A requested frame rate is only a target. |
| [Token Gremlin’s Lumen Isles](https://x.com/TokenGremlin/status/2110756756200587414) and [its asset walkthrough](https://x.com/TokenGremlin/status/2110756953093759140) | Follow one asset from concept to a working character or prop with a job in the game. | Play with the interface visible. Check transitions, ground contact and whether a landmark lets the player navigate without instructions. |

### Improving the build

| Reference | Technique to try | How to challenge it |
| --- | --- | --- |
| [Wood’s course](https://x.com/woodxbt/status/2132507125611893195), including Leon Lin’s Strada | Write a repeatable control sequence with a deliberate mistake. Watch and listen to it. Preserve a small check for the defect you fixed. | Repeat from a clean launch. Compare the same timestamp and inspect the next turn for a new problem. |
| [Wood’s camera and timing examples](https://x.com/woodxbt/status/2132507125611893195) | Plan camera aim separately from position, pin stable scenery to a seed and coordinate sound and effects around one event. | Change the viewing angle, skip a replay and interrupt an action. Check marker alignment, audio timing and return of control. Keep cinematic timelines separate from player input. |
| [Shumer’s improvement prompt](https://x.com/mattshumer_/status/2132208873868292126) | Give a reviewer a narrow question and two comparable unlabeled clips. Set a stopping condition before iteration. | Ask which attempt is easier to read, where and why. Allow a tie. Retest the integrated game before accepting an isolated improvement. |
| [Lovis Odin’s Low Sun](https://github.com/lovisdotio/low-sun), highlighted in [GAME.md](https://gist.github.com/theatlas-hub/3b0c9acff4ae13ce65025151faa184ae) | Distinguish a watchable sequence from the experience under player control. | Change course halfway through the showcased move and keep playing. Label the footage by how it was produced. |

## Reusable note for the next post

> In [post link], I could observe [specific moment]. I think [technique] explains it. I’ll change [one variable] while holding [conditions] fixed. Keep it if [player benefit] and revise or drop it if [failure or cost]. Record the result with [project and build].
