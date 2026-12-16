---
name: system-design
description: >-
  Design or change a distributed system. Use for service boundaries, removing a
  blocking call, stale reads and caches, sharding, overload, failover, rebuilding
  data or resuming an export, and moving write authority between services.
---

# System design

What can a user safely do after the reply? Start with the [decision and evidence](references/decision.md). Locate the operation that earns that reply and its owner.

For a new system, sketch the smallest end-to-end path. What must change together? What can wait? In an existing system follow one real call through storage and background work. Keep a working path in contention.

## What could reverse the decision?

If only response timing changes, [compare waiting and deferral](../service-contract/SKILL.md) for existing callers and a stronger future promise. For a fixed proposal use [architecture review](../architecture-review/SKILL.md).

- Who must release together? [Boundaries](references/boundaries.md)
- Can both writers win or reads regress? [Consistency](references/state.md)
- Can we reuse this value? [Caching](references/cache.md)
- Where does the hottest key land? [Storage and partitioning](references/partitioning.md)
- Can we rebuild from history? [Projections](references/projections.md)
- Can a reader resume or lose access? [Exports](references/exports.md)
- What limits throughput or latency? [Load](references/load.md)
- Can callers overload the dependency? [Admission and retries](references/admission.md)
- Can old work finish on time? [Catch-up](references/catch-up.md)
- Can a standby take writes? [Recovery](references/recovery.md)
- Can we reverse a planned cutover? [Transition](references/transition.md)

## How much work is warranted?

A reversible local choice may need only a recommendation and its limit. [Compare](references/compare.md) competing allocations of responsibility. As harm, uncertainty, team count or reversal cost grows, challenge the decisive assumption.

What evidence could change the choice and be gathered in parallel? When authorized and worth the handoff, use subagents for those questions. Keep coupled decisions together. For parallel, independent or long work use [coordination](references/coordination.md).

Choose the view that settles the question. Before handing off a larger design, reconcile diagrams, contracts, failure outcomes and rollout as the next service owner and the person on call. Return changes of guarantee to their owner.
