# Which histories can the caller observe?

## Can both writers win?

Both callers saw enough capacity. Where does one lose the right to proceed? Name what the system checks, when it checks it and which competing writes it covers. Even individually linearizable reads and writes leave a gap between checking and acting.

Trace the atomic unit through every writer, including imports and stored routines. A unique request ID excludes repeating that ID. Two distinct requests can still claim the same resource. Try writes to different rows constrained by one total. Compare a shared conditional change with serializable execution and whole-operation retry, or [disjoint rights](partitioning.md) across stores.

Check both replies and a fresh observation after commit or abort. Locate actual transaction boundaries, including implicit commits and partial rollbacks. A trigger can run before a later abort. Identify any external action that survives it. If the commit reply is lost, seek [outcome evidence](../../service-contract/references/retry.md) before repeating effects. For PostgreSQL use postgres-transaction or postgres-schema when available to check enforcement on the actual engine.

## How fresh must this read be?

Try a different replica or gateway after a successful operation. Must the reader see their own write, retain the newest version already seen, or observe every change completed before this read? Scope that promise to a session, object or transaction. A serial order of transactions alone need not preserve real-time order. Eventual convergence alone sets no time bound.

For a fixed set of N replicas, R + W > N gives overlap between a read of R and a completed write to W. Check membership, version selection and visibility of partial writes. Can a read expose an unfinished write that the next read misses? For a version floor, establish where it survives a reconnect and what happens when no eligible copy answers in time. Absence on a lagging copy cannot settle an uncertain write.
