---
name: design-experiment
description: "Plan a controlled comparison and engineering handoff. Use before training, ablations or costly sweeps."
disable-model-invocation: true
---

# Design Experiment

Use the current client's invocation syntax for handoffs (slash in Claude Code, dollar sign in Codex, or the host's skill picker). Resolve bundled resources relative to this skill.

Read the active project profile, baseline implementation and relevant evidence. Keep the plan in the current conversation or existing spec. Clarify one material decision at a time. Do not start paid work on a planning request.

## Before implementation
- Specify question, target population, estimand or metric, direction, practical threshold, uncertainty plan and stopping rule before looking at held-out outcomes. Distinguish exploratory analyses. Reserve final test data.
- Choose the independent unit, group or time split, duplicate checks and train-only transforms. Freeze split IDs, baseline, evaluation code, budget, seed policy and tuning access. Compare paired units when possible. Explain unequal resource tradeoffs.
- List each variant and exactly what changes. Include a cheap falsification check and failure criteria. Separate an engineering acceptance test from a scientific win. A negative result can satisfy the ticket.
- Identify the smallest missing capability. Example handoff to Matt: “to-spec Add selectable feature layers behind a flag. Default outputs must match the frozen baseline on a fixed sample. Preserve split, decoder and evaluation. Compare variants only after parity. Return resolved run metadata and per-scene metrics.” Use grill-with-docs first if product choices remain. Respect user-only commands.
- For execution requests, first verify the actual objects and data against the approved plan before fit and evaluation. See references/verification.md. Refuse silent fallbacks. Start with a small smoke check, then run within budget. Preserve run IDs, configs, code state and failed runs in the existing tracker. Return observed results to interpretation and update the book only for supported changes.
