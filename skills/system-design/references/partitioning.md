# Which operations still fit together?

Start with the dominant reads and the most expensive incorrect write. Identify lookup keys, ordered ranges, joins, history, size, retention and growth. Can the current store with a better access path meet the target? Price every secondary write, replica and rebuild. Compare keyed storage for independent operations or a derived search or analytical view when its lag is acceptable.

## Where does the hottest key land?

Map the busiest short interval to physical partitions for **hot-key** skew. Follow each mutation into its secondary indexes: a well-distributed primary key can still create a **hot partition** on a secondary index. Adding partitions cannot split a single serial decision.

For each credible key, trace a common read, the most skewed write and a lookup by another key. Count **scatter-gather** partitions contacted. Include slow partitions, global ordering, page boundaries and the cost of refreshing secondary lookups. A time bucket limits history per bucket but may leave all new traffic together.

## What can each partition decide alone?

Test two valid local writes against a global uniqueness rule or limit. Identify the common arbiter and its capacity. If local progress is essential, can the owner allocate disjoint rights? Follow one right through allocation, spend, transfer and interrupted transfer. Remove it from circulation at the source before making it spendable elsewhere. Prevent duplicate grants. Quantify the cost of temporarily stranded capacity and ask whether a local refusal is acceptable.

For [resharding](transition.md), try an old route, an in-flight write and a retry after the move. Check both ownership and lookup results at the same logical position.
