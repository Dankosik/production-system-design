# When does the old route become unsafe?

List the live combinations that can overlap. An old client may write through a job long after the web fleet upgrades. Include buffered messages, backfills, retries and manual tools. Check what each version reads, writes and interprets, including new states and defaults. Use **expand-and-contract**: deploy compatible readers before producing values that old readers cannot handle. Retire an old path only with evidence that its last user and replay window are gone.

## Moving authority

For each phase and unit of cutover, identify the authoritative writer, legal reads, enforcement point, in-flight work and next safe action. Two destinations can hold data while one owner decides. If proposing **dual-write** concurrent authorities, demonstrate how every contested invariant survives.

- Copy from a consistent point. Order subsequent changes, including deletes, against the copy. Protect newer values from late backfill. Carry intent identities and outcomes for the entire retry horizon. Restrict copy, comparison and repair to the right tenant and privileges.
- Observe the new path without duplicating external effects. Compare meaning at the same position. A count can match despite different owners or values. Price migration traffic and lag.
- At cutover, **drain and fence**: block old admissions and settle or fence outstanding writes at the resource. Capture a final position and prove the destination covers it before granting authority. Bound the pause, including the time needed to abort safely. Decide how callers behave in the gap.
- Trace an old retry after the first new commit. Verify the result remains discoverable and an old worker cannot commit behind the new owner. Can a delayed instruction to reopen writes undo the fence after a later cutover? If you cannot obtain the old writer's final position, use [failover and restore](recovery.md).

## Return path

Distinguish reverting code, routing traffic and restoring authoritative state. Mark the last point where the old side can serve safely. After divergence, demonstrate reverse synchronization and another fenced handoff, or specify forward repair. If the demanded recovery time is unsupported, surface the choice before cutover.

Name the owner, signal and stop condition for each consequential step. Include what proves convergence afterward and what cannot be undone.
