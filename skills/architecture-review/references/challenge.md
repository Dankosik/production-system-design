# Find the first divergence

Derive the expected observation from the contract. Use the proposed mechanism to choose the disturbance. Start from a reachable state and keep the shortest history that matters. Delay one message, let a competing write commit, or restart between an effect and its acknowledgement. Respect the documented ordering and failure model.

At the first divergence, show what each participant has durably recorded, what it believes, what the caller sees and what a restart can recover. Continue through the next retry or reconciliation. If eventual completion is promised, identify the progress assumption and test a permitted interruption that could strand work.

## Would the evidence catch the mistake?

When a protection is decisive, remove just that protection in thought and replay the same history. Name the observation that changes. Also check a permitted operation still finishes. Rejecting everything can pass a safety check. If nothing changes, look for another guard, an unreachable history or a check too weak to discriminate.

A trace permitted by a specified mechanism can contradict a promise. Silence about a mechanism leaves a question. Show how the answer would depend on the missing fact. A hypothetical mutation tests the argument. Label it separately from any executed test or incident.
