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

## How it compares

Caveman, i-have-adhd and similar skills are good at what they do: they make **every reply** shorter or more action-first. summary-cards does a different job: it gives **the final report** a visual structure with one-tap actions. They combine well: caveman for the chat, summary-cards for the wrap-up.

| Built into the skill's instructions | caveman | i-have-adhd | i-really-have-adhd | **summary-cards** |
|---|:-:|:-:|:-:|:-:|
| Answer or action first | yes | yes | yes | yes |
| Grouped visual layout (cards) | no, bans decorative tables | no | no | **yes** |
| One-tap button per item that needs you | no | no | no | **yes** |
| Separate "only you can do" section | no | no | no | **yes** |
| Names what couldn't be checked | no | no | no | **yes** |
| Fewest output tokens | **best** | good | good | markdown good, HTML highest |
| Shapes every reply, not just summaries | **yes** | **yes** | **yes** | no, by design |
| Published benchmarks | **yes** | no | no | token model only |

Sources, quotes and where each skill wins: [docs/comparison.md](docs/comparison.md).

## Install

**Claude Code (personal skill)**

```bash
git clone https://github.com/reachapplabs-cloud/summary-cards.git
mkdir -p ~/.claude/skills
cp -r summary-cards/skills/summary-cards ~/.claude/skills/
```

**Claude Code (plugin)**

```bash
/plugin marketplace add reachapplabs-cloud/summary-cards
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
