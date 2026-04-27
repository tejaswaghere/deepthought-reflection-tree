# Sample Transcript — Persona 1: External / Entitled / Self-Centric

**Character:** Arjun, a mid-level software developer. Three sprint reviews in a row ended badly. He's been
staying late, feeling overlooked, and frustrated that his team isn't pulling their weight.
This is Tuesday at 8:47pm.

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

**USER → 4. Frustrating**

*(A1_Q_DAY.answer = "Frustrating" | signal added: axis1:external)*
*(A1_D1 routes to A1_Q_LOW because answer is in [Exhausting, Frustrating])*

---

**QUESTION**
You said "Frustrating". When things got difficult today, what was your first instinct?

  1. Figure out what I could still control
  2. Find a workaround, even if imperfect
  3. Wait and see if the situation sorted itself out
  4. Feel stuck — there wasn't much I could do

**USER → 3. Wait and see if the situation sorted itself out**

*(signal added: axis1:external | axis1 tally: external=2, internal=0)*
*(A1_D2 routes to A1_R_EXT because external > internal)*

---

**REFLECTION — A1_R_EXT**
A hard day pulls the eye outward — to what others did, or didn't do, or what circumstances allowed.

That's honest. But somewhere in today, you made at least one call.

What was it? Hold that thought as we move forward.

*(signal added: axis1:external)*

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

**USER → 4. I felt others weren't carrying their share**

*(signal added: axis2:entitlement | axis2 tally: entitlement=1, contribution=0)*

---

**QUESTION**
When your work went well today, what was the first thing that crossed your mind?

  1. Did anyone notice?
  2. Good — now how do I use this momentum tomorrow?
  3. How can the team build on this?
  4. Did I get what I deserved from this?

**USER → 1. Did anyone notice?**

*(signal added: axis2:entitlement | axis2 tally: entitlement=2, contribution=0)*
*(A2_D1 routes to A2_Q_RECEIVE because entitlement > contribution)*

---

**QUESTION**
It sounds like today felt unbalanced. What were you hoping to receive that you didn't?

  1. More recognition for the work I put in
  2. More support or backup from my team
  3. A clearer signal that my effort matters
  4. Fairer distribution of workload

**USER → 1. More recognition for the work I put in**

*(signal added: axis2:entitlement | axis2 tally: entitlement=3, contribution=0)*
*(A2_D2 routes to A2_R_ENTIT because entitlement > contribution)*

---

**REFLECTION — A2_R_ENTIT**
Wanting recognition and fairness is completely valid.

But when that voice gets loudest, it crowds out a different question: what did I give today?

The two coexist — you can want credit AND be genuinely generous. The goal isn't to suppress the
wanting. It's to make sure the giving doesn't disappear because of it.

*(signal added: axis2:entitlement)*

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

**USER → 1. Just me — it was about my work and performance**

*(signal added: axis3:self | axis3 tally: self=1, transcend=0)*

---

**QUESTION**
Did anything you did reach someone beyond your usual circle?

  1. Yes — I helped someone I don't normally work with
  2. Probably not directly, but my work feeds something larger
  3. I wasn't thinking about it — I was heads-down
  4. No, today was entirely self-contained

**USER → 4. No, today was entirely self-contained**

*(signal added: axis3:self | axis3 tally: self=2, transcend=0)*
*(A3_D1 routes to A3_Q_NARROW because transcend < 1)*

---

**QUESTION**
Today seemed to pull you inward. What was taking up most of the bandwidth?

  1. A deadline or deliverable that had to happen
  2. A frustration I couldn't quite let go of
  3. Trying to prove something — to myself or someone else
  4. Just survival mode — no room to think bigger

**USER → 2. A frustration I couldn't quite let go of**

*(signal added: axis3:self)*
*(A3_D2 routes to A3_R_SELF because transcend = 0)*

---

**REFLECTION — A3_R_SELF**
Staying focused on yourself isn't always selfishness — sometimes it's exactly what the moment demands.

But meaning at work almost always has an 'us' hiding somewhere inside it.

Tomorrow: find one small moment to widen the frame. It doesn't have to be grand. It just has to
be outward.

*(signal added: axis3:self)*

---

## Summary

**FINAL SIGNAL TALLIES**
- axis1:internal = 0
- axis1:external = 4
- axis2:contribution = 0
- axis2:entitlement = 5
- axis3:transcend = 0
- axis3:self = 4

**DOMINANT PROFILE: external + entitlement + self-centric**

---

**SUMMARY NODE (interpolated)**
Today's picture:

— On agency, you leaned external. Circumstances had a louder voice today — and you noticed.
— On contribution, you leaned entitlement. You wanted more than you received — which is worth understanding.
— On radius, you leaned self-centric. Your frame was narrow today — and that's honest data.

One thing worth sitting with: A hard day, honestly mapped. The starting point for tomorrow is a
single small act of agency. Just one.

Reflection is practice, not performance. The noticing is enough.

---

**END**
See you tomorrow. Get some rest.

---

## Path Trace

```
START → A1_Q_DAY → A1_D1 → A1_Q_LOW → A1_D2 → A1_R_EXT → BRIDGE_1_2
      → A2_Q_OPEN → A2_Q_CREDIT → A2_D1 → A2_Q_RECEIVE → A2_D2 → A2_R_ENTIT → BRIDGE_2_3
      → A3_Q_OPEN → A3_Q_IMPACT → A3_D1 → A3_Q_NARROW → A3_D2 → A3_R_SELF
      → SUMMARY → END
```

**Total nodes visited: 20 of 28 (the other 8 are on alternate branches)**
