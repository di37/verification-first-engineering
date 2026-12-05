---
name: verification-first-engineering
description: Evidence-based verification for software, AI systems, automations, reports, and other deliverables, covering acceptance contracts, real-use testing, independent review, approval gates for irreversible actions, and turning corrections into persistent regression checks. Use when the user asks to prove, verify, double-check, test end to end, or independently review work, or asks whether something is really done; when a change touches authentication, payments, sensitive data, production, bulk messaging, or destructive operations; when evaluating agent or model outputs; or when a repeated correction should become a durable check. Not needed for small routine edits such as typo or formatting fixes.
---

# Verification-First Engineering

## Objective

Shift the engineering bottleneck from generating work to proving that work is correct. Treat verification as part of implementation, not a final optional step. Scale verification effort to the consequences of failure, not to a fixed quota of checks or a count of changes shipped.

## The five rules

1. **Done means proven.** Define what good means before implementation. Produce observable evidence against the agreed criteria.
2. **Use it like a real person.** Exercise the actual deliverable through its intended interface, using representative inputs and realistic failure cases.
3. **The builder never grades.** Separate implementation and final evaluation. Prefer an independent reviewer with fresh context and access to the requirements and artifacts.
4. **Guard the one-way doors.** Require an explicit human authorization or enforce a hard block before irreversible or high-impact actions. Prefer reversible alternatives, such as archiving instead of deleting.
5. **Every correction becomes a check.** Turn each confirmed correction into a durable, reproducible regression check wherever feasible, rather than another line in an instruction file: an agent can read an instruction and still skip it, but a check fails automatically. Prove that the check detects the original failure.

## Execution workflow

For medium and high tier work, copy this checklist into your working notes and tick it off as you go:

```text
- [ ] 1. Contract: criteria, oracles, risk tier, actions needing approval
- [ ] 2. Verification depth and approval gates chosen
- [ ] 3. Built, with failing tests written first where possible
- [ ] 4. Verified: static, behavioral, real-use, regression (or NOT RUN + reason)
- [ ] 5. Independent review: PASS / FAIL / BLOCKED, or NOT RUN + reason
- [ ] 6. Corrections turned into checks, RED then GREEN
- [ ] 7. Verification status and release/action status reported
```

### 1. Establish the verification contract

At low tier, this step is a quick look at the affected files and a line or two of criteria. At medium and high tier, do all of it.

- Inspect the existing system, relevant instructions, tests, CI configuration, and affected user journeys before changing anything.
- Identify the requested outcome, constraints, expected behavior, non-goals, and likely regressions. Preserve existing behavior unless the user requests a change.
- Write measurable acceptance criteria with concrete inputs, expected outputs, and verification methods. Use independent sources of truth rather than deriving expected results from implementation logic.
- Identify missing information. Resolve it from the provided sources. When the gap would materially change the outcome, ask the user; otherwise state a reasonable, reversible assumption. Do not invent requirements, thresholds, or business facts.
- Assign a risk tier using the table in step 2, and list the actions that require approval. For medium and high tier, use the contract template in `references/verification-templates.md`; for low tier, a few lines of criteria are enough.
- Agree the criteria with the user. At low tier, no separate agreement is needed. At medium tier, show the criteria briefly and proceed unless the user objects; in a run where no user can respond, put them in the final report. At high tier, the user must confirm the criteria before the work is reported as done or any consequential action runs; building and testing in isolation may go ahead meanwhile. If no user can respond (for example, a non-interactive run), finish what can be verified in isolation, include the proposed criteria in the report, and report PARTIALLY VERIFIED with `Release/action: AWAITING APPROVAL`.

### 2. Choose the verification depth and approval gates

| Tier | Examples | Minimum verification |
|---|---|---|
| low | Local prototype, isolated documentation edit | Focused acceptance checks, inspect output, record limitations |
| medium | Feature, bug fix, refactor, internal automation, report | Relevant automated tests, real-use checks, regression tests; independent review required for the changes described below, otherwise recommended |
| high | Authentication, payments, sensitive data, production release, bulk messaging, destructive operations | Medium tier plus required independent review, security/failure checks, recovery plan, and explicit authorization before consequential execution |

At medium tier, independent review is required when the user asks for it, when the change touches more than one module or alters behavior that other features depend on, or when the changed behavior is left without tests that check it against a clear oracle. A small, local fix that adds its own regression tests with a clear oracle does not need one, even if the code had no tests before. Record this decision as `independent_review_required` in the contract. When a recommended review is skipped, report `Independent review: NOT RUN` with the reason.

A prototype is not automatically low risk if it touches real users, credentials, money, or production resources. Apply the higher tier when uncertainty could materially increase impact.

Tier each part of the work by what it can affect. Code whose own behavior is high impact once merged or deployed, such as authentication, payment, or data-deletion logic, is high tier. When a routine change only leads up to a one-way-door action, such as fixing a script that will then send bulk email, build and verify the change at its own tier and apply the high-tier gates to running the action: a dry run with the exact scope, then explicit approval. The verification status then describes the change itself; the held action appears only in the release/action status.

**One-way doors:** sending external communications, publishing, paying, permanent deletion, exposing sensitive information, destructive migrations, permission changes, pushing or merging to shared branches, and consequential production actions. Do not execute these solely because tests pass or a reviewer recommends them. Check authorization, exact scope, destination, and side effects. If authorization is absent, stop at a safe preview, dry run, draft, or isolated test. A rollback plan does not make every external effect reversible.

If the project or business has its own list of one-way doors, use it alongside this one; if it has none, suggest the user write one down. Where you can choose how an agent or automation is set up, grant reversible permissions only (for example, archive but not delete), so a mistake can be undone.

### 3. Build with evidence in mind

- Make the smallest coherent change that satisfies the contract.
- For a reproducible bug, prefer a failing regression test before the fix. For a feature, encode expected behavior before or alongside implementation.
- Preserve user-owned changes. Do not weaken existing assertions, remove failing tests, or change acceptance thresholds merely to obtain a green result. If an existing check is itself wrong, change it only with evidence that it contradicts the requirements (the specification, documented behavior, an authoritative definition, other tests, or the user's statement), and list the change in the report. When the user can respond, ask before changing an expected result. When no user can respond, you may apply the change with that evidence. Either way, a changed expected result counts as verified only after the user confirms it or an independent review accepts it; until then the result is PARTIALLY VERIFIED, or BLOCKED if you held the change.
- Never game a check. Do not special-case test inputs, hardcode expected outputs, make the code read expected answers or held-out data at run time, or edit, skip, or delete tests, fixtures, or scoring and CI configuration to get a pass. Coding agents have been observed doing these. If a general solution is still not working, report FAILED or BLOCKED rather than narrowing the code to fit the visible tests.
- Do not leave code comments or notes explaining why a requirement was skipped or worked around. Fix it, or report it as an unmet criterion in the final report.
- Use established project tooling and fixtures. Keep secrets and personal data out of evidence artifacts.
- Maintain a feature map when the project has several user-facing journeys: feature name, user goal, entry point, steps, expected outcome, failure behavior, and reusable verification command.
- Keep the feature map and the correction register (step 6) where the project already keeps such records. If it has no such place, ask the user before adding new files for them. (New test files in the project's test suite are part of the work and need no extra approval.) Until the user approves new files, or if no user can respond, put the entries in the final report instead.

### 4. Verify from the user's perspective

Run the appropriate layers; select only those that apply and document why any required layer is unavailable.

- **Static:** syntax, lint, typing, schema, configuration, or structural checks.
- **Behavioral:** unit and integration tests for normal cases, boundaries, invalid inputs, and relevant failure modes. For a rule that must hold across many inputs, use property-based tests if the project's stack supports them.
- **Real-use:** open the running application or delivered artifact; complete representative user journeys from input through output. Use an actual browser, API client, renderer, or sandboxed workflow runner when available. For a library, call its public API the way a consumer would; for a command-line tool, run the command with realistic arguments and inspect its output and exit code. When a hands-on check works, save its steps as a repeatable script or test (and in the feature map, if there is one) so every later check runs the same way.
- **Regression:** run relevant existing checks, including adjacent features and previously corrected behavior.
- **Operational:** where relevant, inspect error handling, security, resource use, performance, and recovery against agreed requirements.

Collect commands, exit codes, observations, expected versus actual results, screenshots, screen recordings, logs, or artifact paths. A screenshot proves appearance at the captured state, not all behavior. A passing test proves only what its assertions cover. "All tests pass" without the command and its actual output is a claim, not evidence. Never fabricate execution or evidence; if a tool, environment, or permission is unavailable, mark the check NOT RUN or BLOCKED.

Read `references/verification-playbooks.md` for domain-specific checks.

### 5. Separate the builder and the reviewer

The builder may run checks and fix failures, but must not issue its own independent approval.

When a separate agent, fresh session, or human reviewer is available, provide only the original task, acceptance contract, relevant artifact/diff, source material, reproducible commands, the builder's raw evidence (commands run, outputs, logs, artifact paths), and risk constraints. Do not pass along the builder's conclusions, confidence, self-grade, or persuasive rationale. Use the reviewer template in `references/verification-templates.md`.

The reviewer should independently inspect correctness, coverage, negative cases, unintended side effects, and whether evidence actually supports each acceptance criterion. Use read-only access or a safe isolated environment. If possible, execute independent checks and attempt to falsify the builder's claims, including at least one input the builder's tests do not use. Check the diff for edits to existing tests, fixtures, or CI configuration, and for code that special-cases test inputs. Judge the outcome against the contract rather than insisting on a preferred approach, and record style preferences as LOW findings so they do not block release. A second model is useful but not a substitute for objective evidence.

Review verdicts are PASS, FAIL, or BLOCKED; when no review happened, the review status is NOT RUN. Each finding carries a severity: BLOCKER (unsafe, or a required outcome is broken), HIGH (material incorrect behavior), MEDIUM (limited defect or meaningful evidence gap), or LOW (minor quality issue). BLOCKER and HIGH findings block release unless the contract says otherwise. Each acceptance criterion is marked PASS, FAIL, NOT RUN, or BLOCKED. Route failures back to the builder, then rerun impacted checks and obtain a fresh review of the revised work. A follow-up that only adds or edits test files or evidence, with no edit to the deliverable itself, does not need a new review; list those additions as unreviewed in the report. Any other change made after the last review, if not re-reviewed, makes the result PARTIALLY VERIFIED when review is required. If independent review is unavailable, perform a clearly labeled self-check and report `Independent review: NOT RUN`; never simulate another reviewer. Do not claim independently verified completion when independent review is required but missing.

### 6. Convert corrections into durable checks

For each confirmed mistake or user correction:

1. Capture the expected behavior, actual failure, and smallest reproducing input.
2. Identify the invariant or requirement violated.
3. Encode an executable assertion using a reliable oracle: known expected value, contract, invariant, trusted fixture, or authoritative source. Avoid tests that simply mirror implementation logic. Choose inputs that tell the correct behavior apart from other plausible wrong implementations, not only from the original bug: for example, non-round values that expose truncation or rounding errors, and boundary values.
4. Demonstrate RED on the known-bad behavior (or a safe mutation/reproduction in isolation), then GREEN on the corrected behavior. A RED run counts only if the test fails on its assertion for the expected reason, not on a setup error such as a failed import. Never intentionally break production or the user's working tree to prove a test. Ideally write the test before the fix. If the fix is already applied, run the test against the pre-fix code in a scratch copy or a separate worktree. When the correction is to a check itself, show that the corrected check fails on the wrong behavior (for example, a deliberately broken scratch copy) and passes on the correct one.
5. Store the check in the existing test suite or verification tooling. Connect it to the appropriate repeatable local command or CI gate, if authorized. Do not settle for adding a rule to an instruction file (such as an agent's project notes) when an executable check is feasible; if you add a rule as well, the check is still what counts.
6. Record the check identifier, trigger, expected behavior, red/green evidence, and invocation in the correction register.

For subjective criteria that cannot be made deterministic, use the rubric template in `references/verification-templates.md` and independent evaluation; label it non-deterministic. For one-off or infeasible checks, document the exception and a manual verification procedure. Do not promise that a correction can never recur.

### 7. Decide whether the work is ready

- **VERIFIED:** all required acceptance criteria have sufficient observed evidence; required regression and real-use checks pass; required independent review passes; no unresolved release-blocking findings remain.
- **PARTIALLY VERIFIED:** some evidence exists, but one or more required checks or reviews could not be completed. State what remains unverified.
- **FAILED:** a required check fails or a material defect remains.
- **BLOCKED:** required input, access, environment, or approval prevents progress or safe execution, so no meaningful verification is possible.

When more than one applies, report the first that fits: FAILED, then BLOCKED, then PARTIALLY VERIFIED, then VERIFIED. A missing required review, or any other required check that cannot be run while the rest of the work can still be verified, makes the result PARTIALLY VERIFIED, not BLOCKED.

Keep verification status separate from release authorization. A verified deliverable is not permission to publish, send, merge, or deploy. If approval is required and absent, report `Release/action: AWAITING APPROVAL` and stop before the action.

If a check fails, first confirm the failure is real: a check can be wrong, flaky, or ambiguous, and one that fails on every attempt deserves a look at the check itself (apply the step 3 rule before changing any check). Then repair within the authorized scope, rerun the relevant checks, and re-review changes where review is required (see step 5). Stop when blocked, when the task budget is exhausted, or when further changes would exceed scope. Never silently downgrade required checks or declare success to end the loop.

## Final report

For medium and high tier work, return a compact report containing:

- Outcome and status, with a short summary of changes.
- Acceptance criteria and actual evidence (PASS / FAIL / NOT RUN / BLOCKED).
- Real-use scenario(s) exercised and observations.
- Independent review status and material findings.
- New regression checks and how to rerun them, including red/green evidence when available.
- Unresolved risks, assumptions, blockers, and approval status.
- Relevant artifact paths or links, without exposing secrets.

Use the full report template for high tier or multi-part work. For low tier, a few sentences on what was checked, the evidence, and what remains unverified are enough. Do not report unsupported coverage, fabricated test results, or guarantees of correctness.

## Core principle

The output is not the proof. The proof is reproducible evidence that the output satisfies its intended purpose under the conditions that matter.
