# production-system-design

Three Agent Skills for designing distributed systems, defining service contracts and reviewing architecture proposals. Start with what a caller can rely on, who can authorize a change and how the on-call engineer can establish the outcome after a failure.

## Choose a skill

| Skill | Example request |
| --- | --- |
| [`system-design`](skills/system-design/SKILL.md) | “We're building a booking system. Sellers can change availability until payment. Which decisions belong in the same transaction?” |
| [`system-design`](skills/system-design/SKILL.md) | “Two teams have to release quota rules and usage tracking together. Should we merge the services or transfer write authority? Old clients will remain active for two weeks.” |
| [`system-design`](skills/system-design/SKILL.md) | “Our edge cache survived the outage, but a user saw the old address after saving. Which reads can we still serve?” |
| [`service-contract`](skills/service-contract/SKILL.md) | “The reply to a settings update got lost. Can the SDK retry if another tab has changed the same setting?” |
| [`service-contract`](skills/service-contract/SKILL.md) | “Two workers picked up the same job. Which one may publish the result? What if neither runs tomorrow?” |
| [`architecture-review`](skills/architecture-review/SKILL.md) | “Does this ADR guarantee recovery without gaps? Check that claim against the diagram and test results. Keep the review scoped to recovery.” |

## Use locally

```sh
git clone https://github.com/Dankosik/production-system-design.git
cd production-system-design
```

Open a new session in any Agent Skills-compatible harness (Codex, Claude Code, Gemini/Antigravity, Cursor, etc.) at the repository root. [`.agents/skills`](.agents/skills) points to [skills](skills), so the agent discovers `system-design`, `service-contract`, and `architecture-review` from their descriptions—or you can invoke a skill explicitly (e.g. `$system-design` in Codex or `/system-design` where supported). No profile installation is required.

For work in another project, give the agent a readable path to the relevant `SKILL.md`. This also works if your checkout does not support symbolic links. Keep all three folders together under `skills/` so that relative references resolve. The skills work without Python or the evaluation suite.

Share the constraints and primary sources that matter. For independent review, use a fresh context with the original question, a fixed proposal and supporting evidence. Leave out the author's preferred verdict. Label a check performed with the author's history as self-review.

The skills support read-only analysis. A recommendation does not authorize implementation, deployment or replay of live operations.

## One question, two promises

> Can checkout stop waiting for Inventory?

If success means [accepted for processing](evals/tasks/01.md), the store can acknowledge both buyers once it has durably recorded work that its existing worker can resume. If success means [the item is yours](evals/tasks/02.md), only the buyer with a confirmed reservation can receive that assurance. An earlier response can report progress if clients understand the difference.

In both cases, a lost reply leaves the outcome uncertain. The store can recover the original request and ask Inventory for the result under the same ID. Both designs can use the same transport.

## Evaluation

The [evaluation guide](evals/README.md) covers package validation and 30 tasks with separate grading criteria. Eight pairs vary just one condition. Compare runs with and without the skills, grade anonymous answers and inspect which files the agent opened.

## License

Dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.
