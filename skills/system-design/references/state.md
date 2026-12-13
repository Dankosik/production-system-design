# Which observation authorizes the next write?

Choose storage from the operations. What must be read by key, range or history, joined, conditionally changed together, retained or erased? Estimate size, skew and write amplification at the required durability. Compare the existing store with a second representation only for a concrete shortfall. Include rebuild time, operational ownership and the cost of keeping two views consistent.

## Try a conflicting history

Let two callers read the same admissible state. Commit one change before the other writes. Which predicate is checked again at commit, over which rows or partitions? A unique constraint can exclude two claims to one key. A total across different keys may still be violated. Verify the actual isolation level, conflict handling and retry scope. Retrying the whole transaction may repeat effects outside it.

Locate the durable record that resolves an uncertain commit. An absent row on a lagging replica cannot establish failure. Check what an acknowledged write survives under the configured replication and promotion policy. Separate the maximum tolerable data loss from the time to restore service.

## Can this reader use a copy?

Name the decisions that tolerate stale data, in units the caller understands. Follow a write, invalidation and late refill in that order. A cache lifetime alone may bound neither source lag nor the age of a refilled value. Decide whether to use a version floor, fall back to the authority, label the result stale or decline the operation. Price a cold cache and unavailable origin together.

For a derived view, define a consistent starting point, change order per key, deletions, gap detection and the check against the source after rebuild. For shared data, carry the authorized tenant and resource scope into keys, indexes, exports, diagnostics and repair. Check what a reader can still see after permission changes.
