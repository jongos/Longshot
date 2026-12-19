# Prioritize findings and hold scope

Use when ordering findings, writing the improvement plan, or deciding what belongs in the main report versus a brief aside.

## Consequence comes first

Rank by the consequence supported by the evidence. Keep critical risks visible in the opening summary even when their reach is limited. Describe any inferred human impact as a possibility.

### Consequence tiers (primary sort)

Assign one tier per finding. Use the highest tier the evidenced behavior credibly supports; uncertainty does not automatically lower tier if the stakes are clear.

| Tier | Meaning | Typical severity (not automatic) |
| --- | --- | --- |
| **blocks** | Cannot complete the task, or the interface credibly leads to a wrong irreversible result | critical / high |
| **harms_trust** | Task may appear done while it failed, destructive action is disguised, or saved work is not actually kept | critical / high |
| **friction** | Task can finish with substantial extra steps, memory, waiting or recovery | medium / high |
| **polish** | Minor clarity, layout, wording or preference; task still completes | low / medium |

### Reach within a tier

Compare affected roles or journeys using measured data, an owner statement or an explicitly grounded estimate. Cite the basis. One walkthrough cannot establish frequency. If any finding in a tier lacks comparable reach evidence, skip reach for that entire tier.

Use widespread for most intended users, common for a frequent branch, situational for a specific context and rare for an evidenced uncommon setup.

### Tie-breaking and forbidden shortcuts

- If tiers match and reach is comparable, prefer higher **severity** and higher **confidence** earlier.
- Do **not** multiply tiers into a single score that can bury a blocker.
- Do **not** rank a hypothesis as **blocks** without evidence that matches that consequence.
- Do **not** downgrade **harms_trust** to **friction** because a workaround exists; note the workaround separately.

### Explicit ranking rule (for skill and reports)

Sort the **findings list**, the **opening “most consequential” summary**, and the **improvement plan** using:

1. Consequence tier: `blocks` → `harms_trust` → `friction` → `polish`
2. Reach: `widespread` → `common` → `situational` → `rare`
3. Severity: `critical` → `high` → `medium` → `low`
4. Confidence: `high` → `medium` → `low` (same consequence and reach)

For ranked JSON include `consequence_tier`. Supply `reach` and `frequency_basis` together only when supported. Keep unknown reach explicit in prose. Use optional `out_of_scope_notes` for material incidental observations.

## Scope discipline

Match the user’s stated boundary: one screen, one flow, one component, one role, or explicit exclusions.

- **In scope:** Test and report only what the request authorizes. Infer missing detail only when it changes safe access or success meaning; label inferences.
- **Stay narrow:** A focused request is not permission to run a full-product audit. Do not add journeys, roles or surfaces the user excluded or did not ask for.
- **Out of scope — brief aside:** When something outside the boundary would likely matter, list it in a short **Out of scope** section (one line per item: what was noticed, why it was not tested). Do not expand the review to cover it without new authorization.
- **Suggested coverage:** Keep user-supplied workflows distinct from optional extra journeys; label suggested coverage and do not silently replace the user’s list.

Reconcile before delivery: requested scope, what was attempted, what was blocked, and what was deliberately not tested.