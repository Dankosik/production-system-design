---
name: architecture-review
description: >-
  Review an existing architecture, ADR, diagram or migration proposal. Use when
  asked whether a design holds up, where it can fail, or whether its evidence
  supports a claimed guarantee.
---

# Architecture review

Which claim determines the verdict? Fix the proposal version and read the [decision and evidence](../system-design/references/decision.md). Stay within scope. With author history label the result self-review. For independent assignments or a long investigation use [coordination](../system-design/references/coordination.md).

Predict the required outcome, then trace the mechanism. Try a reachable [counterexample](references/challenge.md). Who must know the order and repair a failure?

Stop if the supplied proposal settles the claim. For a remaining dispute go directly to the relevant evidence guide.

- [Retries](../service-contract/references/retry.md), [consumer progress](../service-contract/references/consumers.md) or [timers](../service-contract/references/scheduling.md)
- [Consistency](../system-design/references/state.md), [caches](../system-design/references/cache.md) or [rebuilds](../system-design/references/projections.md)
- [Capacity](../system-design/references/load.md), [planned transitions](../system-design/references/transition.md) or [failover](../system-design/references/recovery.md)

Lead with the verdict. Anchor findings to the proposal, consequence and smallest useful check or correction. Separate contradictions, evidence gaps and acceptable trade-offs. A clean review can end with the scope checked and remaining uncertainty.
