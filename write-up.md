# Write-Up: Design Rationale for the Daily Reflection Tree

**Tejas Waghere** | DeepThought CultureTech Fellowship Assignment

---

## 1. Why These Specific Questions

### The opening question is deliberately vague

The first question — "if today were a word" — is intentionally underdefined. The assignment warned against free text, but constrained choice is not the same as mechanical categorisation. Asking someone to map their entire day to a single word from a short list forces a micro-decision that carries emotional weight. The word they pick (or which one *fits least badly*) reveals how they've already framed the day before any question was asked.

This also establishes tone: we're not logging incidents, we're looking at shape.

### Axis 1 — The question I kept rewriting

My first draft of A1_Q_HIGH asked: "What made today successful?" That's a leading question. It implies the person agrees it was successful. The final version — "when something went the way you wanted, what drove it?" — is value-neutral and leaves room for someone who had a mixed day to find one moment and examine it.

The four options map to internal/external locus without being obvious about it. "I prepared well" and "I adapted when the plan changed" are both internal (agency over process; agency over response). "The team lined up" and "it just worked out" are both external — one credits others, one credits luck. Neither is framed as wrong. This is the no-moralising principle applied in the question design itself.

### Axis 2 — Entitlement is invisible to the person holding it

The hardest design challenge in Axis 2 was writing options that surface entitlement without triggering defensiveness. The Organ (1988) OCB literature is clear: entitled employees don't experience themselves as entitled — they experience themselves as undervalued. So every option had to be written from inside that experience.

"I felt my contribution wasn't being recognised" is a valid feeling. "I felt others weren't carrying their share" is also a valid feeling. Neither is wrong. But both, when chosen, signal a specific orientation — and the follow-up questions (A2_Q_RECEIVE) let the employee articulate what they were actually hoping for, which is where the insight lives.

### Axis 3 — Widening the frame without moralising

Maslow's 1969 paper ("Various meanings of transcendence") is rarely cited in organisational contexts — most people top the pyramid at self-actualisation. But his argument is practically useful: people in "transcendent" mode suffer less at work not because their problems disappear, but because problems get contextualised inside something larger. The questions in Axis 3 aren't trying to shame someone for being self-focused — survival mode is real, deadlines are real. The question is whether there's any bandwidth left for the wider frame, and if so, what opened it.

---

## 2. How I Designed the Branching

### Two types of routing, used at different moments

**Literal answer matching** (A1_D1): The first decision node routes based on the exact word the employee chose for their day. "Productive" or "Mixed" go to the high-agency branch; "Exhausting" or "Frustrating" go to the low-agency branch. This is fast and appropriate here because the word choice is itself the signal — we don't need to accumulate evidence before routing.

**Signal tally matching** (A1_D2, A2_D1, A2_D2, A3_D1, A3_D2): All subsequent decision nodes look at the accumulated tally of signals. A single question's answer shouldn't lock someone into a reflection they don't fit — but a pattern across two questions is more reliable. The tally approach is statistically weak by design (it's just counting, not weighting), but for a 5-minute reflection tool, that's appropriate.

### The key tradeoff: depth vs completeness

I chose not to branch further within each axis (i.e., I don't have A1_Q_HIGH_INT and A1_Q_HIGH_EXT as separate nodes). The reason is readability: the tree already has 28 nodes and produces 8 distinct summary profiles. Adding another layer would double the question count without doubling insight. The questions I have are already carrying a lot of psychological weight — adding more nodes would dilute the experience.

What I *would* add with more time: a "depth probe" node type — a single optional follow-up triggered when the tally is close (e.g., axis1:internal == axis1:external). This would ask a tiebreaker question and be much more nuanced without blowing up the tree size.

### The summary as the payoff

The summary node is the hardest node to write because it has to feel personal without being generated. The interpolation produces 8 distinct `closing_insight` variants (2^3 combinations of the three dominant signals). Each variant is written to feel like a wise colleague — not a grade, not a diagnosis. The goal is one sentence that makes the employee think "that's actually useful" before they close the tab.

---

## 3. Psychological Sources

| Axis | Core Source | How Applied |
|---|---|---|
| Axis 1 | Rotter, J.B. (1966). *Generalized expectancies for internal versus external control of reinforcement.* Psychological Monographs. | Internal/external signal design; question options deliberately map to the original LOC scale items without being survey-like |
| Axis 1 | Dweck, C.S. (2006). *Mindset: The New Psychology of Success.* | "I adapted when the plan changed" as a growth-mindset option; reflection text emphasises improvement potential |
| Axis 2 | Campbell, W.K. et al. (2004). *The narcissistic personality inventory: Factor structure in a college sample.* | Entitlement operationalised as "deserving more independent of contribution" — reflected in A2_Q_CREDIT options |
| Axis 2 | Organ, D.W. (1988). *Organizational citizenship behavior: The good soldier syndrome.* | Contribution operationalised as OCB: discretionary, beyond formal requirements, not driven by recognition |
| Axis 3 | Maslow, A.H. (1969). Various meanings of transcendence. *Journal of Transpersonal Psychology.* | Axis 3 is structured around the self → team → other → end-user spectrum, mapping to Maslow's transcendence levels |
| Axis 3 | Batson, C.D. (2011). *Altruism in humans.* Oxford University Press. | Perspective-taking framed as cognitive, not emotional — "a specific person who needed something from me" is perspective-taking language |

---

## 4. What I'd Improve With More Time

**1. A tie-breaker node.** When axis signals are equal (e.g., 1 internal + 1 external), the current tree routes to the "internal" reflection by default (because `>=` is satisfied). A smarter design would trigger a third question to break the tie before reflecting.

**2. Cross-axis interpolation in reflections.** Currently each reflection only references its own axis. A richer tree would let A2_R_ENTIT say something like "You saw your agency earlier — can that same seeing help you notice what you gave today?" This makes the axes feel connected, not sequential.

**3. A "continuity" layer.** The tree resets each day. A production version would track week-over-week signal trends — "This is the third consecutive day you've leaned external on agency" — making the reflection feel less like a standalone quiz and more like a relationship.

**4. Tone calibration by Axis 1 result.** If someone lands on A1_R_EXT (external locus), the subsequent Axis 2 and 3 questions could be slightly reframed to be gentler — they've already had a hard day and their self-efficacy may be lower. This would require parameterised question text, which the current schema supports (via interpolation) but I didn't implement.

---

*Total word count: ~890 words*
