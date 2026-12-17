# Can we limit demand before accepting work?

When capacity drops, what still gets admitted, who waits, and what gets **load-shed** before acceptance? Bound **retry storms** (retry amplification), apply **backpressure**, reserve capacity for critical traffic, and isolate noisy tenants. A deeper buffer buys time at the cost of delay, storage and eventual replay.

Trace one failure through each retrying layer. If every attempt can restart the layer below, multiply total attempts per layer, including the first. Check how many fit the original deadline. Compare the resulting peak across replicas with the bottleneck's budget. Jitter spreads attempts but cannot pay for them.

Locate the first exhausted pool, slot or queue. Bound both **concurrency** (in-flight work) and arrival rate. Which caller slows down on rejection? Include fallback traffic, warm-up and probes. A **fallback storm** that sends every miss to a failing dependency can prevent recovery. Restore traffic in steps using timely useful completions, saturation and oldest outstanding age. Give the operator a condition to step back.

If admitted work remains when capacity returns, check [backlog and deadlines](catch-up.md).
