---
name: system-design
description: >-
  Design a new system or change an existing architecture. Use when deciding where
  to split or merge services, who may write data, whether to remove a blocking
  call, how to handle peak load, or how to migrate without losing work.
---

# System design

What can a user safely do after the system replies? Start with the [decision and evidence](references/decision.md). Locate the operation that earns that reply and the team that can change its rules.

For a new system, sketch the smallest end-to-end path that could meet the promise. Mark what must change together and what can wait. For an existing system, follow one real operation through its callers, stores and background work. Keep a working path in contention. For a verdict on a fixed proposal use [architecture review](../architecture-review/SKILL.md).

## Where could the decision turn?

Open the material for that question. Stop when the evidence settles it.

- Would the next rule change need two releases? [Boundaries](references/boundaries.md)
- Can the caller stop waiting, repeat a request or learn a late outcome? [Service contract](../service-contract/SKILL.md)
- Can competing writers or a stale read change the answer? [State and storage](references/state.md)
- Will the system still meet its target during a burst or catch-up? [Load and recovery](references/load.md)
- Can old and new versions safely coexist, transfer authority or turn back? [Transition](references/transition.md)

## How much work does this decision warrant?

An understood, reversible choice under one owner may need only a recommendation and its limit. With a real fork, [compare the viable paths](references/compare.md). As harm, uncertainty, coordination across teams or the cost of reversal grows, challenge the consequential assumption before recommending a commitment. For independent work or a long investigation use [coordination](references/coordination.md).

Choose the view that resolves the disagreement. A sequence can settle a lost reply. A table by phase can expose two writers. Before handing off a larger design, read it as the next service owner and the person on call. Reconcile the diagram, contract, failure outcome and rollout. Return a change of guarantee to its owner for decision.
