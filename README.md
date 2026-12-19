![Longshot](docs/longshot-readme.svg)

# Longshot

**UI/UX Testing for Agents**

## Beyond the Happy Path

**Give your AI agent the ability to question its own work.**

Longshot tests an app or website by following the cues on screen. It checks whether the result matches the goal, shows where the journey broke down and gives you steps to verify a fix. Let it choose the tasks or give it a role and a goal.

[Get started](#give-it-a-goal) · [Manifesto](#the-longshot-manifesto) · [Roadmap](ROADMAP.md) · [Sample report](examples/synthetic-evidence-bundle/report.md) · [Website](https://jongos.github.io/Longshot/)

## Put It to Work

- **Before shipping:** see which cues lead to a core action and where the agent needs help.
- **After an interruption:** check whether drafts, choices and context survive leaving and returning.
- **When “done” is unclear:** distinguish a success message from a result that can actually be found and used.
- **Beyond the default path:** examine relevant keyboard, zoom and narrow-screen conditions.

### What should I fix first?

If you ask about checkout Save, Longshot keeps the review on that control. A keyboard issue mentioned in the supplied header notes can go under **Out of scope** without starting a navigation audit.

Blocked tasks come first, followed by misleading outcomes, recoverable friction and polish. Within a group, Longshot uses evidence about affected workflows, then severity and confidence. A single walkthrough cannot establish how common a problem is.

[Explore four example reviews](docs/evaluation-cases.md) · [See the ranking rules](skills/longshot-human-centered-ui/references/prioritization-and-scope.md)

### What counts as done?

Suppose an export screen says “Queued.” The same evidence supports different conclusions depending on your goal.

| Your goal | What Longshot can report |
| --- | --- |
| Submit the export | **Completed** if the queue receipt identifies the requested export. |
| Get a usable file | **Uncertain** until the file can be opened and its contents checked. |

Longshot records the last verified step and avoids submitting a duplicate. Each finding includes the starting state, actions, observed result and an acceptance test.

Longshot looks for hidden choices, unclear action scope, lost context and terminology that makes the task harder. These checks follow the workflow you need tested.

> Longshot was particularly useful because it shifted the question from “Does the app work?” to “Does the experience make sense to someone trying to create a scene?”

— Agent feedback supplied by the maintainer. [Read the reported scene-creation case study and review example](examples/scene-creation-case-study.md).

On follow-up reviews, Longshot retests the original problem and tracks resolved, recurring and untested findings. [See how comparisons work](skills/longshot-human-centered-ui/references/report-continuity.md).

## Give It a Goal

[Guide a review](GUIDANCE.md): examples for roles, workflows, priorities and success criteria, from a single sentence to a complete brief.

**Automatic by default:** Longshot chooses relevant journeys from the interface and context. **Guided when you want:** define roles, workflows, priorities or success criteria. Provide as much or as little direction as you need.

**Install from the current repository** with the [Skills CLI](https://skills.sh/docs). This command follows the default branch.

```sh
npx skills add jongos/Longshot --skill longshot-human-centered-ui
```

**Install the v0.1.0 preview** if you need that exact version. Download the source ZIP from the [v0.1.0 release](https://github.com/jongos/Longshot/releases/tag/v0.1.0), extract it and open a terminal in the folder containing `skills/`. Run this command there.

```sh
npx skills add . --skill longshot-human-centered-ui
```

```text
Use $longshot-human-centered-ui to test this app using the supplied
test account. Choose the important workflows and report obstacles.
Do not modify the app.
```

For a guided review: “Test the editor role creating and resuming drafts, and the reviewer role approving or returning them. Prioritize preserving work. Use the supplied test accounts; skip administration.”

Longshot also checks successful journeys for hidden workarounds and whether important decisions explain their consequences. Recommendations connect the observed obstacle to a specific change, a check that it helped, and a check that useful behavior still works. A displayed shortcut is not reported as tested until it has been exercised.

Use a compatible agent with authorized browser or application access. [Read the skill](skills/longshot-human-centered-ui/SKILL.md) for the review method and [setup details](REFERENCE.md#install-and-invoke) for alternatives.

## How to Read the Evidence

A follow-up report with no findings can still leave the original problem untested. In the [illustrative two-run bundle](examples/synthetic-evidence-bundle/), opening an existing draft succeeds. That leaves one question unanswered. Does **unsaved** text survive a trip to the reference page?

The [optional JSON export](skills/longshot-human-centered-ui/references/report-schema.json) requires evidence references for completed tasks, verified capabilities, reproduction attempts and passed or failed checks. A reviewer still needs to check what each artifact proves.

Longshot provides an agent walkthrough. Claims about how people feel or how often they succeed require human research.

- [Draft editor demo](validation/demo/README.md) — two offline variants and a replay worksheet are ready. Capture and independent review are pending.
- [Benchmark plan](validation/pilot-v1.md) — candidate sources, scoring rules and a bounded comparison with a plain agent prompt. No human benchmark results are claimed.

## The Longshot Manifesto

**The person who built it already knows how it works.**

The builder knows where to click, what “Save” means and where a draft goes. An agent that built the interface can carry those same assumptions into a review. Give Longshot the job of finding the draft again. Let the interface explain how.

**Begin with a purpose.** Start with what someone needs to accomplish. If the goal is to resume a draft, check whether the unfinished work is still there when they return.

**Question the obvious.** A familiar icon can hide a surprising action. An unconventional control can work well. Judge both by the clues they give and what happens next.

**Follow the consequences.** A click is an action. A confirmation is a message. Completion is an outcome. Follow the task until the result can be verified or the evidence runs out.

**Protect what works.** Before removing a step, ask what it protects. A warning before replacing a draft may be the only chance to keep hours of work.

**Make criticism accountable.** Show the action, the result and why it matters. Explain what would change the conclusion. Leave room for the original design to be right.

Longshot reports what an agent observed. Understanding how people think, feel and behave still requires people.

**Test the intention. Challenge the assumptions. Show the evidence.**

The [Hex Men manifesto](https://github.com/jongos/Hex-Men#the-hex-men-manifesto) asks agents to explain their design decisions. Longshot asks what happened when someone tried to use the result. [Explore the roadmap](ROADMAP.md).

## In the Hex Men Family

| Project | How It Complements This Work |
|---|---|
| [Dazzler](https://github.com/jongos/Dazzler) | Create and refine interfaces, documents and slides. |
| [Style Science](https://github.com/jongos/style-science) | Connect design requirements to measurable checks and evidence. |
| [Spiral](https://github.com/jongos/Spiral) | Find gaps in workflow handoffs, ownership and recovery. |
| [Shatterstar](https://github.com/jongos/Shatterstar) | Simplify products while preserving important tasks. |
| [Mojo](https://github.com/jongos/Mojo) | Make AI outputs clear and direct. |
| [Colossus](https://github.com/jongos/Colossus) | Audit developer-workspace storage and reclaim space through reviewed, explicitly approved exact-file cleanup. |

[Hex Men](https://github.com/jongos/Hex-Men) brings together tools that complement your task.

## Further Reading

[Detailed project reference](REFERENCE.md) · [License and font notices](REFERENCE.md#license)

Created by Jon Gosier. Independent project; no Marvel affiliation or endorsement.
