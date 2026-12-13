---
name: architecture-review
description: >-
  Review an existing architecture, ADR, diagram or migration proposal. Use when
  asked whether a design holds up, where it can fail, or whether its evidence
  supports a claimed guarantee.
---

# Architecture review

What claim would you have to disprove to change the verdict? Fix the proposal version and read the [decision and evidence](../system-design/references/decision.md). Review the supplied scope. A fresh reviewer works directly from that snapshot. If you have the author's history, label the result self-review. For arranging a separate review or preserving a long investigation use [coordination](../system-design/references/coordination.md).

Predict the outcome from the promise before tracing the mechanism. Use a [counterexample](references/challenge.md) where a credible failure would matter. Check who must know the sequence and recover it. A design can be correct yet force every caller to implement the same fragile rule.

If the proposal itself settles the claim, stop investigating. Otherwise open only the disputed dependency — a [lost reply](../service-contract/references/retry.md), [stale read](../system-design/references/state.md), [capacity assumption](../system-design/references/load.md) or [mixed-version handoff](../system-design/references/transition.md).

Lead with the verdict on the claim. Anchor findings to the proposal, rank by consequence and give the smallest check or correction that would settle each one. Separate demonstrated contradictions, missing evidence and acceptable trade-offs. Preserve sound decisions. A clean review can end with the scope checked and what remains unknown.
