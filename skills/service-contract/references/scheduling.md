# What should have happened while nobody was running?

Define the obligation independently of scheduler attempts. Does only the newest complete snapshot matter, or is a separate result due for every business period? Specify the clock, time zone and what a missing or repeated local hour means. A delayed timer must still be entitled to act. Recheck the relevant version, state and deadline after an extension or cancellation.

## Try zero launches and two

Compare the expected periods with durable, readable results. A latest-success timestamp can hide an earlier hole. Explain which missed runs may be combined, which must be replayed and whether one period depends on the previous result. Bound catch-up against live work.

Give a logical run a stable identity across retries. Distinguish each worker attempt. Try a crash after producing output but before publishing it, then a late completion from the superseded worker. Protect both the visible pointer and the underlying content. A conditional registration cannot repair an overwritten file. For effects at another owner follow [consumer recovery](consumers.md).

Show the duty engineer how to find a missing run that never emitted a failure, reconcile an uncertain publication, resume incomplete batches and retire orphaned output safely.
