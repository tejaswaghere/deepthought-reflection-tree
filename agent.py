#!/usr/bin/env python3
"""
Daily Reflection Tree — CLI Agent
DeepThought Fellowship Assignment — Part B

Loads reflection-tree.json and walks it deterministically.
No LLM calls at runtime. Same answers → same path. Every time.

Usage:
    python agent.py
    python agent.py --tree path/to/reflection-tree.json
    python agent.py --transcript  # saves transcript to file
"""

import json
import sys
import os
import argparse
import textwrap
from datetime import datetime
from pathlib import Path


# ─── Colours (graceful fallback if terminal doesn't support ANSI) ───────────

class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    CYAN    = "\033[36m"
    YELLOW  = "\033[33m"
    GREEN   = "\033[32m"
    MAGENTA = "\033[35m"
    BLUE    = "\033[34m"
    GREY    = "\033[90m"

def supports_colour():
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()

def c(text, *codes):
    if not supports_colour():
        return text
    return "".join(codes) + text + C.RESET


# ─── Tree Loader ─────────────────────────────────────────────────────────────

def load_tree(path: str) -> dict:
    """Load and index the tree JSON by node id."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    nodes = {node["id"]: node for node in data["nodes"]}
    return nodes


# ─── State ───────────────────────────────────────────────────────────────────

class SessionState:
    def __init__(self):
        self.answers: dict[str, str] = {}      # node_id -> chosen option text
        self.signals: dict[str, int] = {}      # signal_key -> count
        self.path: list[str] = []              # ordered list of visited node ids
        self.transcript: list[dict] = []       # full transcript log

    def record_answer(self, node_id: str, answer: str):
        self.answers[node_id] = answer

    def add_signal(self, signal: str):
        if signal:
            self.signals[signal] = self.signals.get(signal, 0) + 1

    def get_signal(self, signal: str) -> int:
        return self.signals.get(signal, 0)

    def dominant(self, a: str, b: str) -> str:
        """Return the label of whichever signal is higher; a wins ties."""
        return a if self.get_signal(a) >= self.get_signal(b) else b

    def log(self, role: str, text: str):
        self.transcript.append({"role": role, "text": text})


# ─── Interpolation ───────────────────────────────────────────────────────────

def interpolate(text: str, state: SessionState) -> str:
    """
    Replace {NODE_ID.answer} with the employee's earlier answer,
    and {axisN.dominant} / {axisN.summary_line} / {closing_insight}
    with the resolved summary values.
    """
    import re

    # {NODE_ID.answer}
    def replace_answer(m):
        node_id = m.group(1)
        return state.answers.get(node_id, "[unknown]")

    text = re.sub(r"\{(\w+)\.answer\}", replace_answer, text)

    # Axis dominants
    axis_map = {
        "axis1.dominant": state.dominant("axis1:internal", "axis1:external")
                              .replace("axis1:", ""),
        "axis2.dominant": state.dominant("axis2:contribution", "axis2:entitlement")
                              .replace("axis2:", ""),
        "axis3.dominant": state.dominant("axis3:transcend", "axis3:self")
                              .replace("axis3:", "").replace("transcend", "altrocentric")
                              .replace("self", "self-centric"),
    }
    for key, val in axis_map.items():
        text = text.replace("{" + key + "}", val)

    # Summary lines
    summary_lines = {
        "axis1.summary_line": {
            "internal": "You owned your responses.",
            "external": "Circumstances had a louder voice today — and you noticed."
        },
        "axis2.summary_line": {
            "contribution": "You gave more than was asked.",
            "entitlement": "You wanted more than you received — which is worth understanding."
        },
        "axis3.summary_line": {
            "altrocentric": "You kept others in your view.",
            "self-centric": "Your frame was narrow today — and that's honest data."
        },
    }
    for key, mapping in summary_lines.items():
        dominant_key = axis_map.get(key.replace(".summary_line", ".dominant"), "")
        line = mapping.get(dominant_key, "")
        text = text.replace("{" + key + "}", line)

    # Closing insight (8 combinations)
    a1 = axis_map.get("axis1.dominant", "internal")
    a2 = axis_map.get("axis2.dominant", "contribution")
    a3 = axis_map.get("axis3.dominant", "altrocentric")
    combo_key = f"{a1}+{a2}+{a3}"
    closing_insights = {
        "internal+contribution+altrocentric":
            "You showed up fully today. The goal tomorrow is the same — not better, just present.",
        "internal+contribution+self-centric":
            "You handled things and gave generously — now widen who you give to.",
        "internal+entitlement+altrocentric":
            "You saw your agency and cared about others — can that care extend to what you give, not just what you receive?",
        "internal+entitlement+self-centric":
            "You stayed capable today. The next frontier is asking: capable in service of what?",
        "external+contribution+altrocentric":
            "You gave and you cared — now reclaim the part of today that was yours to shape.",
        "external+contribution+self-centric":
            "You gave well today. Tomorrow, notice one moment where the choice was actually yours.",
        "external+entitlement+altrocentric":
            "You cared about others but felt carried by circumstances. Start with the smallest thing only you could have changed.",
        "external+entitlement+self-centric":
            "A hard day, honestly mapped. The starting point for tomorrow is a single small act of agency. Just one.",
    }
    closing = closing_insights.get(combo_key, "Reflection is the work.")
    text = text.replace("{closing_insight}", closing)

    return text


# ─── Routing ─────────────────────────────────────────────────────────────────

def evaluate_condition(condition: str, state: SessionState) -> bool:
    """
    Evaluate a routing condition string. Supports:
      answer:NODE_ID in [opt1, opt2, ...]
      signal:KEY >= signal:KEY
      signal:KEY >= N
      signal:KEY < N
      signal:KEY >= 1
      default
    """
    condition = condition.strip()

    if condition == "default":
        return True

    # answer:NODE_ID in [...]
    if condition.startswith("answer:"):
        # e.g. "answer:A1_Q_DAY in [Productive, Mixed]"
        parts = condition.split(" in ")
        node_id = parts[0].replace("answer:", "").strip()
        options_str = parts[1].strip().strip("[]")
        options = [o.strip() for o in options_str.split(",")]
        return state.answers.get(node_id, "") in options

    # signal:KEY >= signal:KEY
    if "signal:" in condition and ">= signal:" in condition:
        left, right = condition.split(">=")
        left_key = left.replace("signal:", "").strip()
        right_key = right.replace("signal:", "").strip()
        return state.get_signal(left_key) >= state.get_signal(right_key)

    # signal:KEY >= N  or  signal:KEY < N  or  signal:KEY > N
    for op in [">=", "<=", ">", "<", "=="]:
        if f" {op} " in condition:
            left, right = condition.split(f" {op} ")
            left_key = left.replace("signal:", "").strip()
            right_val = int(right.strip())
            left_val = state.get_signal(left_key)
            if op == ">=": return left_val >= right_val
            if op == "<=": return left_val <= right_val
            if op == ">":  return left_val >  right_val
            if op == "<":  return left_val <  right_val
            if op == "==": return left_val == right_val

    return False


def resolve_decision(node: dict, state: SessionState) -> str:
    """Walk routing rules in order; return target of first match."""
    for rule in node["routing"]:
        cond = rule.get("condition", "default")
        if evaluate_condition(cond, state):
            return rule["target"]
    raise RuntimeError(f"No routing rule matched for node {node['id']}")


# ─── Display helpers ─────────────────────────────────────────────────────────

WIDTH = 72

def hr(char="─"):
    print(c(char * WIDTH, C.DIM))

def print_wrapped(text: str, indent: int = 0, colour=None):
    prefix = " " * indent
    for paragraph in text.split("\n"):
        if paragraph.strip() == "":
            print()
            continue
        wrapped = textwrap.fill(paragraph, width=WIDTH - indent,
                                initial_indent=prefix,
                                subsequent_indent=prefix)
        if colour:
            print(c(wrapped, colour))
        else:
            print(wrapped)

def show_start(node: dict, state: SessionState):
    print()
    hr("═")
    print_wrapped(interpolate(node["text"], state), colour=C.CYAN)
    hr("═")
    print()
    state.log("system", node["text"])
    input(c("  Press Enter to begin...", C.DIM))
    print()

def show_reflection(node: dict, state: SessionState):
    print()
    hr()
    print(c("  ✦ Reflection", C.MAGENTA + C.BOLD))
    hr()
    print_wrapped(interpolate(node["text"], state), indent=2)
    hr()
    state.log("reflection", node["text"])
    input(c("  Press Enter to continue...", C.DIM))
    print()

def show_bridge(node: dict, state: SessionState):
    print()
    print_wrapped(interpolate(node["text"], state), indent=2, colour=C.GREY)
    state.log("bridge", node["text"])
    print()

def show_summary(node: dict, state: SessionState):
    print()
    hr("═")
    print(c("  ◈ Today's Reflection", C.YELLOW + C.BOLD))
    hr("═")
    print_wrapped(interpolate(node["text"], state), indent=2)
    hr("═")
    state.log("summary", node["text"])
    print()
    input(c("  Press Enter to close...", C.DIM))

def show_end(node: dict, state: SessionState):
    print()
    print_wrapped(interpolate(node["text"], state), indent=2, colour=C.GREEN)
    state.log("system", node["text"])
    print()

def show_question(node: dict, state: SessionState) -> str:
    """Display a question and prompt for a numbered choice. Returns chosen text."""
    print(c("  ◆ " + interpolate(node["text"], state), C.BOLD))
    print()
    options = node["options"]
    for i, opt in enumerate(options, 1):
        label = f"  {i}. {opt['text']}"
        print(label)
    print()
    while True:
        raw = input(c("  Your choice (1–" + str(len(options)) + "): ", C.CYAN)).strip()
        if raw.isdigit():
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                chosen = options[idx]
                print(c(f"\n  ✓ \"{chosen['text']}\"\n", C.GREEN))
                state.log("user", f"Q: {node['text']}\nA: {chosen['text']}")
                return chosen
        print(c("  Please enter a number between 1 and " + str(len(options)) + ".", C.YELLOW))


# ─── Main walk loop ───────────────────────────────────────────────────────────

def run_session(nodes: dict, state: SessionState):
    current_id = "START"

    while current_id:
        node = nodes.get(current_id)
        if not node:
            print(c(f"  Error: node '{current_id}' not found in tree.", C.YELLOW))
            break

        state.path.append(current_id)
        ntype = node["type"]

        if ntype == "start":
            show_start(node, state)
            current_id = node.get("next")

        elif ntype == "question":
            chosen = show_question(node, state)
            state.record_answer(current_id, chosen["text"])
            if chosen.get("signal"):
                state.add_signal(chosen["signal"])
            current_id = node.get("next")

        elif ntype == "decision":
            current_id = resolve_decision(node, state)

        elif ntype == "reflection":
            show_reflection(node, state)
            if node.get("signal"):
                state.add_signal(node["signal"])
            current_id = node.get("next")

        elif ntype == "bridge":
            show_bridge(node, state)
            current_id = node.get("next")

        elif ntype == "summary":
            show_summary(node, state)
            current_id = node.get("next")

        elif ntype == "end":
            show_end(node, state)
            current_id = None

        else:
            print(c(f"  Unknown node type: {ntype}", C.YELLOW))
            current_id = node.get("next")


# ─── Transcript saver ─────────────────────────────────────────────────────────

def save_transcript(state: SessionState, out_path: str):
    lines = [
        "# Reflection Transcript",
        f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"Path: {' → '.join(state.path)}",
        "",
        "## Signal Tallies",
    ]
    for sig, count in sorted(state.signals.items()):
        lines.append(f"- {sig}: {count}")
    lines += ["", "## Transcript", ""]
    for entry in state.transcript:
        role = entry["role"].upper()
        lines.append(f"**{role}**\n{entry['text']}\n")
    Path(out_path).write_text("\n".join(lines), encoding="utf-8")
    print(c(f"\n  Transcript saved to: {out_path}", C.GREY))


# ─── Entry point ─────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Daily Reflection Tree CLI Agent")
    parser.add_argument(
        "--tree",
        default=os.path.join(os.path.dirname(__file__), "..", "tree", "reflection-tree.json"),
        help="Path to reflection-tree.json"
    )
    parser.add_argument(
        "--transcript",
        action="store_true",
        help="Save session transcript to file after completion"
    )
    parser.add_argument(
        "--transcript-out",
        default=None,
        help="Output path for transcript (default: transcript-TIMESTAMP.md)"
    )
    args = parser.parse_args()

    tree_path = os.path.abspath(args.tree)
    if not os.path.exists(tree_path):
        print(c(f"Error: tree file not found at {tree_path}", C.YELLOW))
        sys.exit(1)

    nodes = load_tree(tree_path)
    state = SessionState()

    try:
        run_session(nodes, state)
    except KeyboardInterrupt:
        print(c("\n\n  Session ended early. See you tomorrow.\n", C.DIM))

    if args.transcript:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        out = args.transcript_out or f"transcript-{ts}.md"
        save_transcript(state, out)


if __name__ == "__main__":
    main()
