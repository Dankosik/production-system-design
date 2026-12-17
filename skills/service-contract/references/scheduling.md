# What should have happened while nobody was running?

Define the obligation independently of scheduler attempts. Does only the newest complete snapshot matter, or is a separate result due for every business period? Specify the clock, time zone and what a missing or repeated **DST** local hour means.

Pause a timer after its final eligibility check. Let a cancellation or extension succeed, then resume dispatch. Where do they compete atomically on version, state and deadline? Deduplication can still admit the first stale command. If dispatch wins, what can the caller still cancel? Moving the cutoff earlier changes the agreement.

## Try zero launches and two

Compare the expected periods with durable, readable results. A latest-success timestamp can hide an earlier hole. Explain which missed runs may be combined, which must be replayed and whether one period depends on the previous result. Bound catch-up against live work to prevent a **catch-up storm**.

Give a logical run a stable identity across retries. Distinguish each worker attempt. Try a crash after producing output but before publishing it, then a late completion from the superseded worker. Protect both the visible pointer and the underlying content. A conditional registration cannot repair an overwritten file. For effects at another owner follow [consumer recovery](consumers.md).

Show the duty engineer how to find a missing run that never emitted a failure, reconcile an uncertain publication, resume incomplete batches and retire orphaned output safely.
