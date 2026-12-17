# Is this the same intent?

Try losing the reply both before and after commit. Interleave a newer action before the retry. Does repeating the original request preserve the new action and every promised side effect? A conditional update can safely return current state even if nobody learns which attempt wrote it. Do not refresh its precondition silently.

HTTP idempotence concerns the intended effect. Responses can differ. A client needs grounds to repeat a non-idempotent request automatically, such as a specific idempotent contract or evidence that it was never applied. Check the application and intermediaries.

## When the caller needs a remembered result

If two identical payloads can be distinct intentions, decide who creates and reuses a stable **idempotency key** before the first send. Bind the key to authorized scope, operation, and payload hash (or meaningful inputs). Define concurrent duplicates, conflicting reuse and which refusals are final. A correlation ID alone need not enforce anything.

Locate the atomic boundary pairing the effect and its recoverable outcome. If the receiver is separate, trace the same intent into its own decision and back. A local “sent” marker cannot settle a remote commit. Decide how a retry or status read finds the authoritative result while work is pending, after completion and after key retention expires. Include delayed messages and operator replay.

Separate the historical outcome from the resource's current state. A later deletion or loss of access can change what the caller may see. Price storage, contention and reconciliation before adding a ledger.
