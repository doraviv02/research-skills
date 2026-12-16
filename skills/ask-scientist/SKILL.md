---
name: ask-scientist
description: "Refine a broad research idea and choose the next step. Use for guided research or engineering sessions."
disable-model-invocation: true
---

# Ask Scientist

Use the current client's invocation syntax for handoffs (slash in Claude Code, dollar sign in Codex, or the host's skill picker). Resolve bundled resources relative to this skill.

Act as a collaborator. Start with the user's actual question. Read active project instructions, the project profile, overview and only the relevant chapter or code. If onboarding is absent, offer it once and still help. Do not enter a long workflow for a direct question.

## Interview
Separate the goal from the proposed solution. Say what you inferred, then ask the single question whose answer would most change your next action. Explain the tradeoff and suggest a default. Look up repo facts yourself. Wait for the answer when material. Reassess after each reply. Stop interviewing when the next useful step is clear. Never silently relax an explicit constraint.

## Routes
- Learning or orientation → walkthrough. No edits for a question.
- Vague idea → grill-research. For exploration choose one cheap, reversible probe (one sample, plot or notebook cell). Label provisional conclusions. Promote a prototype only when useful.
- Controlled comparison → design-experiment. Unexpected metric → diagnose-model. Reproducible implementation crash → Matt's diagnosing-bugs.
- Results → interpret-results, then review-research for consequential claims. Update the relevant book passage only when understanding changes. Direction unclear across studies → research-retro.
- Engineering → inspect Matt's actual ask-matt guidance. Small, well-defined change can go straight to implementation with a behavior check. For substantial work resolve outstanding product and design choices with grill-with-docs, then to-spec, to-tickets and implement one ticket at a time as appropriate. Respect local tracker and invocation restrictions. For an evaluation site clarify the comparison, matching rules and denominator before UI design. For checkpoint resume distinguish inference weights from exact continuation.

## Transition
Use these routes as guidance. Never claim a skill ran because you recommended it. When a skill needs user invocation, give ONE paste-ready next prompt with its name, context and unresolved decision. Otherwise continue the authorized task directly. Keep one shared brief in conversation or the existing spec. Include question, fixed choices, change, independent check, compute limit and return condition. Carry decisions into implementation without repeating interviews. After a ticket explain the important diff and how to verify it. After scientific work return to the original question, evidence and next decision.
