# Verification templates

Adapt these to the project. They are working templates, not evidence of executed checks.

## Contents

- Acceptance contract
- Feature map
- Independent reviewer prompt
- Rubric for subjective criteria
- Correction register
- Evidence and completion report

## Acceptance contract

```yaml
objective: ""
non_goals: []
assumptions: []
risk_tier: low | medium | high
one_way_doors: []
approval_required_for: []
criteria:
  - id: AC-01
    requirement: ""
    scenario: ""
    input: ""
    expected: ""
    oracle: ""
    verification_method: ""
    required: true
regression_scope: []
independent_review_required: true | false  # always true for high tier; see SKILL.md step 2 for medium
```

For low-risk work, the contract can be abbreviated. Do not omit material safety constraints.

## Feature map

| Feature ID | User goal | Entry point | Steps | Expected outcome | Failure behavior | Check command |
|---|---|---|---|---|---|---|
| F-01 | Apply discount | Checkout | Add item; enter valid code; apply | Total reflects discount | Invalid code rejected; total unchanged | Project-specific E2E command |

Update the map as user-visible features change. Stable feature names let a vague request, such as "the button in the sidebar", be matched to a specific feature and its check command.

## Independent reviewer prompt

```text
Act as an independent reviewer. You did not implement this change.

Inputs: original request, acceptance contract, artifact or diff, relevant source
material, available verification commands, the builder's raw evidence
(commands run, outputs, logs, artifact paths), and risk/approval constraints.

1. Evaluate whether the builder's evidence actually supports each acceptance
   criterion, and rerun key checks yourself where it is safe to do so.
2. Inspect the changed behavior and related user journeys independently.
3. Look for incorrect assumptions, weak assertions, missing negative cases,
   regressions, security or privacy risks, and unauthorized side effects.
4. Attempt to reproduce failures using safe, isolated inputs.
5. Check that tests would fail for the wrong behavior, rather than merely
   agreeing with implementation logic. Try the original bug and at least one
   other plausible wrong implementation (for example, truncation instead of
   division, or an off-by-one boundary) in an isolated copy. Run at least one
   input that the builder's tests do not use.
6. Check the diff for edits to existing tests, fixtures, or CI/scoring
   configuration, and for code that special-cases test inputs or reads
   expected answers. Special-casing or reading expected answers is always HIGH.
   An edited test or fixture is HIGH unless the report justifies it with
   evidence that the old version contradicted the requirements; if it does,
   state whether you accept that evidence.
7. Judge the final outcome against the contract, not whether the builder took
   the approach you would have taken. Record style preferences as LOW.
8. Report PASS, FAIL, or BLOCKED; include criterion IDs, finding severity,
   expected versus actual results, reproducible steps, and limitations. If the
   evidence is not enough to judge a criterion, mark it NOT RUN with the
   reason instead of guessing.

Do not modify the deliverable, authorize deployment, or invent test results.
Do not award a pass simply because existing tests are green.
```

Finding severities (BLOCKER, HIGH, MEDIUM, LOW) and which ones block release are defined in SKILL.md step 5.

## Rubric for subjective criteria

Use this when a criterion, such as the clarity of a summary or the tone of a reply, cannot be checked by code.

```yaml
criterion_id: AC-03
dimension: ""            # one quality per rubric, e.g. "factual grounding"
scale:
  pass: ""               # concrete description of an acceptable output
  fail: ""               # concrete description of an unacceptable output
cannot_judge: allowed    # the judge must say so rather than guess
labelled_examples:       # a few outputs a human has already graded
  - output: ""
    human_verdict: pass | fail
judge: ""                # who or what grades: human, separate model, or both
trials: 1                # raise for stochastic outputs; see playbooks
```

- Grade each dimension separately, with its own judge call, instead of one judge scoring everything at once.
- Before trusting a model judge, run it on the labelled examples and check that it agrees with the human verdicts. Record how often it disagreed.
- Label results from this rubric non-deterministic in the report.

## Correction register

| Check ID | Correction / failure | Invariant | Test path or command | RED evidence | GREEN evidence | Gate / status |
|---|---|---|---|---|---|---|
| REG-001 | Discount applied but total unchanged | Displayed total matches independent arithmetic | Actual test path | Actual failing run | Actual passing run | Local/CI; pending or active |

If a deterministic check is not possible, record the rubric, manual review procedure, and reason.

## Evidence and completion report

```markdown
## Verification report
- Verification status: VERIFIED / PARTIALLY VERIFIED / FAILED / BLOCKED
- Release/action status: NOT REQUESTED / NOT REQUIRED / AWAITING APPROVAL / AUTHORIZED / EXECUTED
  <!-- NOT REQUESTED: the user did not ask for a release or external action.
       NOT REQUIRED: the work has no release or external action (for example, a local analysis).
       AWAITING APPROVAL: an action was requested but needs explicit authorization first.
       AUTHORIZED: approval was given but the action has not run yet.
       EXECUTED: the authorized action ran; record what was done and where. -->
- Changes:
- Risk tier:

| Criterion | Expected | Observed | Evidence | Status |
|---|---|---|---|---|
| AC-01 | ... | ... | command / log / artifact | PASS / FAIL / NOT RUN / BLOCKED |

### Real-use checks
- Scenario, input, observed result, and evidence:

### Independent review
- Reviewer (separate agent, human, or NOT RUN):
- Verdict and findings:
- Changes made after the last review, and whether they were re-reviewed (omit if no review ran):

### Persistent regression checks
- Check ID, path, command, and RED/GREEN observations:
- Correction register and feature map entries (only if the project has no place to keep them):

### Remaining gaps
- Assumptions, limitations, unresolved failures, approval needs:
```
