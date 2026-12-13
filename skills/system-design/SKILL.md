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

Start with the unresolved decision. Before opening another file, identify a conclusion it could reverse. Treat guarantees supplied by the task as inputs.

If only the timing of a reply changes, go to [service contract](../service-contract/SKILL.md). Compare waiting with deferral there. What would an existing caller do on receiving the earlier reply? If a later requirement needed a stronger promise, which option would still work? Stop here when the authority and recovery path stay fixed.

- Would the next rule change need two releases? [Boundaries](references/boundaries.md)
- Is the conflict rule, storage choice or acceptable staleness undecided? [State and storage](references/state.md)
- Does a capacity, cost or recovery target determine feasibility? [Load and recovery](references/load.md)
- Must deployments overlap safely, transfer authority or reverse a cutover? [Transition](references/transition.md)

## How much work does this decision warrant?

An understood, reversible choice under one owner may need only a recommendation and its limit. For competing allocations of responsibility, [compare the viable paths](references/compare.md). As harm, uncertainty, coordination across teams or the cost of reversal grows, challenge the consequential assumption before recommending a commitment. For independent work or a long investigation use [coordination](references/coordination.md).

Choose the view that resolves the disagreement. A sequence can settle a lost reply. A table by phase can expose two writers. Before handing off a larger design, read it as the next service owner and the person on call. Reconcile the diagram, contract, failure outcome and rollout. Return a change of guarantee to its owner for decision.
