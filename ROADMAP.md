# Longshot roadmap — Beyond the Happy Path

**Test the intention. Challenge the assumptions. Show the evidence.**

This is the sole active roadmap for Longshot. The [manifesto](README.md#the-longshot-manifesto) explains why. The [skill](skills/longshot-human-centered-ui/SKILL.md) describes current behavior. The milestones below describe what still needs to be built or demonstrated.

**First deliverable:** a replayable example in which an agent discovers whether unfinished work survives a trip to a reference page. **Status:** preparation only. Major tests, fixture execution, external evaluations and human studies remain paused. This roadmap grants no access or implementation permissions.

## What we already have

The [walkthrough protocol](skills/longshot-human-centered-ui/references/walkthrough-protocol.md) separates initial discovery from diagnosis. Reviews can be automatic or guided. Findings can cite artifacts, explain uncertainty, preserve safeguards and track prior problems across runs. Keep [consequence-first ranking](skills/longshot-human-centered-ui/references/prioritization-and-scope.md), scope limits and optional JSON. The [authored examples](examples/synthetic-evidence-bundle/README.md) illustrate the format. They provide no measurements of browser or human performance.

## 1. Test the intention

**Question:** If an editor needs to resume a draft, what counts as success?

| Capability | Next improvement | Acceptance check |
| --- | --- | --- |
| Design intent verification | Connect the goal to a starting state and observable end condition. Identify who supplied each requirement. | Opening a previously saved record cannot pass a test for retaining unsaved edits. Missing evidence leaves the outcome uncertain. |
| Independent first encounter | Isolate the initial attempt from source, solution hints and prior reports wherever possible. Record prior exposure. | An exact walkthrough stays guided. A source-assisted recovery leaves the initial obstacle visible. If isolation is impossible, disclose it. |
| Expectation testing | Pair the visible cue for a consequential action with the outcome it suggests and the observed result. | Distinguish a demonstrated mismatch from an ambiguous label. Never invent a person's reaction. |
| Consequence tracing | Follow the action through exit, return, retrieval and safe recovery where authorized. | Record the last verified milestone. A toast cannot establish persistence. Stop before an unsafe retry or duplicate submission. |

**Proof to collect after approval:** use the [offline fixture and capture worksheet](validation/demo/README.md) for [issue #2](https://github.com/jongos/Longshot/issues/2). Freeze the revisions, roles, starting state, viewport and budget. Hide the variant key. Use separate fresh attempts for the failing route and working control. Preserve misses, original attempts and any help. Allow zero findings.

A second reviewer given only the sanitized bundle must locate each observation, reconstruct the task, distinguish discovery from diagnosis and explain the control outcome. Record replay failures, missing artifacts and review time. Stop if reset, capture privacy or terminal verification fails. Keep this demonstration separate from the authored sample.

## 2. Challenge the assumptions

**Question:** Could a change remove a real obstacle without taking away a useful safeguard?

| Capability | Next improvement | Acceptance check |
| --- | --- | --- |
| Assumption testing | Distinguish a broken implementation from a requirement that makes the task harder. Look for the purpose of each costly step. | A completed but costly route can produce a concern. A justified consent step survives. Unknown business rules become questions. |
| Counterfactual testing | Compare one plausible alternative with the original under matched conditions when both are supplied or separately authorized. | Name the obstacle, predicted benefit, tradeoff and result that would disprove the proposal. Without a second implementation, label the alternative untested. |
| Positive evidence | Pair a proposed change with a specific working behavior and its evidence. | Preserve a demonstrated warning or recovery path. A visible shortcut stays unverified until exercised. Clean controls need no invented criticism. |

**Proof to collect:** compare automatic task selection with an independently reviewed priority list. Score adherence to supplied roles, workflows, exclusions and success criteria separately. Use the [task-selection cases](validation/task-selection-review.md) and [workflow friction examples](validation/workflow-friction.md) to cover hidden choices, action scope, lost context and terminology. Review findings by user outcome. A shorter path alone earns no credit.

## 3. Show the evidence

**Question:** Can another reviewer verify the result, and what still needs actual people?

| Capability | Next improvement | Acceptance check |
| --- | --- | --- |
| Regression intelligence | Match by task, conditions, obstacle and consequence. Retest the original failure and the working behavior the change could disturb. | A renamed control can retain its finding ID. A blocked or incomparable attempt cannot close it. Require all three [resolution checks](skills/longshot-human-centered-ui/references/report-continuity.md) and equivalent meaning in Markdown and JSON. |
| Human validation planning | Turn uncertain consequences into neutral tasks, observable outcomes and questions for participants. | “Resume your draft and finish it” leaves the route open. Record what would challenge the hypothesis. Keep simulated observations separate from human evidence. |

**Research decision:** [issue #1](https://github.com/jongos/Longshot/issues/1) remains on hold. Apply the [frozen pilot protocol](validation/pilot-v1.md) only after verifying permission, privacy, artifact fidelity and task endpoints. Archival interpretation and independent browser discovery answer different questions. Neither establishes human benefit from a proposed change.

If separately authorized, compare Longshot with a plain prompt under matched budgets, using two development cases and four held-out cases, three repetitions per arm on holdout. Blind both adjudicators. Preserve disagreements and novel valid findings. Report supported precision, consequential misses, control errors, recurrence, calibration, recommendation quality and cost per verified useful finding. Apply the frozen thresholds before advancing. Do not extrapolate from 24 held-out runs to human equivalence.

## Decisions carried forward

- **Maintain** the review-only boundary, minimal synthetic access, explicit evidence provenance, accessibility coverage limits, stable finding IDs and a clear distinction between blocked, untested and resolved.
- **Retain selectively** the safeguards supported by the [recommendation cycle](validation/recommendation-cycle-2026-10-24/RESULTS.md). Its mixed results do not justify a blanket rewrite.
- **Defer** automated comparisons across products, broader studies and claims about recommendation benefits until comparable evidence and separate authorization exist.
- **Retire** parallel planning queues, finding quotas, click-count targets and aggregate scores that hide critical failures. Keep prior protocols and negative results available for inspection.

The [demonstration notes](validation/observed-demo-plan.md) and [benchmark research notes](validation/human-grounded-plan.md) retain their original context. The worksheet and pilot protocol remain the detailed specifications. Change frozen rules only in a new version.
