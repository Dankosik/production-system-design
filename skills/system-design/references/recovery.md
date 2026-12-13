# When can service safely resume?

Separate how much acknowledged work may be lost (RPO) from how long the service may be impaired (RTO). State which failure domain the acknowledgement survives. Compare waiting for remote durability against latency and the ability to accept writes during a partition.

## Two questions before promotion

**Who can still change state?** A leader election selects a successor. Old connections, delayed commands and a paused former owner may still reach storage or an external recipient. Show where that resource rejects obsolete authority atomically with the effect. If using a fencing token, try the old command after the coordinator grants the new token but before the resource observes it. Even an idle resource may need to acknowledge a barrier. A lost barrier reply leaves handoff unproven.

**Which history will the successor serve?** Trace a confirmed write and its retry record through replication, persistence and application. Distinguish retained data from data ready for reads. A healthy replica or an empty queue cannot prove a complete history. If evidence is missing, identify what can still be served, which rights must be withheld and who can accept loss or delay.

If multiple sites may write during a partition, try a locally legal change on each side and merge them. Can both promises still hold? Resolving a value by timestamp can erase an already acknowledged right.

## Restore across stores

Compare receipts, restored state, publication obligations, consumer positions and actual recipient outcomes. Find both missing and already completed effects. Isolate repair from concurrent dispatch and competing repair workers.

Crash the repair after a local change but before external confirmation. On restart, what prevents applying the change twice? Commit evidence of local application with the change or prove replay is safe. Track outstanding delivery separately until the recipient confirms it under the original identity. Stop on conflicting evidence. Verify through the client path under recovery traffic.

When the former writer returns, keep it excluded. Preserve divergent records for reconciliation. Resynchronize it from the accepted history before any [handoff back](transition.md).
