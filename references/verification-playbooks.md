# Domain verification playbooks

Select relevant checks according to the acceptance contract. These are starting points, not required thresholds. Use project-specific thresholds and evidence.

## Test strength (any codebase)

- A test suite is only as good as the wrong code it rejects. If the project already uses a mutation-testing tool (for example mutmut, Stryker, or PIT), run it on the changed code and look at surviving mutants. Otherwise, hand-apply one or two plausible wrong changes in a scratch copy.
- For rules that must hold across many inputs (ordering, round-trips, totals that never go negative), property-based testing tools such as Hypothesis or fast-check find cases that hand-picked examples miss.
- Keep a few checks the builder did not write or see, such as reviewer-chosen inputs or a held-out fixture, so a solution tuned to the visible tests is caught.
- Treat any edit to an existing test, fixture, snapshot, or CI threshold as part of the change under review, and justify it in the report.

## Web applications and APIs

- Run the app locally or in a safe test environment. Exercise the changed feature and adjacent journeys through browser or public API interfaces.
- Verify controls, links, state changes, loading and failure states, persistence, input validation, authorization boundaries, and relevant viewport sizes.
- Assert expected outputs using independent fixtures or calculations. Capture screenshots for visual requirements and request/response or assertion results for behavior.
- Example: a cart containing two items at $10 each with a 10% discount should show $18 before tax and shipping; the displayed total must change to $18 when the code is applied, without a page reload. An invalid code must not alter the total. Use these values only as illustrative fixture inputs.

## AI, ML, LLMs, VLMs, and agentic systems

- Define task-specific metrics, evaluation datasets, baselines, and acceptance thresholds before tuning. Keep holdout data separate from training and tuning.
- Evaluate actual inference through the intended interface on representative samples, edge cases, and known failures. Check output schemas, preprocessing/postprocessing, and error behavior.
- Where relevant, measure quality, latency, throughput, memory, and resource consumption under a documented environment, model revision, configuration, seed, and workload. Do not invent metric values or thresholds.
- For stochastic outputs, use agreed repeated trials and aggregate metrics rather than exact text matching unless exact output is a requirement. Report variability and limits. Say which measure the contract needs: "succeeds at least once in k tries" (pass@k) suits tasks where one good answer is enough; "succeeds in all k tries" (pass^k) suits user-facing behavior that must be consistent. A 75% per-try success rate gives only about 42% for three in a row.
- Run each trial in a clean, isolated environment. Shared state, such as files or git history left by earlier runs, can leak answers and make failures correlated.
- Grade the final outcome rather than requiring one exact sequence of steps; use step-level checks only as extra constraints (for example, no forbidden tool calls).
- Read a sample of actual outputs or transcripts, not only the scores. A low score can come from a broken task or an unfair grader, and a task that fails on every trial is more likely broken than impossible. Give each evaluation task a reference solution that passes, to prove it is solvable.
- Include cases where a behavior should happen and cases where it should not, so that a system is not rewarded for always doing it or never doing it.
- Keep regression evaluations near a 100% pass rate to catch backsliding. Capability evaluations start low; once one saturates near 100%, move it to the regression set and add harder cases.
- For agent workflows, inspect tool arguments and outcomes, grounding, unauthorized actions, prompt-injection resistance, retries, and termination. Test tool failures in a sandbox.
- Use deterministic checks for schemas, permissions, arithmetic, known invariants, and structured expectations. Use independent rubric-based judges for semantic quality, one judge call per quality dimension, with an explicit "cannot judge" option, calibrated against labeled examples when feasible (see the rubric template). Do not call an LLM judgment deterministic.
- Convert discovered failure cases into persistent evaluation fixtures, avoiding leakage into held-out benchmarks. Rerun relevant baseline and regression evaluations after changes.

## Automations and integrations

- Run one representative end-to-end example in a sandbox or with a mock destination. Observe trigger, transformation, external call, final state, and result.
- Exercise relevant failure cases, retries, duplicate events, partial failures, and idempotency.
- Before re-running a job that already ran partly or wrongly, find out what it already did (who was emailed, which records changed) and limit the re-run so nothing is done twice. Show that scope in the approval request.
- Require explicit authorization before live messages, payments, destructive writes, or production actions. Test with fake recipients and test accounts where possible.

## Reports, spreadsheets, and research deliverables

- Reconcile numerical claims with original inputs, verify formulas and units, and sample or exhaustively check material calculations as appropriate.
- Trace key factual claims to supplied evidence. Check citations, dates, definitions, totals, and consistency across text and tables.
- Use a fresh reviewer to flag unsupported statements, omitted caveats, and contradictory evidence.
- Where applicable, convert recurring mistakes into validation scripts or spreadsheet integrity checks.

## Slides, documents, and visual artifacts

- Open or render the final artifact, inspect every page or slide, and check legibility, clipping, alignment, missing content, and required branding.
- Verify that data and labels match source material. Test links or interactions when applicable.
- Capture actual rendered previews as evidence; a generated preview of an imagined artifact is not verification of the delivered file.

## Production and infrastructure changes

- Validate configurations and changes in an isolated environment; exercise relevant readiness, health, failure, and recovery behavior.
- Establish rollback or recovery steps, expected monitoring signals, and permitted rollout scope.
- Obtain explicit authorization before consequential production changes. Do not interpret green CI as production approval.
- After an authorized release, check the agreed operational signals and report observations without claiming long-term reliability from a short test.
