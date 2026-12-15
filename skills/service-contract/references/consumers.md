# What may the next worker do?

Decide who must receive each item. Competing workers can share one queue. Independent subscribers need their own delivery progress. A retained log permits replay within its history. Check the actual routing, retention and acknowledgement settings. A publisher confirmation alone cannot establish that every required subscriber received the item.

## A paused worker returns

Let a claim expire or a partition move while the old worker is inside an external call. The replacement completes first. Follow the old call to its destination. A local completion check may be too late to stop the effect.

Keep the [business identity](retry.md) stable across attempts. Use a separate generation for [authority at the resource](../../system-design/references/recovery.md) when stale owners must be excluded. If the recipient provides neither safe repetition nor authoritative reconciliation, compare the consequences of repeating and withholding the action. State who owns unresolved work.

## What does progress prove?

Interrupt before the effect, after it and before acknowledgement. Early acknowledgement risks loss unless a durable successor has accepted the obligation. Late acknowledgement permits redelivery. Scope any exactly-once claim to the effects actually covered by the transaction.

For ordered input, track the first unfinished delivered item per partition. The largest completed offset can skip a gap. Check whether later effects are allowed to become visible out of order. Limit outstanding claims to work the receiver can sustain.

If a record cannot be processed, what survives acknowledgement? Preserve a recoverable gap and the original identity. Hold dependent effects while independent work proceeds. Show who can correct the record, how replay survives another crash and when the history is complete. Check the replay window against duplicate protection. For a large backlog, budget [recovery capacity](../../system-design/references/catch-up.md).
