# Source Notes

First reviewed July 27, 2026. Links rechecked December 26, 2026.

## Primary Method Sources

- Original Claude of Duty prompt:
  - https://x.com/mattshumer_/status/2081100592689324502
  - https://github.com/mshumer/Claude-of-Duty/blob/main/prompt.md
- Matt Shumer names the Gauntlet Loop:
  - https://x.com/mattshumer_/status/2081830214384886228
- Matt says the blind A/B critic is the core value:
  - https://x.com/mattshumer_/status/2081799758545404362
- Matt's full guide:
  - https://somethingbig.ai/gauntlet-loop
- Matt's setup advice for the original Opus 5 run: a fresh folder with no skills or MCPs installed. Using this skill departs from that advice, so try his bare prompt too and compare:
  - https://x.com/mattshumer_/status/2081399042441969956

## Useful Related Discussion

- Siqi Chen describes using generated concept art as a visual north star for frontend work:
  - https://x.com/blader/status/2081832614319833574
- Sebastian Buzdugan warns that blind critics can reward polish while missing broken production flows. The validity critic in this version addresses that risk:
  - https://x.com/sebuzdugan/status/2081919735227207855

## Platform References

- Claude Code skills:
  - https://code.claude.com/docs/en/skills
- Claude Code sub-agents:
  - https://code.claude.com/docs/en/sub-agents
- OpenAI guidance on lean prompts and multi-agent work, written for GPT-5.6:
  - https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.6

## Interpretation

The original prompt is evidence that a short goal, a hard real-world comparison, separate critics, and long-running loops can produce stronger work in a capable agent harness. It is not proof that every ambitious task benefits from maximum fan-out, that more tokens always improve quality, or that a single visual comparison proves a product works.

The original project's [README](https://github.com/mshumer/Claude-of-Duty) is candid about the limits. In blind comparisons, every critic in every round still picked the real Call of Duty. Sequential passes with one owner for tightly connected work also beat parallel fan-out (+1.00 against +0.46 on the project's own score). That supports keeping connected work together and not splitting it for the sake of more agents.

This skill preserves the source method while adding practical controls for cost, functionality, authority, confidentiality, and real-world verification.

Matt publishes the original prompt under the MIT license and shares the guide for others to use. This is an independent adaptation. It is not affiliated with or endorsed by Matt Shumer.
