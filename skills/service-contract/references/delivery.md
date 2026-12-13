# What can the caller stop waiting for?

For each handoff, finish the sentence “After this acknowledgement the sender can rely on …”. Check the configured failure domain behind that fact. A transport acknowledgement, a durable obligation and a completed operation can occur at three different times.

- **HTTP or RPC.** Allocate the remaining end-to-end budget across waits, work and retries. Check which layer retries and what happens after cancellation. A server can still owe durable work after the caller leaves.
- **Request and reply through a broker.** The caller can still need an answer before proceeding. Identify the reply route, correlation, what survives a caller restart and who handles late replies.
- **Long operation.** HTTP 202 describes incomplete processing. If acceptance promises eventual handling, identify the durable admission, owner, deadline, authorized status or notification path and terminal states. Resolve cancellation racing with completion.
- **Command, event or stream.** A command asks an owner to decide. An event records a fact. Identify required reactions and what proves each finished. For a replayable stream, state the unit of ordering and where a consumer can safely resume. Test duplicates, gaps and delayed old values across versions.

When moving work off the response path, test the first reply against the oldest supported caller. If it already treats that reply as final, changing the text alone may break the promise. Account for extra state, status reads, queue delay, overload and repair ownership. Explain what gets refused before admission and who can slow the producer. A faster response can still leave the total operation slower.
