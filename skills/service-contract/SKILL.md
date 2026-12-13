---
name: service-contract
description: >-
  Decide what a service call or background job promises. Use for lost replies,
  retries, HTTP or RPC versus messaging, duplicate deliveries, stuck consumers,
  missed schedules and overlapping workers.
---

# Service contract

The write committed and the reply disappeared. What will the next attempt observe? Start with the [decision and evidence](../system-design/references/decision.md).

Separate how the request travels, what the caller waits for and who can confirm the business effect. Locate the durable fact that permits each response. Follow success, definite refusal and an unknown result to the caller's next safe action. A timeout ends a wait. The work may still complete.

- Can the same intent arrive twice, or after another change? [Retry and identity](references/retry.md)
- Can the caller stop waiting, especially on an older client? [Delivery](references/delivery.md)
- Can a second worker act, a message block a stream or a checkpoint skip work? [Consumers](references/consumers.md)
- Can a timer fire late or a run be missed or repeated? [Scheduled work](references/scheduling.md)
- Must a new reader replay old events? [Projections and versions](../system-design/references/projections.md)
- Must several effects complete or be repaired together? [Partial success](references/workflow.md)

If one operation settles the question, answer at that boundary. Say what remains safe, why and when that would change. If the proposal reallocates ownership or changes the whole process, take those facts to [system design](../system-design/SKILL.md).
