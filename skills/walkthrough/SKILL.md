---
name: walkthrough
description: "Explain a codebase, trace one sample or quiz the reader. Use for orientation and ownership after large changes."
disable-model-invocation: true
---

# Walkthrough

Default to read-only. Use active instructions, book and actual entry points. If the user asks a narrow question answer it first. Flag discrepancies between the book and code.

Choose the requested depth or start with overview.
- Overview: give a five-minute map of the question, data, training/inference, evaluation and unresolved risk. Draw a compact diagram only when it helps. Identify the three functions most worth reading and why, with paths and symbols. Distinguish scientific changes from plumbing.
- Trace: follow one representative example from source ID to a prediction and metric, including units, transformations, tensor shapes, dtypes, gradient paths and aggregation. Separate observed values from inferred shapes. Prefer a cheap read-only probe when authorized. Demonstrate one failure that ordinary tests might miss.
- Examination: ask the user to predict a value or explain a design choice. Wait for their answer. Give targeted feedback with a relevant code reference, then ask a transfer question such as what breaks if the split unit changes. Do not answer your own quiz immediately.

Close with one independent verification the reader can reproduce. Keep it conversational.
