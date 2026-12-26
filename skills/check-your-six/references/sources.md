# Where the method comes from

This is an original Trailblaze review method, shaped by our client work and by the people below. No affiliation, endorsement or security certification is implied. References checked December 26, 2026. Follow the [hosting guide](hosting.md) for provider documentation.

## How to reason about a decision

- [Adam Shostack, Shostack's Four Question Framework](https://shostack.org/files/papers/The_Four_Question_Framework.pdf) (questions shared under CC BY). What are we working on? What can go wrong? What are we going to do about it? Did we do a good job? We start with the workflow the owner cares about.
- [Jerome Saltzer and Michael Schroeder, Basic Principles of Information Protection](https://web.mit.edu/saltzer/www/publications/protection/Basic.html), from *The Protection of Information in Computer Systems*. Ask what authority is actually needed and when to check it again. Convenience matters because people have to live with the protection.
- [Lorrie Cranor and Carnegie Mellon CyLab](https://www.cylab.cmu.edu/research/research-impact/usable-privacy-and-security.html). Present privacy choices where a person makes the decision. Show the effect of the choice and the inconvenience it creates.
- [Simon Willison on AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) and [OWASP on excessive agency (LLM03:2026)](https://genai.owasp.org/llm2026/llm032026-excessive-agency/). Review combinations of access and actions. Identify where the connected system limits authority, including when a person delegates work.

## What to check

- [OWASP Application Security Verification Standard](https://asvs.owasp.org/) translates web security goals into concrete requirements. For [authorization in version 5.0.0](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md), distinguish access to individual records (8.2.2), changed permissions (8.3.2), intermediaries acting for people (8.3.3) and separation across organizations (8.4.1). Cite a versioned requirement only after checking its actual scope. A selection of requirements doesn't establish conformance.
- [NIST Secure Software Development Framework 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) informs release and software maintenance questions. The [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) broadens the discussion to ownership, response and recovery.

## Public skills studied

- [OWASP security-guidance](https://github.com/OWASP/secure-agent-playbook/blob/main/plugins/code-security-skills/skills/security-guidance/SKILL.md) informed how to select only the requirements relevant to a decision.
- [Trail of Bits differential-review](https://github.com/trailofbits/skills/blob/main/plugins/differential-review/skills/differential-review/SKILL.md) informed the use of a baseline, downstream impact, check coverage and stated limits.
- [OpenAI threat-model](https://github.com/openai/plugins/blob/main/plugins/codex-security/skills/threat-model/SKILL.md) informed the distinction between architectural assumptions and behavior tied to a specific revision.

We used ideas from these skills and copied no text. Their licenses differ from ours. OWASP's playbook is CC BY 4.0, Trail of Bits is CC BY-SA 4.0 and OpenAI's plugin is marked proprietary. Check them before reusing their wording.

These are reading references. No external skill, script, commercial scanner or account is required. Don't import third-party instructions or transfer project content to a reference site. If a source has moved, check its publisher before making a version-specific claim.
