<p align="center">
  <img src="assets/banner.svg" alt="Verification-First Engineering: five rules for verifying AI-assisted work" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-1A56DB?style=for-the-badge&labelColor=0B1E3D" alt="License: MIT"></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Agent-Skill-0891B2?style=for-the-badge&labelColor=0B1E3D" alt="Agent Skill"></a>
  <a href="SKILL.md#the-five-rules"><img src="https://img.shields.io/badge/Rules-5-F59E0B?style=for-the-badge&labelColor=0B1E3D" alt="Five rules"></a>
  <a href="evals/evals.json"><img src="https://img.shields.io/badge/Evals-4_scenarios-10B981?style=for-the-badge&labelColor=0B1E3D" alt="Evals: 4 scenarios"></a>
  <a href="https://code.claude.com/docs"><img src="https://img.shields.io/badge/Claude_Code-compatible-06B6D4?style=for-the-badge&labelColor=0B1E3D" alt="Claude Code compatible"></a>
</p>

# Verification-First Engineering Skill

An agent skill for evidence-driven engineering, adapted from the video [SpaceX Engineer Explains: The New Rules of Building With AI](https://www.youtube.com/watch?v=M7DZS0WnrGA) on the Nate Herk | AI Automation YouTube channel, which sets out five rules for verifying AI-assisted work.

## Use

Copy the entire `verification-first-engineering` directory into the skills directory supported by your agent, or provide `SKILL.md` and its references as project instructions. Exact installation paths and independent-agent capabilities depend on your runtime. The skill names no agent-runtime tools and has no mandatory external dependencies; the testing libraries mentioned in the playbooks are optional examples.

Example requests:

- Use verification-first-engineering to implement this feature and prove the user journey works.
- Use verification-first-engineering to review this LLM inference service and turn confirmed failures into persistent regression checks.
- Use verification-first-engineering to validate this automation with a sandboxed end-to-end run before any live execution.

## Structure

- `SKILL.md`: activation description, five rules, execution workflow, verification and approval gates.
- `references/verification-templates.md`: reusable acceptance-contract, feature-map, reviewer, rubric, correction-register, and evidence-report templates.
- `references/verification-playbooks.md`: practical checks by deliverable type, including test strength, AI/ML and agentic systems.
- `assets/`: README banner and GitHub social preview image, in the project palette (navy, blue, teal and cyan, with green and amber accents).
- `evals/evals.json`: four test scenarios for the skill itself (a bug fix, a bulk email send that must be held for approval, a test that contradicts its requirement, and a typo fix that should get a light-touch response), with fixture projects in `evals/files/`. The format follows Anthropic's skill-creator.

## Source and scope

Source: [SpaceX Engineer Explains: The New Rules of Building With AI](https://www.youtube.com/watch?v=M7DZS0WnrGA), Nate Herk | AI Automation (YouTube). The rules come from its chapters 2–6 (approximately 02:59–10:11), with broader motivation in chapters 1 and 7–8. The video draws on a talk by Lauren Tan, an engineer at SpaceX, at the AI Engineer conference; rule 5 and the feature map come from that talk, and the video draws the other rules from Anthropic and other engineers it cites. The five rules come directly from the video; risk tiers, structured status labels, review templates, and domain playbooks are engineering adaptations. Anecdotal productivity claims are not used as performance targets and have not been independently verified.

This is an instructional skill, not an executable enforcement engine. It cannot itself guarantee independent review, permissions, CI execution, or regression prevention. Those require appropriate tools, environments, and project integration. Where the runtime supports it, back the key rules with enforcement: for example, a CI job that runs the test suite, branch protection that requires review, or an agent hook that blocks the end of a turn until checks pass.

Trial runs during development, in Claude Code, one run per trial: the earlier rounds (evals 1 to 3, on Sonnet and Haiku) each surfaced gaps that were folded back into the skill. A final round ran all four evals once on Sonnet against the revised skill, and every expectation was met (24 of 24), checked against the resulting project files. A few small wording clarifications from that round were added afterwards and have not been re-run. One run per eval is a smoke test, not a measured pass rate; other models and runtimes are untested.

## Further reading

These sources informed the revisions to the original adaptation:

- Anthropic, [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): description wording, checklists, reference tables of contents, and evaluating skills.
- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): grader types, judge calibration, pass@k versus pass^k, trial isolation, and reading transcripts.
- Claude Code, [Best practices](https://code.claude.com/docs/en/best-practices): asking for evidence rather than claims, fresh-context reviewers, and limiting reviewers to substantive findings.
- [EvilGenie: A Reward Hacking Benchmark](https://arxiv.org/abs/2511.21654): coding agents hardcoding test cases, editing test files, and writing heuristics that only pass visible tests.

## License

Released under the [MIT License](LICENSE).
