---
name: review-research
description: "Audit a scientific claim against code and raw evidence. Use before adopting or reporting consequential results."
disable-model-invocation: true
---

# Review Research

Perform a read-only review. Reconstruct the claim from the user's request and original plan before reading the agent's conclusion. If context is incomplete identify the missing artifact. Never claim an independent replication without executing it.

1. Trace the chain from requested method through config, instantiated estimator or wrapper, data IDs, checkpoint, predictions, aggregation and published number. Look for fallback paths, unreported filters and inconsistent units.
2. Audit leakage, confounders, budget parity, subgroup selection, repeated testing, dropped failures, uncertainty and external validity. Contrast with a simple baseline.
3. Attempt one independent check from raw outputs where feasible. Include a worked edge case that could expose a bug. Do not change code or run costly training for review.
4. Report blockers before caveats. For each give evidence location, impact, test that would resolve it and the narrowest supportable claim. If no issues were found state what remains unverified. Return an explicit verdict of supported, provisional, contradicted or unverifiable. Keep review in the existing discussion unless requested otherwise.
