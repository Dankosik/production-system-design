---
name: service-contract
description: >-
  Decide what a service call or background job promises. Use for lost replies,
  retries, HTTP or RPC versus messaging, duplicate deliveries, stuck consumers,
  missed schedules and overlapping workers.
---

# Service contract

The write committed and the reply disappeared. What will the next attempt observe? Start with the [decision and evidence](../system-design/references/decision.md).

Separate delivery, what the caller waits for and who can confirm the effect. Identify the durable fact behind each reply. Follow success, refusal and an unknown outcome to the caller's next safe action. A timeout ends a wait. Work can continue. A caller returning to this incident may have only the receipt. Can they tell what finished, what remains owed and where to verify an uncertain outcome?

- Same intent after another change? [Retry and identity](references/retry.md)
- Can an older client stop waiting? [Delivery](references/delivery.md)
- Duplicate workers, blocked messages or skipped records? [Consumers](references/consumers.md)
- Late timers or missing runs? [Scheduling](references/scheduling.md)
- Replaying historical formats? [Projections](../system-design/references/projections.md)
- Several effects to finish or repair together? [Partial success](references/workflow.md)

Stop at one contract when it settles the question. Revisit [system design](../system-design/SKILL.md) if responsibility must move. When callers, consumers or failure paths span disjoint sources or warrant an independent check, use [coordination](../system-design/references/coordination.md).
