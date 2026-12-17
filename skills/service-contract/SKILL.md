---
name: service-contract
description: >-
  Decide what a service call or background job promises. Use for lost replies,
  retries and idempotency keys, sync HTTP or RPC versus async messaging,
  duplicate deliveries, stuck consumers, missed schedules, overlapping workers,
  transactional outboxes, sagas, and partial failures.
---

# Service contract

The write committed and the reply disappeared. What will the next attempt observe?

**Ground rules:** Read-only analysis—advice grants no permission to edit, deploy, replay, or experiment; protect private data. Check available contracts, callers, schemas, and config before asking, and separate observed facts, documented guarantees, assumptions, and requirements. Keep every broker, ledger, retry loop, or orchestrator **load-bearing**; keeping a sound contract is valid.

Separate transport delivery, what the caller waits for, and who can confirm the effect. Identify the durable fact behind each reply. Follow success, definitive refusal, and an unknown outcome to the caller's next safe action. A timeout ends a wait—work can continue. If a caller returns with only a receipt, can they tell what finished, what remains owed, and where to verify an uncertain outcome?

Stop if supplied facts settle the contract. Open a guide only when an unresolved distinction could reverse the decision:

- Same intent after a lost reply or interleaved change? [Retry and idempotency](references/retry.md)
- Can an older client stop waiting on sync vs async replies? [Delivery](references/delivery.md)
- Duplicate workers, fencing, poison pills, or offset gaps? [Consumers](references/consumers.md)
- Late timers, DST boundaries, or missed runs? [Scheduling](references/scheduling.md)
- Cross-service commits, outboxes, sagas, or partial success? [Partial success](references/workflow.md)
- Replaying historical formats? [Projections](../system-design/references/projections.md)

Lead with the contract decision, caller-visible outcomes, price, and what could change it. Stop at one contract when it settles the question. Revisit [system design](../system-design/SKILL.md) if responsibility or write authority must move; use [coordination](../system-design/references/coordination.md) when disjoint sources or high reversal cost warrant splitting work or independent critique.
