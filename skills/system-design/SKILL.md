---
name: system-design
description: >-
  Design or change a distributed system. Use for service boundaries, code vs
  data/model rules, write races and consistency, stale reads and caches,
  sharding, capacity and overload, backlog recovery, failover, rebuilding
  projections, resumable exports, and moving write authority.
---

# System design

What can a caller safely do after the reply? Locate the operation that earns that promise and its owner.

**Ground rules:** Read-only analysis—advice grants no permission to edit, deploy, replay, or experiment; protect private data. Check available contracts, callers, schemas, and config before asking, and separate observed facts, documented guarantees, assumptions, and requirements. Ground to stated requirements and measured or given load—not speculative scale. Keep every service, queue, cache, or extra store **load-bearing**: add one only if deleting it breaks a required promise or measured limit. Keeping a sound design is valid.

For a new system, sketch the smallest end-to-end path: what must commit together and what can wait? In an existing system, trace one real call through storage and background work and keep a working path in contention.

## What could reverse the decision?

Stop if supplied facts already settle the choice. Follow a guide only when an unresolved distinction could reverse the decision:

- Lost replies, idempotency, sync vs async delivery, consumers, timers, outboxes, or sagas? [Service contract](../service-contract/SKILL.md)
- Fixed proposal, ADR, RFC, or migration to test? [Architecture review](../architecture-review/SKILL.md)
- Who must release together? [Boundaries](references/boundaries.md)
- Must code ship for new tenants, verticals, schemas, or phrasing? [Variation and mechanisms](references/variation.md)
- Write races, write skew, or read freshness? [Consistency](references/state.md)
- Can we reuse this value safely? [Caching](references/cache.md)
- Where does the hottest key land? [Storage and partitioning](references/partitioning.md)
- Can we rebuild from history? [Projections](references/projections.md)
- Can a reader resume or lose access? [Exports](references/exports.md)
- What limits throughput or tail latency? [Load](references/load.md)
- Can callers or retries overload a dependency? [Admission and retries](references/admission.md)
- Can backlog drain while new work arrives? [Catch-up](references/catch-up.md)
- Can a standby take writes or restore cleanly? [Recovery](references/recovery.md)
- Can we move authority or reverse a cutover? [Transition](references/transition.md)

## How much work is warranted?

A reversible local choice needs only a recommendation, its price, remaining risk, and what would change it. [Compare](references/compare.md) competing allocations of responsibility when options remain viable. For disjoint primary sources, high reversal cost, or independent critique, use [coordination](references/coordination.md).

Lead with the decision or open choice. Before handing off a larger design, reconcile diagrams, contracts, failure outcomes, and rollout as the next service owner and on-call engineer. Return any change of guarantee to its owner.
