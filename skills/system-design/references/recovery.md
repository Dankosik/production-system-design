# When can service safely resume?

Give the operator one reopening rule for the failures the agreement covers. Where do writes, authoritative reads and retries go? Keep additional failure scenarios separate from blockers. Distinguish tolerable loss (RPO) from recovery time (RTO).

## Two questions before promotion

**Who can still change state?** After election, old connections, in-flight writes and paused workers can still reach the resource. Where does it reject obsolete authority atomically with the effect? Try an old command after the coordinator issues a new fencing token but before the recipient observes it. Even an idle resource may need to acknowledge a barrier. A lost reply leaves handoff unproven.

**Which history will the successor serve?** Trace a write and its retry record through replication, persistence and application. Retained data may still be unreadable. Health and lag alone cannot prove completeness. With gaps, identify safe service and who can accept loss or delay. Weigh remote durability for new acknowledgements against latency and availability during partitions.

If multiple sites may write during a **split-brain** partition, try a locally legal change on each side and merge them. Can both promises still hold? **Last-write-wins (LWW)** by timestamp can erase an already acknowledged right.

## Restore across stores

Compare receipts, restored state, publication obligations, consumer positions and actual recipient outcomes. Find both missing and already completed effects. Isolate repair from concurrent dispatch and competing repair workers.

Crash the repair after a local change but before external confirmation. On restart, what prevents applying the change twice? Commit evidence of local application with the change or prove replay is safe. Track outstanding delivery separately until the recipient confirms it under the original identity. Stop on conflicting evidence. Verify through the client path under recovery traffic.

Keep a returning writer excluded. Preserve divergent records and resynchronize from accepted history. For a disputed return procedure see [planned handoff](transition.md).
