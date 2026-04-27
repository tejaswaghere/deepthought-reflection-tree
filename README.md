# Daily Reflection Tree
### DeepThought Fellowship Assignment — Tejas Waghere

A deterministic end-of-day reflection tool. No LLM at runtime. Same answers → same path. Every time.

---

## Quick Start

```bash
# Run the agent
python agent/agent.py

# Specify a custom tree file
python agent/agent.py --tree tree/reflection-tree.json

# Save a transcript after the session
python agent/agent.py --transcript

# Save transcript to a specific file
python agent/agent.py --transcript --transcript-out my-session.md
```

**Requirements:** Python 3.8+, no external dependencies.

---

## Repository Structure

```
/tree/
  reflection-tree.json    ← Part A: the full tree (28 nodes)
  tree-diagram.md         ← Part A: Mermaid visual diagram + node inventory

/agent/
  agent.py                ← Part B: CLI agent (~300 lines, pure stdlib)

/transcripts/
  persona-1-transcript.md ← External/Entitled/Self-Centric path (Arjun)
  persona-2-transcript.md ← Internal/Contributing/Altrocentric path (Priya)

write-up.md               ← Part A: Design rationale (2 pages)
README.md                 ← This file
```

---

## How to Read the Tree

The tree lives in `tree/reflection-tree.json`. Every node has this shape:

```json
{
  "id": "A1_Q_DAY",
  "type": "question",
  "text": "If today were a word — just one — which would it be?",
  "next": "A1_D1",
  "signal": null,
  "options": [
    { "text": "Productive",  "signal": "axis1:internal" },
    { "text": "Mixed",       "signal": null },
    { "text": "Exhausting",  "signal": "axis1:external" },
    { "text": "Frustrating", "signal": "axis1:external" }
  ]
}
```

### Node Types

| Type | Employee sees | Agent behaviour |
|---|---|---|
| `start` | Opening greeting | Auto-advances |
| `question` | Question + fixed options | Waits for numbered choice; records answer + signal |
| `decision` | Nothing | Evaluates routing rules against state; auto-advances |
| `reflection` | Insight text | Waits for "Continue" press |
| `bridge` | Transition statement | Auto-advances |
| `summary` | 3-axis synthesis | Interpolates signals into template; waits for close |
| `end` | Goodbye message | Ends session |

### Signal System

Every option on a question node carries an optional `signal` field. When the employee picks that option, the signal is added to the session's running tally:

```
state.signals["axis1:internal"] += 1
```

Decision nodes then route based on these tallies:

```json
{
  "id": "A1_D2",
  "type": "decision",
  "routing": [
    { "condition": "signal:axis1:internal >= signal:axis1:external", "target": "A1_R_INT" },
    { "condition": "default", "target": "A1_R_EXT" }
  ]
}
```

### Interpolation

Reflection and summary text can embed earlier answers and signal results:

| Placeholder | Resolves to |
|---|---|
| `{NODE_ID.answer}` | Employee's literal answer to that question |
| `{axis1.dominant}` | `internal` or `external` |
| `{axis2.dominant}` | `contribution` or `entitlement` |
| `{axis3.dominant}` | `altrocentric` or `self-centric` |
| `{axisN.summary_line}` | One-sentence summary for that axis |
| `{closing_insight}` | One of 8 persona-specific closing sentences |

---

## The Three Axes

### Axis 1 — Locus (Victim vs Victor)
**Psychology:** Rotter (1966) Locus of Control + Dweck (2006) Growth Mindset  
**Signal poles:** `axis1:internal` vs `axis1:external`  
**Nodes:** A1_Q_DAY → A1_D1 → A1_Q_HIGH / A1_Q_LOW → A1_D2 → A1_R_INT / A1_R_EXT

### Axis 2 — Orientation (Contribution vs Entitlement)
**Psychology:** Organ (1988) OCB + Campbell et al. (2004) Entitlement  
**Signal poles:** `axis2:contribution` vs `axis2:entitlement`  
**Nodes:** A2_Q_OPEN → A2_Q_CREDIT → A2_D1 → A2_Q_GIVE / A2_Q_RECEIVE → A2_D2 → A2_R_CONTRIB / A2_R_ENTIT

### Axis 3 — Radius (Self-Centric vs Altrocentric)
**Psychology:** Maslow (1969) Self-Transcendence + Batson (2011) Perspective-Taking  
**Signal poles:** `axis3:transcend` vs `axis3:self`  
**Nodes:** A3_Q_OPEN → A3_Q_IMPACT → A3_D1 → A3_Q_WIDE / A3_Q_NARROW → A3_D2 → A3_R_ALTRO / A3_R_SELF

---

## Possible Paths

The tree produces **8 distinct summary profiles** (2³ combinations):

| Profile | Axis 1 | Axis 2 | Axis 3 |
|---|---|---|---|
| Full Victor | internal | contribution | altrocentric |
| Victor, inward | internal | contribution | self-centric |
| Victor, wanting | internal | entitlement | altrocentric |
| Capable, inward | internal | entitlement | self-centric |
| Giving, external | external | contribution | altrocentric |
| Giving, narrow | external | contribution | self-centric |
| Cared, external | external | entitlement | altrocentric |
| Hard day | external | entitlement | self-centric |

---

## Guardrails Against Hallucination

The assignment explicitly permits AI use during *design* but prohibits LLM calls at *runtime*. This submission has no LLM dependency at runtime:

1. **Static JSON tree** — all content authored by a human, reviewed for psychological accuracy against cited sources
2. **Deterministic routing** — conditions are simple string matching and integer comparison; no inference engine
3. **Template interpolation** — `{placeholder}` substitution with pre-authored strings; no text generation
4. **8 fixed closing insights** — every combination enumerated and written manually; no completion API

The only AI involvement in this submission was during the *design phase*: using Claude to roleplay employee personas, stress-test question options ("would a real person distinguish B from C?"), and research the psychology literature. Every question and reflection was reviewed, rewritten, and tested against the no-moralising and no-leading-questions criteria before inclusion.

---

## Design Decisions (Short Version)

Full rationale in `write-up.md`. Briefly:

- **Opening question is vague by design** — "one word" forces an emotional frame before any analysis begins
- **Two routing types** — literal answer matching (A1_D1) for immediate routing; signal tallies (all other decision nodes) for accumulated pattern routing
- **Signals on options, not question nodes** — different options within the same question can signal differently, giving the tree more nuance without requiring more nodes
- **No tie-breaking question** — when signals are equal, the "more positive" pole wins by default (`>=`); this biases toward a gentle reflection rather than a harsh one, which is appropriate for a tired employee at 8pm
- **8 pre-authored closing insights** — the summary feels personal because it is; there are only 8 variants and each was written for that exact combination

---

*Built by Tejas Waghere for the DeepThought CultureTech Fellowship, April 2026.*
