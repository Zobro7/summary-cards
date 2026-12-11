#!/usr/bin/env python3
"""Token and cost model for docs/token-savings.md.

Measured inputs come from scripts/count_tokens.mjs (Anthropic's open-source
@anthropic-ai/tokenizer). Everything under ASSUMPTIONS is a stated guess;
change it and re-run.
"""
# MEASURED (tokens)
TEACH_USER = 259        # 7 user turns that shaped the layout (text only)
TEACH_DRAFTS = 3152     # 4 redrawn card widgets the user rejected or refined
TEACH_ACKS = 388        # 13 short assistant confirmations
SKILL_BODY = 1067       # skills/summary-cards/SKILL.md
TEMPLATE = 1702         # assets/card-template.html (read only for HTML output)
DESCRIPTION = 68        # name + description, listed every turn by the host

# ASSUMPTIONS
LATER_TURNS = 20        # turns the chat continues after the layout is set
LIGHT_PASTE = 150       # "light re-teach": a pasted instruction instead of 7 turns
LIGHT_REDRAFT = 900     # ...plus one redrawn widget (about one measured draft)
PRICE = dict(inp=4.0, out=20.0, cache_write=5.0, cache_hit=0.20)  # $/MTok, Opus 5.5 list

def cost(fresh_in, out, carried):
    """fresh_in written to cache once, out billed as output,
    carried re-read from cache on every later turn."""
    p = PRICE
    return (fresh_in * p["cache_write"] + out * p["out"]
            + carried * LATER_TURNS * p["cache_hit"]) / 1e6

full_out = TEACH_DRAFTS + TEACH_ACKS
scen = {
  "Re-teach in every chat (measured)": dict(inp=TEACH_USER, out=full_out, carry=TEACH_USER + full_out),
  "Paste a prompt + 1 redraft":        dict(inp=LIGHT_PASTE, out=LIGHT_REDRAFT, carry=LIGHT_PASTE + LIGHT_REDRAFT),
  "summary-cards, markdown output":    dict(inp=SKILL_BODY, out=0, carry=SKILL_BODY + DESCRIPTION),
  "summary-cards, HTML output":        dict(inp=SKILL_BODY + TEMPLATE, out=0, carry=SKILL_BODY + TEMPLATE + DESCRIPTION),
}
print(f"{'Scenario':38} {'in/chat':>8} {'out/chat':>9} {'$/chat':>8}  " + "  ".join(f"{'N='+str(n):>18}" for n in (10, 50, 200)))
for name, s in scen.items():
    c = cost(s["inp"], s["out"], s["carry"])
    tot = s["inp"] + s["out"]
    cells = "  ".join(f"{tot*n:>9,} t ${c*n:>6.2f}" for n in (10, 50, 200))
    print(f"{name:38} {s['inp']:>8,} {s['out']:>9,} {c:>8.4f}  {cells}")
