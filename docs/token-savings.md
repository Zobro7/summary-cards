# Token savings: measured, not guessed

**Short version:** teaching a chat this layout from scratch took 7 user turns and about 3,800 tokens, 3,540 of them output. Loading the skill costs 1,067 input tokens (markdown) or 2,769 (HTML) and zero output. Over 200 chats that is about $17 vs $2 to $5 at Opus 5.5 list prices, and 1,400 user turns vs none. The bigger win is attention and consistency, not dollars.

## 1. What was measured

The layout was settled in one real chat. We exported that chat and counted only the messages about the format, not the content of the summary.

| Part of the teaching exchange | Messages | Tokens |
|---|---:|---:|
| User turns shaping the layout ("use cards", "less space", 2 columns, "use the one before", "ok proceed", add usage, add buttons) | 7 | 259 |
| Card drafts redrawn by the assistant | 4 | 3,152 |
| Short assistant confirmations ("Tightened it", "Locked the size") | 13 | 388 |
| **Total that a new chat would repeat** | | **3,799** (3,540 output) |
| Not counted: 4 drafts of the skill file itself | 4 | 3,424 |
| Not counted: a phone screenshot in turn 1 | 1 | image, est. 1,000 to 1,600 |

Wall-clock time from the first request to the last layout change: about 23 minutes.

The skill side:

| File | When it's loaded | Tokens |
|---|---|---:|
| `name` + `description` | listed by the host every turn, in every chat | 68 |
| `SKILL.md` body | once, when the skill fires | 1,067 |
| `assets/card-template.html` | only when drawing HTML cards | 1,702 |

**Tokenizer:** [`@anthropic-ai/tokenizer`](https://www.npmjs.com/package/@anthropic-ai/tokenizer), Anthropic's open-source tokenizer. It was built for older Claude models, and current models tokenize somewhat differently, so treat every count as an estimate. Ratios between files are more reliable than absolute counts. Re-run with `node scripts/count_tokens.mjs <files>`, or with the Messages API's token counting endpoint if you have an API key.

## 2. Assumptions

| Assumption | Value | Why |
|---|---|---|
| Turns a chat continues after the layout is set | 20 | Context carried forward is re-read on every later turn |
| Prompt caching | on | Claude Code and claude.ai cache the conversation prefix |
| Prices (Opus 5.5 list, per million tokens) | $4 input, $20 output, $5 cache write, $0.20 cache read | [platform.claude.com pricing](https://platform.claude.com/docs/en/about-claude/pricing) |
| "Light re-teach" alternative | 150-token pasted prompt + 1 redrawn draft (900 tokens) | What a disciplined user might do instead of 7 turns |
| Every chat in N needs a summary in this format | yes | Chats that never summarise pay only the 68-token listing |

## 3. The math

Per chat:

```
cost = fresh_input x $5/M  (written to cache once)
     + output      x $20/M
     + carried     x 20 later turns x $0.20/M  (re-read from cache)
```

| Scenario | Input | Output | Carried | $ per chat |
|---|---:|---:|---:|---:|
| Re-teach in every chat (measured) | 259 | 3,540 | 3,799 | 0.0873 |
| Paste a prompt + 1 redraft | 150 | 900 | 1,050 | 0.0230 |
| summary-cards, markdown output | 1,067 | 0 | 1,135 | 0.0099 |
| summary-cards, HTML output | 2,769 | 0 | 2,837 | 0.0252 |

Worked example, re-teach: 259 x 5 + 3,540 x 20 + 3,799 x 20 x 0.20 = 1,295 + 70,800 + 15,196 = 87,291 micro-dollars = $0.0873.

Across many chats (tokens spent on layout, then cost):

| Scenario | N = 10 | N = 50 | N = 200 |
|---|---:|---:|---:|
| Re-teach in every chat | 37,990 t · $0.87 | 189,950 t · $4.36 | 759,800 t · $17.46 |
| Paste a prompt + 1 redraft | 10,500 t · $0.23 | 52,500 t · $1.15 | 210,000 t · $4.59 |
| **summary-cards, markdown** | 10,670 t · **$0.10** | 53,350 t · **$0.49** | 213,400 t · **$1.98** |
| **summary-cards, HTML** | 27,690 t · $0.25 | 138,450 t · $1.26 | 553,800 t · $5.04 |
| User turns spent on layout | 70 / 10 / **0** | 350 / 50 / **0** | 1,400 / 200 / **0** |

Reproduce: `python3 scripts/token_model.py`. Change any assumption at the top of the file.

## 4. Honest caveats

- **vs a pasted prompt, the HTML path is a wash on cost** ($0.025 vs $0.023 per chat). The skill comes out ahead there on zero turns and on the details a short paste forgets: the locked size, buttons per ask, the "missing" card.
- **HTML cards cost more output tokens than prose, every time they're drawn.** The same summary measured 315 tokens as default prose, 141 in caveman style, 252 as markdown cards and 1,531 as HTML cards (660 of those are the style block). See `examples/same-summary/`. If output cost matters more than readability, use the markdown path, or pair this skill with a brevity skill for everything that isn't a final summary.
- **The listing costs something even in chats that never use it:** 68 tokens per turn, cached at $0.20/M, so about $0.0003 for a 20-turn chat.
- **One measured chat.** The 7-turn exchange is a single real case. Your first-time setup may take fewer turns or more.
- **No quality eval yet.** These numbers cover tokens and turns, not whether readers act faster. Contributions with a reader study are welcome.
