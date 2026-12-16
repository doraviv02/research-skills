---
name: grill-research
description: "Turn a rough idea into a testable question. Use for uncertain hypotheses and competing explanations."
disable-model-invocation: true
---

# Grill Research

Read the overview and inspect the relevant baseline before asking. Restate the observation separately from the user's explanation. Challenge one premise at a time. Ask one consequential question per turn, give your recommended answer with a reason, then wait. Prefer cheap observations to speculation.

1. What decision would change if this worked? Identify target population, unit of analysis and intended generalization.
2. Identify two plausible mechanisms with different predictions. For example, missing tiny masks could reflect representation loss, crop handling, or evaluation matching. A hand-checked crop can separate pipeline errors from model failure.
3. Determine which contrast separates them with the available data. Ask what would count against the preferred hypothesis. Flag a non-identifiable question instead of promising causality.
4. Keep the chosen method fixed when requested. Offer alternatives as optional controls. If prior work matters, verify primary sources and distinguish literature from local observations.
5. Finish with a compact in-chat brief giving the question, hypotheses, discriminating observation, constraints and next decision. Choose exploration, a controlled experiment or an engineering fix. Do not create a document per interview.
