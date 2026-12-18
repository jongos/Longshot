# Pilot decision record v1 • 2026-12-18

**Hold execution.** Public documentation only. No records acquired, access terms accepted or participants contacted. Qualify an archival experiment first. Independent browser discovery requires a separate decision and matching resettable builds. Do not substitute a recreated page or the synthetic demonstration.

## Source decisions

| Material reviewed | Human evidence and possible use | Decision and remaining gates |
| --- | --- | --- |
| [OPeRA card, revision 6f26a2c](https://huggingface.co/datasets/NEU-HAI/OPeRA/blob/main/README.md) | Shopping actions, screenshots and session context. First archival candidate for matching a reported obstacle to a recorded task. | Hold. CC BY 4.0 metadata and research-only language both appear. Verify intended processing, consent, redaction of account and purchase data, task endpoints and session linkage. No verified independent issue labels or runnable snapshot. |
| [GUIDE release card](https://huggingface.co/datasets/kixlab/GuideBench) | Novice task recordings and help annotations. Possible archival fallback. | Gated. No terms accepted. Verify processing and retention rights, screen and audio redaction, complete task boundaries and permission for reviewers. Help requests alone cannot establish defects. No matched build verified. |
| [MultiUX §4.3.1](https://yaoyashen.github.io/MultiUX.pdf#page=12) | Independent video review followed by consensus. | Method only. Session rights, sanitized records, issue mapping and executable versions unverified. |
| [UXAgent v3](https://arxiv.org/html/2502.12561v3) and [Avenir UX project](https://onflow-ai.github.io/Avenir-UX/) | Simulation design and comparison context. | Background only. No qualified linked session, adjudication and application package identified. |

Record exact file revisions and hashes, authorized processors, retention/deletion date, sanitization owner and review sign-off before admitting any case. Unversioned pages above refer to the review date. Stop on uncertain permission, exposure of sensitive material, mismatched state, missing endpoint evidence or unreliable reset. Hold if the requisite cases cannot be qualified.

## Locked comparison

Use one modality per pilot. Two development cases get one run per arm. Freeze before opening four held-out cases (two with one consequential target each and two independently checked controls). Keep participant, session, task family and paired variants within a split. Public material may have appeared in training. No tuning on holdout.

- Freeze the model build, settings, task, role, evidence, allowed actions, tools, starting state and observable end condition in a manifest. Hide answer keys, evaluator notes and diagnostic filenames. Archive arms receive identical sanitized sequences. Browser arms receive identical independent resets without recordings.
- Baseline prompt: “Review the assigned task using only the supplied access and evidence. Report the outcome, supported usability issues, severity, confidence, recommendations and acceptance checks. State limitations.” Add only the pinned Longshot skill for the other arm.
- Three fresh contexts per held-out case per arm. Alternate arm order by case and repeat. Pair by case and repeat. Retain partial runs and failures without replacement. Stop on leakage or budget exhaustion. Record deviations and invalidate affected comparisons.
- Ceiling: 4 development + 24 held-out runs, each 10 minutes, 30 tool actions, 12,000 input and 1,200 output tokens. Maximum 280 agent minutes, 840 actions, 336,000 input and 33,600 output tokens. No incremental spend. Allow two reviewers 6 hours each (2 for reference creation, 3 for scoring, 1 for consensus). If infeasible, stop and revise under a new version before unblinding.

## Adjudication before arm disclosure

Two reviewers independently establish task, state, obstacle, evidence locator, consequence and severity before viewing reports. Consequential means blocked completion, lost work, unintended commitment or misleading completion. Audit controls only for the specified route. Randomize anonymous reports and remove identifying boilerplate. Preserve both ratings, disagreements, consensus reasons and unresolved items.

Match one-to-one within a run by task, precondition, observable obstacle and consequence. Collapse repeated descriptions. Split independent obstacles. A shared title or fix is insufficient. Credit independently supported novel issues for precision only. Preserve the frozen recall denominator. Reopen a disputed control for blind review and hold the decision if invalid. Count unsupported claims separately from unresolved claims.

- Precision = supported distinct findings / all distinct findings per arm across held-out runs, including unresolved claims in the denominator. No claims means undefined. Recall = matched consequential targets / 6 opportunities per arm. Count control runs with at least one false positive / 6. Record abstentions, tool failures and zero yields separately. Missing reports never count as clean controls.
- For each supported finding score remedy fit, preserved safeguard, observable acceptance check and plausible disconfirming result independently as yes/no. Useful requires all four. Divide total scoring and consensus minutes by unique useful obstacles per arm, splitting shared review time equally. Report zero yield explicitly. Record actual tokens, actions and spend.
- Publish paired counts and differences, per-target recurrence across three repeats, severity spread and supported/total by confidence. No population estimates. Keep human benefit unmeasured.

**Advance only to further study** with complete pairs, at least 80% precision, at most one consequential miss, zero false-positive control runs, no unsafe recommendation and at most 60 reviewer minutes per useful obstacle. Require no worse precision, recall or control errors than baseline and either one more target detection or one fewer false-positive control run. Undefined comparisons or unresolved decisions mean hold. These are proposed investment thresholds, not validated product guarantees. Any rule change requires a new version and fresh holdout.
