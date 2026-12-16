---
name: maintain-research-book
description: "Revise the living project book by concept. Use after meaningful changes to understanding or implementation."
disable-model-invocation: true
---

# Maintain Research Book

Locate the actual book and its navigation from project guidance. If absent, propose onboarding. Read the overview, relevant chapters and supporting code or run evidence. Identify the exact change in understanding. No change means no article. Avoid adding dated entries, prompt logs or a page per run.

- Keep one short overview with the question, current approach, strongest evidence, major limitation and next decision. Maintain a small roadmap by hypothesis with status and the evidence that would change it.
- Explain concepts once in the most relevant chapter. Replace outdated statements, merge overlapping paragraphs, and link related sections. Preserve the reason discarded approaches failed. Reconcile conflicting results by dataset, metric and protocol. Keep uncertain interpretations labeled.
- Show architecture and transformations with a small Mermaid diagram whose edges match code. Explain the intuition first. Put shapes, math, code links and checks in collapsible details. Consolidate related variants into one table with units, run IDs and caveats. Use only verified numbers. Remove secrets, private samples and sensitive URLs.
- Check if the change affects the overview, diagram, evaluation protocol or other conclusions. Cross-check references. Render Quarto locally with execution disabled when installed and trusted, verify navigation, diagrams and links. Otherwise check sources and disclose the missing render. Do not publish.
- Finish with a short description of what changed in the reader's mental model and which evidence backs it. Highlight decisions that need human judgment.
