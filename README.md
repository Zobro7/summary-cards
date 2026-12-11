# summary-cards

**Your AI's wrap-up, as cards you can act on in five seconds.**

A Claude skill that turns every final summary, round-up and status report into compact stacked cards: one line per item, the thing that needs you marked, and a one-tap button to act on it. Teach it once, and no chat ever has to learn your format again: **7 turns of back-and-forth per chat becomes 0.**

<img src="docs/img/example-cards.svg" width="420" alt="Example: six stacked cards. Only you can do, Money, Builds, Missing, What I'd do, Usage.">

## Before and after

The same end-of-week report, same facts. ([all five versions](examples/same-summary/))

**Before**: a normal AI summary. The one thing you must do this week is in paragraph four.

> Here's where everything stands after this week's work. On the money side, invoice 144 for $4,200 was paid on December 9, which is great. The $320 refund request has unfortunately been refused twice now, so we may need to think about escalating it… *(a paragraph on builds)* …There are a couple of things that only you can do. Most importantly, the vendor contract needs your signature by Friday…

**After**: summary-cards.

```text
Only you can do
  Sign vendor contract · due Fri · needs you     [Open the contract ↗]

Money
  Invoice 144     · $4,200 · paid Dec 9
  Refund request  · $320   · refused twice
  Q1 retainer     · $3,000 · waiting on reply

Builds
  Mobile app      · 3 bugs fixed · tested on device
  Dashboard       · v2 deployed  · 0 errors 24h
  Pricing page    · copy ready   · needs you     [Approve the copy ↗]

Missing
  Ad spend        · not read · account not connected

What I'd do
  Escalate the refund · Ship pricing Monday      [Go with both ↗]
```

Same facts in half the words (243 to 114), and every decision is one tap.

## What it does

- **One card per group** (money, builds, people), one line per item: **Name** · number · status.
- **Anything that needs you is marked and gets its own button**, so you act in one tap instead of typing a reply.
- **"Only you can do" comes first**, "What I'd do" gives a recommendation, and **"Missing"** says what couldn't be checked, so a gap never looks like "all good".
- **Locked mobile size**: single column, 13px rows, 6px gaps. Chosen over a 2-column grid after real side-by-side use.
- **Works everywhere**: HTML cards where the host can draw them (claude.ai), the same structure in markdown everywhere else (Claude Code, Slack, email).

It only fires for final summaries, round-ups, status checks and end-of-run reports. Quick answers and chit-chat stay normal.

## Why a skill instead of asking each time

The layout above took **7 user turns and 4 redrawn drafts** to settle in one real chat: "use cards", "less space", tighter, 2 columns, back to 1 column, add a usage card, add buttons for anything that needs me. Without a skill, every new chat starts from zero and drifts.

| Per chat | Re-teach (measured) | Paste a prompt + 1 redraft | **summary-cards** (markdown) | **summary-cards** (HTML) |
|---|---:|---:|---:|---:|
| Your turns spent on layout | 7 | 1 | **0** | **0** |
| Tokens spent on layout | 3,799 | 1,050 | **1,067** | 2,769 |
| Of which output tokens | 3,540 | 900 | **0** | **0** |
| Cost at Opus 5.5 list price | $0.087 | $0.023 | **$0.010** | $0.025 |
| Across 200 chats | $17.46 | $4.59 | **$1.98** | $5.04 |

The dollar amounts are small. The real saving is the 7 turns of your attention per chat, and a format that doesn't drift. Full method, every assumption and the honest caveats (HTML cards cost more output tokens than prose): [docs/token-savings.md](docs/token-savings.md).

## Works with caveman and ADHD skills

summary-cards isn't a replacement for caveman, i-have-adhd or similar skills. They make **every reply** shorter and action-first while you work. summary-cards only shapes **the final report**: grouped cards and one-tap actions. Run them together: caveman for the chat, summary-cards for the wrap-up.

| Job | caveman | i-have-adhd | i-really-have-adhd | **summary-cards** |
|---|:-:|:-:|:-:|:-:|
| Short, answer-first replies all session | **yes** | **yes** | **yes** | no, stays out of normal replies |
| Fewest output tokens | **yes** | yes | yes | markdown yes, HTML no |
| Time estimates and "step 3 of 5" during work | no | **yes** | **yes** | no |
| Published benchmarks | **yes** | no | no | token model only |
| Final report as grouped cards | no | no | no | **yes** |
| One-tap button for each thing that needs you | no | no | no | **yes** |
| "Only you can do" first, "Missing" named | no | no | no | **yes** |

There's no conflict: summary-cards has no always-on mode, so it only fires when a final summary is due. Sources and quotes from each skill: [docs/comparison.md](docs/comparison.md).

## Install

**Claude Code (personal skill)**

```bash
git clone https://github.com/Zobro7/summary-cards.git
mkdir -p ~/.claude/skills
cp -r summary-cards/skills/summary-cards ~/.claude/skills/
```

**Claude Code (plugin)**

```bash
/plugin marketplace add Zobro7/summary-cards
/plugin install summary-cards@summary-cards
```

**claude.ai / Claude desktop**

Zip the `skills/summary-cards` folder so the folder sits at the root of the ZIP, then upload it as a custom skill. Steps: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

```bash
cd summary-cards/skills && zip -r summary-cards.zip summary-cards
```

## Use

- It triggers on its own when Claude sends a final summary or status report.
- Force it: `/summary-cards` in Claude Code (`/summary-cards:summary-cards` if installed as a plugin), or "use summary-cards" anywhere else.
- Example prompt: "Round up what's open across my projects, use summary-cards."

## What's in the repo

```
skills/summary-cards/
  SKILL.md                      the skill (1,067 tokens)
  assets/card-template.html     reference HTML, light and dark (read only for HTML output)
  examples/markdown-fallback.md the same cards in plain markdown
examples/same-summary/          one summary written five ways, with token counts
docs/token-savings.md           the measured token and cost model
docs/comparison.md              caveman, ADHD and summary skills, compared from their SKILL.md files
scripts/                        token counter and cost model, to re-run the numbers
```

## Customise

Change the size block or the fixed cards in `SKILL.md`. Keep the row pattern (**Name** · number · status) and the one-button-per-ask rule: those two carry most of the value.

## License

MIT. See [LICENSE](LICENSE).

## Author

Made by [@ZohebArif](https://x.com/ZohebArif). Feedback and pull requests welcome.
