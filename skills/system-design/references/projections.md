# Can we rebuild this view without changing the world?

Decide whether readers need current state or every historical change. A snapshot can recover state after log retention expires. It may omit the very transitions a history consumer promises to report.

## Where do snapshot and changes meet?

Identify the position covered by the snapshot for each source and the first change applied after it. Try a delete during copying, a late snapshot row and a restart before the checkpoint. Prove coverage and handle overlap. Budget retained log space throughout copy and catch-up. If the gap is already outside retention, name the new baseline or leave completeness unresolved.

Distinguish event identity, entity revision and format version. A full replacement may supersede an earlier value. A delta may require every predecessor. Preserve **tombstones** (deletion evidence) through the oldest possible replay and distinguish a recreated identity from its predecessor.

## What does the oldest record mean?

Check a current reader against the oldest reachable payload and a rollback reader against new writes. A parseable value can change units, defaults or meaning. Choose versioned **upcasting** (schema conversion), a proven narrower replay range, or an explicit stop on unsupported history.

Keep rebuilds separate from live notifications and irreversible commands. Compare keys, values, missing records and consumer-visible results at a common position. Equal counts can conceal substitutions. Explain how reads continue, when to switch, and how long the old view stays usable.
