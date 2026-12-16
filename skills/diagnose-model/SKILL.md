---
name: diagnose-model
description: "Investigate anomalous ML behavior with controlled probes. Use for divergence, flat metrics or implausible gains."
disable-model-invocation: true
---

# Diagnose Model

Establish expected vs observed behavior, the last good run and one reproducible command. Preserve the failing configuration. Check that the symptom survives matched train/eval mode, data, transforms and aggregation. Route an ordinary deterministic code failure to Matt's diagnosing-bugs when available.

Rank hypotheses by fit to evidence and cost of ruling them out. Before each probe, predict how each leading hypothesis would change the observation. Change one factor at a time. Stop once the next decision is clear.
- Trace a real example through labels, transforms, masks, shapes, loss terms, gradients and metric. Overlay geometry before and after augmentation.
- For training failure check frozen parameters, optimizer membership, update norms, finite values, learning rate, precision and a tiny batch with stochastic augmentation off. A tiny-batch fit is a diagnostic, not proof of generalization.
- For suspicious gains check split overlap at the source unit, duplicate IDs, future information, preprocessing, checkpoint selection, class balance and a negative control. Recompute a toy metric independently.
- For regressions compare actual environments, resolved config and code changes before tuning anything.

Report observed facts, ruled-out causes, residual uncertainty and the smallest next test. For a confirmed bug add a regression check when authorized. Flag any invalid earlier evidence in the existing book and tracker.
