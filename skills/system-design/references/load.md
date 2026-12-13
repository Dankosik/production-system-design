# Can old work finish while new work arrives?

State the service objective from the caller's side. Define the eligible population, success, latency or freshness threshold and observation window. Account for accepted work that never completes. Mark measured inputs with the source and interval. Use ranges or a break-even value for the rest.

## Find the limiting resource

Follow a representative request and the busiest tenant or key. Convert arrivals into downstream attempts, bytes, concurrency and cost using fan-out, retry policy, service time, retention and replicas as relevant. Show units. In steady state, mean in-flight work is throughput times mean time in the system. Bursts can exhaust slots before the mean looks dangerous.

Budget serial waits and the slowest required parallel path, including queue time. Adding component percentiles does not give the end-to-end percentile. Look for shared failure domains before multiplying availability estimates. Identify the trace or load measurement that could reverse the recommendation.

## Compare normal, impaired and recovering service

When capacity drops, what still gets admitted, who waits and what can be shed before acceptance? Bound retry amplification, reserve capacity for critical traffic and isolate noisy tenants. A deeper buffer buys time at the cost of delay, storage and eventual replay.

Trace one failure through each retrying layer. If every attempt can restart the layer below, multiply total attempts per layer, including the first. Check how many fit the original deadline. Compare the resulting peak across replicas with the bottleneck's budget. Jitter spreads attempts but cannot pay for them.

Locate the first exhausted pool, slot or queue. Bound both in-flight work and arrival rate. Which caller slows down on rejection? Include fallback traffic, warm-up and probes. A fallback that sends every miss to a failing dependency can prevent recovery. Restore traffic in steps using timely useful completions, saturation and oldest outstanding age. Give the operator a condition to step back.

For like-sized work, a constant-rate estimate uses backlog B in items, new arrivals λ and useful completions μ in items/s under concurrent load. Backlog grows by (λ − μ) × seconds during overload. Catch-up takes about B / (μ − λ) seconds only if μ > λ and spare capacity reaches old work. A deadline D requires at least λ + B/D. Check per-partition bottlenecks, recovery traffic and recipient limits. Use work units or intervals when rates or job sizes differ.

Give the operator a signal and action. Compare age of the oldest outstanding item and progress against durable admissions and final effects. Missing work and a slow consumer can both produce a quiet queue. Identify who can reconcile gaps, pace replay without duplicate effects, and declare recovery on evidence.
