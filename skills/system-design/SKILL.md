---
name: system-design
description: >-
  Design or change a distributed system. Use for service boundaries, removing a
  blocking call, stale reads and caches, sharding, overload, failover, rebuilding
  data or resuming an export, and moving write authority between services.
---

# System design

What can a user safely do after the system replies? Start with the [decision and evidence](references/decision.md). Locate the operation that earns that reply and its owner.

For a new system, sketch the smallest end-to-end path that could meet the promise. Mark what must change together and what can wait. For an existing system, follow one real operation through its callers, stores and background work. Keep a working path in contention. For a verdict on a fixed proposal use [architecture review](../architecture-review/SKILL.md).

## Where could the decision turn?

Accept explicit scenario assumptions. A proposal's claim still needs evidence. Open a reference only if it could change the answer.

If only response timing changes, use [service contract](../service-contract/SKILL.md). Compare waiting and deferral for an existing caller and a stronger future promise. Stop there when authority and recovery stay fixed.

- Would the next rule change need two releases? [Boundaries](references/boundaries.md)
- Can both writers win, or can a reader go backwards? [State and consistency](references/state.md)
- Can we reuse this value or survive losing the cache? [Caching](references/cache.md)
- Which key distributes the work without splitting a rule? [Storage and partitioning](references/partitioning.md)
- Can a rebuild miss changes or repeat external actions? [Projections and event versions](references/projections.md)
- Can a long read resume or a former member still download it? [Exports and access](references/exports.md)
- Will peak load, retries or catch-up exhaust capacity? [Load and overload](references/load.md)
- Can the standby take writes or several stores recover together? [Failover and restore](references/recovery.md)
- Can different releases coexist or a planned cutover be reversed? [Transition](references/transition.md)
- Can work be duplicated or missed? [Consumers](../service-contract/references/consumers.md) or [schedules](../service-contract/references/scheduling.md)

## How much work does this decision warrant?

An understood, reversible choice under one owner may need only a recommendation and its limit. For competing allocations of responsibility, [compare the viable paths](references/compare.md). As harm, uncertainty, coordination across teams or the cost of reversal grows, challenge the consequential assumption before recommending a commitment. For independent work or a long investigation use [coordination](references/coordination.md).

Choose the view that resolves the disagreement. A sequence can settle a lost reply. A table by phase can expose two writers. Before handing off a larger design, read it as the next service owner and the person on call. Reconcile the diagram, contract, failure outcome and rollout. Return a change of guarantee to its owner for decision.
