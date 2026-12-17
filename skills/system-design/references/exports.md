# Does the next page belong to the same result?

Agree on membership, values and order separately. A live list may follow a moving set. A statement as of a cutoff may need every value frozen. A list of IDs preserves only membership. Try changing a sort key, deleting an unread row and correcting an amount between pages.

Separate a position in an ordered query, a cursor held by the database session and a durable checkpoint in the delivered file. Which survives a lost connection? Resume from a stable **keyset cursor** (rather than drifting offsets) only if total order preserves the promised result. Stop after writing a page but before recording progress. How will the reader avoid a gap or duplicate?

Compare bounded pages, a retained snapshot, version history or a materialized file. What resources stay occupied between reads? Price connection time, retained versions, bandwidth, storage and expiry. If the required past values no longer exist, explain what a new export would mean. Verify snapshot lifetime, cursor stability, and driver behavior on the actual database engine (using an engine-specific skill when installed).

## Who can still read it?

Separate authority to request, generate and retrieve. Bind work to its original tenant and resource generation. On a membership change check old links, cached responses and resumed downloads against the actual access contract. A worker can still owe an authorized result to the original tenant. Trace deletion through indexes, backups and later rebuilds. Establish what prevents a late publication or restore from making deleted data visible again.
