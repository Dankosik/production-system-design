# Which resource limits the service?

State the **SLI/SLO** from the caller's side. Define the eligible population, success, latency or freshness threshold and observation window. Account for accepted work that never completes. Mark measured inputs with the source and interval. Use ranges or a break-even value for the rest.

## Find the limiting resource

Follow a representative request and the busiest tenant or key. Convert arrivals into downstream attempts, bytes, concurrency and cost using fan-out, retry policy, service time, retention and replicas as relevant. Show units. By **Little's Law**, steady-state mean in-flight work is throughput times mean time in the system. Bursts can exhaust slots before the mean looks dangerous.

Budget serial waits and the slowest required parallel path, including queue time. Adding component percentiles does not give end-to-end **tail latency**. Look for shared failure domains before multiplying availability estimates. Identify the trace or load measurement that could reverse the recommendation.

When demand exceeds capacity or retries multiply, check [admission and retry amplification](admission.md). For accumulated work, budget [catch-up while new work arrives](catch-up.md).
