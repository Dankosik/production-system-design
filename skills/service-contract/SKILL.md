---
name: service-contract
description: >-
  Decide what a service call promises. Use when a reply is lost, a client wants
  to retry, a command might run twice, or a caller could wait for a result
  through HTTP, RPC, a queue or an event.
---

# Service contract

The write committed and the reply disappeared. What will the next attempt observe? Start with the [decision and evidence](../system-design/references/decision.md).

Separate how the request travels, what the caller waits for and who can confirm the business effect. Locate the durable fact that permits each response. Follow success, definite refusal and an unknown result to the caller's next safe action. A timeout ends a wait. The work may still complete.

- Can the same intent arrive twice, or after another change? [Retry and identity](references/retry.md)
- Does a deadline, message, stream, long operation or older consumer change the outcome? [Delivery](references/delivery.md)
- Must several effects complete or be repaired together? [Partial success](references/workflow.md)

If one operation settles the question, answer at that boundary. Say what remains safe, why and when that would change. If the proposal reallocates ownership or changes the whole process, take those facts to [system design](../system-design/SKILL.md).
