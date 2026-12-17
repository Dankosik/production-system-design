# What makes this copy safe and worth keeping?

Which callers may share a value? Include the tenant, visibility, representation and relevant inputs in that decision. Recheck permissions before serving a hit. For **negative caching** (a cached absence), try creating the resource immediately. An unavailable source has not established absence.

## Where did the value come from?

Delay a fill across a write and invalidation. Can a **stale fill** repopulate an invalidated entry? A version check needs evidence that survives eviction. A fresh fill from a lagging source can still be stale. Carry the source validation time or required revision through every tier. A new local TTL cannot renew the source's evidence. At the hard limit, identify a qualified source within budget or the permitted degraded response.

With cache-aside the application handles misses. With read-through the cache loads values. Trace who batches reads and how direct writers invalidate copies. With write-through check what survives a partial update. With write-behind ask what durable obligation exists at acknowledgement, which intermediate changes may be merged and how to recover a stalled writer.

## What happens at zero hits?

Compare no cache, per-process reuse and a shared tier on the traffic each would actually see. Price saved origin work against lookups, fills, invalidations and fixed cost. Measure the next tier's hit rate among misses from the previous tier.

Replay a hot-key **cache stampede** and a burst of unrelated misses. Can callers use **request coalescing** (singleflight) to share one in-flight fetch across the fleet? Bound waiters and response fan-out. Jitter can spread expiry across keys. Check [origin admission](admission.md) during a cold start, including retries, bypass and refresh. Name what limits that traffic before the origin saturates.
