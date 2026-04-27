# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START([🌙 START\nGood evening. Let's look at your day.])
    START --> A1_Q_DAY

    subgraph AXIS1 ["🎯 AXIS 1 — Locus: Victim vs Victor"]
        A1_Q_DAY["❓ A1_Q_DAY\nIf today were a word, which would it be?\n[Productive / Mixed / Exhausting / Frustrating]"]
        A1_D1{{"⚙️ A1_D1\nRoute by day-word answer"}}
        A1_Q_HIGH["❓ A1_Q_HIGH\nWhen something went well,\nwhat drove it?\n[Prepared / Adapted / Team / Lucky]"]
        A1_Q_LOW["❓ A1_Q_LOW\nWhen things got difficult,\nwhat was your first instinct?\n[Control / Workaround / Wait / Stuck]"]
        A1_D2{{"⚙️ A1_D2\naxis1:internal vs axis1:external tally"}}
        A1_R_INT["💡 A1_R_INT\n'You stayed in the driver's seat today.'"]
        A1_R_EXT["💡 A1_R_EXT\n'A hard day pulls the eye outward...'"]
    end

    A1_Q_DAY --> A1_D1
    A1_D1 -->|"Productive or Mixed"| A1_Q_HIGH
    A1_D1 -->|"Exhausting or Frustrating"| A1_Q_LOW
    A1_Q_HIGH --> A1_D2
    A1_Q_LOW --> A1_D2
    A1_D2 -->|"internal ≥ external"| A1_R_INT
    A1_D2 -->|"external > internal"| A1_R_EXT

    BRIDGE_1_2(["🌉 BRIDGE 1→2\nYou've looked at how you handled things.\nNow let's look at what you gave."])
    A1_R_INT --> BRIDGE_1_2
    A1_R_EXT --> BRIDGE_1_2

    subgraph AXIS2 ["🤝 AXIS 2 — Orientation: Contribution vs Entitlement"]
        A2_Q_OPEN["❓ A2_Q_OPEN\nThink of one interaction today.\nWere you giving or expecting?\n[Helped / Extra effort / Unrecognised / Others not pulling weight]"]
        A2_Q_CREDIT["❓ A2_Q_CREDIT\nWhen work went well, what crossed your mind first?\n[Did anyone notice? / Momentum / Team use / Did I get what I deserved?]"]
        A2_D1{{"⚙️ A2_D1\naxis2:contribution vs axis2:entitlement tally"}}
        A2_Q_GIVE["❓ A2_Q_GIVE\nWhat did you offer that wasn't strictly required?\n[Covered colleague / Taught / Flagged issue / Task-focused]"]
        A2_Q_RECEIVE["❓ A2_Q_RECEIVE\nWhat were you hoping to receive?\n[Recognition / Support / Signal / Fair workload]"]
        A2_D2{{"⚙️ A2_D2\nFinal axis2 tally"}}
        A2_R_CONTRIB["💡 A2_R_CONTRIB\n'Today you gave more than the minimum.'"]
        A2_R_ENTIT["💡 A2_R_ENTIT\n'Wanting recognition is valid.\nBut did the giving disappear?'"]
    end

    BRIDGE_1_2 --> A2_Q_OPEN
    A2_Q_OPEN --> A2_Q_CREDIT
    A2_Q_CREDIT --> A2_D1
    A2_D1 -->|"contribution ≥ entitlement"| A2_Q_GIVE
    A2_D1 -->|"entitlement > contribution"| A2_Q_RECEIVE
    A2_Q_GIVE --> A2_D2
    A2_Q_RECEIVE --> A2_D2
    A2_D2 -->|"contribution ≥ entitlement"| A2_R_CONTRIB
    A2_D2 -->|"entitlement > contribution"| A2_R_ENTIT

    BRIDGE_2_3(["🌉 BRIDGE 2→3\nYou've looked at how you handled things,\nand what you gave.\nOne last lens: how wide was your view today?"])
    A2_R_CONTRIB --> BRIDGE_2_3
    A2_R_ENTIT --> BRIDGE_2_3

    subgraph AXIS3 ["🌍 AXIS 3 — Radius: Self-Centric vs Altrocentric"]
        A3_Q_OPEN["❓ A3_Q_OPEN\nWhen you picture today's key moment,\nwho is in the frame?\n[Just me / My team / Specific person / End user]"]
        A3_Q_IMPACT["❓ A3_Q_IMPACT\nDid anything you did reach beyond your usual circle?\n[Yes-other person / Feeds larger / Heads-down / Self-contained]"]
        A3_D1{{"⚙️ A3_D1\naxis3:transcend ≥ 1?"}}
        A3_Q_WIDE["❓ A3_Q_WIDE\nWhat kept you connected to something beyond yourself?\n[End user / Harder day colleague / Team energy / Happened naturally]"]
        A3_Q_NARROW["❓ A3_Q_NARROW\nWhat was taking up most bandwidth?\n[Deadline / Frustration / Proving something / Survival mode]"]
        A3_D2{{"⚙️ A3_D2\nFinal axis3:transcend check"}}
        A3_R_ALTRO["💡 A3_R_ALTRO\n'Self-transcendence is the actual peak.\nMeaning lives inside something larger.'"]
        A3_R_SELF["💡 A3_R_SELF\n'Meaning has an us in it.\nTomorrow: widen the frame.'"]
    end

    BRIDGE_2_3 --> A3_Q_OPEN
    A3_Q_OPEN --> A3_Q_IMPACT
    A3_Q_IMPACT --> A3_D1
    A3_D1 -->|"transcend ≥ 1"| A3_Q_WIDE
    A3_D1 -->|"default"| A3_Q_NARROW
    A3_Q_WIDE --> A3_D2
    A3_Q_NARROW --> A3_D2
    A3_D2 -->|"transcend ≥ 1"| A3_R_ALTRO
    A3_D2 -->|"default"| A3_R_SELF

    SUMMARY["📋 SUMMARY\nToday you leaned {axis1.dominant} on agency,\n{axis2.dominant} on contribution,\n{axis3.dominant} on radius.\n{closing_insight}"]
    A3_R_ALTRO --> SUMMARY
    A3_R_SELF --> SUMMARY

    END([✅ END\nSee you tomorrow. Get some rest.])
    SUMMARY --> END

    style START fill:#2d3748,color:#e2e8f0,stroke:#4a5568
    style END fill:#2d3748,color:#e2e8f0,stroke:#4a5568
    style AXIS1 fill:#fff5f5,stroke:#fc8181
    style AXIS2 fill:#f0fff4,stroke:#68d391
    style AXIS3 fill:#ebf8ff,stroke:#63b3ed
    style BRIDGE_1_2 fill:#faf5ff,stroke:#b794f4
    style BRIDGE_2_3 fill:#faf5ff,stroke:#b794f4
    style SUMMARY fill:#fffaf0,stroke:#f6ad55
```

## Node Inventory

| ID | Type | Axis | Description |
|---|---|---|---|
| START | start | — | Opening greeting |
| A1_Q_DAY | question | 1 | "Describe today in one word" |
| A1_D1 | decision | 1 | Route by literal day-word answer |
| A1_Q_HIGH | question | 1 | "What drove things going well?" |
| A1_Q_LOW | question | 1 | "What was your first instinct when things got hard?" |
| A1_D2 | decision | 1 | Route by axis1 signal tally |
| A1_R_INT | reflection | 1 | Internal locus reframe |
| A1_R_EXT | reflection | 1 | External locus reframe |
| BRIDGE_1_2 | bridge | 1→2 | Transition: handling → giving |
| A2_Q_OPEN | question | 2 | "Giving or receiving in an interaction today?" |
| A2_Q_CREDIT | question | 2 | "When work went well, what crossed your mind first?" |
| A2_D1 | decision | 2 | Route by axis2 signal tally |
| A2_Q_GIVE | question | 2 | "What did you offer beyond your remit?" |
| A2_Q_RECEIVE | question | 2 | "What were you hoping to receive?" |
| A2_D2 | decision | 2 | Final axis2 routing |
| A2_R_CONTRIB | reflection | 2 | Contribution reframe |
| A2_R_ENTIT | reflection | 2 | Entitlement reframe |
| BRIDGE_2_3 | bridge | 2→3 | Transition: giving → radius |
| A3_Q_OPEN | question | 3 | "Who is in the frame of today's key moment?" |
| A3_Q_IMPACT | question | 3 | "Did you reach beyond your usual circle?" |
| A3_D1 | decision | 3 | Route if axis3:transcend ≥ 1 |
| A3_Q_WIDE | question | 3 | "What kept you connected to something beyond yourself?" |
| A3_Q_NARROW | question | 3 | "What was taking up most bandwidth?" |
| A3_D2 | decision | 3 | Final axis3 routing |
| A3_R_ALTRO | reflection | 3 | Altrocentric reframe |
| A3_R_SELF | reflection | 3 | Self-centric reframe |
| SUMMARY | summary | — | Full 3-axis synthesis with interpolation |
| END | end | — | Closing message |

**Total: 28 nodes** | 11 question | 6 decision | 6 reflection | 2 bridge | 1 summary | 1 start | 1 end
