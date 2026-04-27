# Sample Transcript — Persona 2: Internal / Contributing / Altrocentric

**Character:** Priya, a product designer at a health-tech startup. Today was a long one — a user
research session in the morning, a tense design review in the afternoon. She stayed an extra hour
to help a new joiner prep for their first client call. She's tired but not resentful.
This is Wednesday at 9:12pm.

---

## Session Start

**SYSTEM**
Good evening.

Before you close the day, let's spend five minutes looking at it clearly.

No scores. No judgement. Just honest questions.

Ready when you are.

---

## Axis 1 — Locus

**QUESTION**
Let's start simply. If today were a word — just one — which would it be?

  1. Productive
  2. Mixed
  3. Exhausting
  4. Frustrating

**USER → 2. Mixed**

*(A1_Q_DAY.answer = "Mixed" | signal added: none)*
*(A1_D1 routes to A1_Q_HIGH because answer is in [Productive, Mixed])*

---

**QUESTION**
You said "Mixed". When something went the way you wanted today, what drove it?

  1. I had prepared — I knew what I was walking into
  2. I adapted when the plan changed
  3. The team or conditions lined up for me
  4. Honestly, I'm not sure — it just worked out

**USER → 2. I adapted when the plan changed**

*(signal added: axis1:internal | axis1 tally: internal=1, external=0)*
*(A1_D2 routes to A1_R_INT because internal >= external)*

---

**REFLECTION — A1_R_INT**
You stayed in the driver's seat today — even when the road was rough.

Noticing your own hand in events isn't arrogance. It's agency. And agency is the only thing you
can actually improve tomorrow.

Carry that forward.

*(signal added: axis1:internal)*

---

**BRIDGE**
You've looked at how you handled things.

Now let's look at what you gave.

---

## Axis 2 — Orientation

**QUESTION**
Think of one interaction you had today. Which of these best captures your role in it?

  1. I helped someone with something outside my lane
  2. I did something extra that nobody asked for
  3. I felt my contribution wasn't being recognised
  4. I felt others weren't carrying their share

**USER → 1. I helped someone with something outside my lane**

*(signal added: axis2:contribution | axis2 tally: contribution=1, entitlement=0)*

---

**QUESTION**
When your work went well today, what was the first thing that crossed your mind?

  1. Did anyone notice?
  2. Good — now how do I use this momentum tomorrow?
  3. How can the team build on this?
  4. Did I get what I deserved from this?

**USER → 3. How can the team build on this?**

*(signal added: axis2:contribution | axis2 tally: contribution=2, entitlement=0)*
*(A2_D1 routes to A2_Q_GIVE because contribution >= entitlement)*

---

**QUESTION**
You leaned toward giving today. What's one thing you offered that wasn't strictly required?

  1. I covered for a colleague who was overwhelmed
  2. I shared knowledge or taught someone something
  3. I flagged a problem before being asked to
  4. Honestly, it was mostly task-focused today

**USER → 2. I shared knowledge or taught someone something**

*(signal added: axis2:contribution | axis2 tally: contribution=3, entitlement=0)*
*(A2_D2 routes to A2_R_CONTRIB because contribution >= entitlement)*

---

**REFLECTION — A2_R_CONTRIB**
Today you gave more than the minimum.

That's not naivety — it's the posture that builds trust, reputation, and meaning over time. The
research on Organizational Citizenship Behavior is clear: discretionary effort is the quiet engine
of high-performing teams.

You're part of why someone else's day went better.

*(signal added: axis2:contribution)*

---

**BRIDGE**
You've looked at how you handled things, and what you gave.

One last lens: how wide was your view today?

---

## Axis 3 — Radius

**QUESTION**
When you picture today's most significant moment, who is in the frame?

  1. Just me — it was about my work and performance
  2. My immediate team — we were all in it
  3. A specific person who needed something from me
  4. The end user or customer we ultimately serve

**USER → 4. The end user or customer we ultimately serve**

*(signal added: axis3:transcend | axis3 tally: transcend=1, self=0)*

---

**QUESTION**
Did anything you did reach someone beyond your usual circle?

  1. Yes — I helped someone I don't normally work with
  2. Probably not directly, but my work feeds something larger
  3. I wasn't thinking about it — I was heads-down
  4. No, today was entirely self-contained

**USER → 1. Yes — I helped someone I don't normally work with**

*(signal added: axis3:transcend | axis3 tally: transcend=2, self=0)*
*(A3_D1 routes to A3_Q_WIDE because transcend >= 1)*

---

**QUESTION**
You kept a wider view today. What made it possible to stay connected to something beyond yourself?

  1. Remembering who ultimately uses what we build
  2. A conversation with someone whose day was harder than mine
  3. Noticing the team's energy, not just my own tasks
  4. It just happened — I wasn't actively thinking about it

**USER → 2. A conversation with someone whose day was harder than mine**

*(signal added: axis3:transcend | axis3 tally: transcend=3, self=0)*
*(A3_D2 routes to A3_R_ALTRO because transcend >= 1)*

---

**REFLECTION — A3_R_ALTRO**
You stayed connected to something beyond just your own story today.

Maslow's later work — the part that gets quietly left out — argued that self-transcendence is the
actual peak: moving from 'what do I need?' to 'what does this situation need from me?'

That shift doesn't suppress your needs. It contextualises them inside something larger, which is
where most meaning lives.

*(signal added: axis3:transcend)*

---

## Summary

**FINAL SIGNAL TALLIES**
- axis1:internal = 2
- axis1:external = 0
- axis2:contribution = 4
- axis2:entitlement = 0
- axis3:transcend = 4
- axis3:self = 0

**DOMINANT PROFILE: internal + contribution + altrocentric**

---

**SUMMARY NODE (interpolated)**
Today's picture:

— On agency, you leaned internal. You owned your responses.
— On contribution, you leaned contribution. You gave more than was asked.
— On radius, you leaned altrocentric. You kept others in your view.

One thing worth sitting with: You showed up fully today. The goal tomorrow is the same — not
better, just present.

Reflection is practice, not performance. The noticing is enough.

---

**END**
See you tomorrow. Get some rest.

---

## Path Trace

```
START → A1_Q_DAY → A1_D1 → A1_Q_HIGH → A1_D2 → A1_R_INT → BRIDGE_1_2
      → A2_Q_OPEN → A2_Q_CREDIT → A2_D1 → A2_Q_GIVE → A2_D2 → A2_R_CONTRIB → BRIDGE_2_3
      → A3_Q_OPEN → A3_Q_IMPACT → A3_D1 → A3_Q_WIDE → A3_D2 → A3_R_ALTRO
      → SUMMARY → END
```

**Total nodes visited: 20 of 28 (same count, entirely different 20 nodes from Persona 1)**

---

## What the Branching Difference Reveals

| Node | Persona 1 (Arjun) | Persona 2 (Priya) |
|---|---|---|
| A1_Q_DAY answer | Frustrating | Mixed |
| A1_D1 routes to | A1_Q_LOW | A1_Q_HIGH |
| A1_Q_* answer | "Wait and see" | "I adapted" |
| Axis 1 reflection | A1_R_EXT | A1_R_INT |
| A2_Q_OPEN answer | "Others not pulling weight" | "Helped someone outside my lane" |
| A2_D1 routes to | A2_Q_RECEIVE | A2_Q_GIVE |
| Axis 2 reflection | A2_R_ENTIT | A2_R_CONTRIB |
| A3_Q_OPEN answer | "Just me" | "End user" |
| A3_D1 routes to | A3_Q_NARROW | A3_Q_WIDE |
| Axis 3 reflection | A3_R_SELF | A3_R_ALTRO |
| Closing insight | "A hard day, honestly mapped..." | "You showed up fully today..." |

The tree produced **completely different conversations** for two employees — same format,
same flow, entirely different psychological terrain. Neither was graded. Both were seen.
