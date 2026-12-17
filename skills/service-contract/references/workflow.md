# What happens between commits?

Try one local transaction first. If work must cross owners, write down what each can commit alone and what unfinished obligation must survive a crash.

## Can a committed change lose its notification?

Stop the process after commit and before publish. If the committed record already lets a worker recover every required action, use that evidence. Otherwise a transactional outbox can record the change and publication intent together. Account for relay restarts, ordering by business key, cleanup and lag. Stop again after delivery but before marking progress. The receiver still owns duplicate effects and acknowledgement timing.

## Who knows the next step?

Independent reactions to a fact can proceed without a central workflow. For a required sequence with branches, time limits or compensation, locate the owner of progress. Choreography spreads that knowledge among participants. An orchestrator can keep it in one place and incurs durable state, timers, recovery and availability costs.

A saga exposes intermediate commits. Try another operation while the first is unfinished. Which rights must be reserved, conditional or withheld? A compensating action is another fallible business operation. Establish the outcome of an uncertain action before undoing it or use a protocol safe under either outcome. Show what cannot be reversed.

Follow the last externally observable effect. Where is the durable evidence of completion, refusal or unresolved work? Give the operator a way to compare both sides, resume only the missing obligation under the original **idempotency key** and escalate an irreconcilable result.
