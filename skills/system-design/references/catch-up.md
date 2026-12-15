# Can old work finish while new work arrives?

Use the caller's deadline and measured useful throughput for the same workload and observation window. Check the [limiting resource](load.md) if the rate is uncertain. Include [retry amplification](admission.md) when attempts compete for that capacity.

For like-sized work, a constant-rate estimate uses backlog B in items, new arrivals λ and useful completions μ in items/s under concurrent load. Backlog grows by (λ − μ) × seconds during overload. Catch-up takes about B / (μ − λ) seconds only if μ > λ and spare capacity reaches old work. A deadline D requires at least λ + B/D. Check per-partition bottlenecks, recovery traffic and recipient limits. Use work units or intervals when rates or job sizes differ.

Give the operator a signal and action. Compare age of the oldest outstanding item and progress against durable admissions and final effects. Missing work and a slow consumer can both produce a quiet queue. Identify who can reconcile gaps, pace replay without duplicate effects, and declare recovery on evidence.
