# summary-cards

**A Claude skill that turns every final summary into compact, tappable cards you can read in five seconds on a phone.**

<img src="docs/img/example-cards.svg" width="420" alt="Example: six stacked cards. Only you can do, Money, Builds, Missing, What I'd do, Usage.">

Most AI summaries are a wall of prose with the one thing you need to do buried in paragraph three. Brevity skills make the wall shorter. This skill changes its shape:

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
