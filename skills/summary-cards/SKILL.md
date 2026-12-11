---
name: summary-cards
description: Render any final summary, round-up, status check or end-of-run report as compact stacked cards that scan in seconds on a phone, with a one-tap action under every item that needs the reader. Use for wrap-ups and status reports, not for quick answers, questions or chit-chat.
license: MIT
---

# Summary cards

The reader skims. They may be on a phone, between meetings, or short on attention. A final summary has one job: show where things stand and what needs them, in seconds. So every final summary goes out as compact stacked cards, never as paragraphs.

Use it for: a task result, a round-up across projects, a status check, an end-of-run or end-of-session report.
Don't use it for: quick answers, clarifying questions, chit-chat, or anything under three facts.

## Where to draw it

- **The host can render HTML** (claude.ai inline visuals, artifacts, a web view): draw HTML cards from `assets/card-template.html`. Add one plain sentence beside the cards that says the headline.
- **Text only** (Claude Code terminal, plain chat, email, Slack): send the same structure in markdown, as in `examples/markdown-fallback.md`. One bold header line per card, the same row pattern, a blank line between cards.

## Size (locked)

- One column. Cards stack full width. No 2-column grid: it was tested and read worse on a phone.
- Card: surface background, 0.5px border, 12px radius, padding 10px 12px, 6px gap between cards.
- Header: 14px, weight 500, icon plus 6px gap, 4px margin below.
- Rows: 13px, line-height 1.35, 2px apart.

## Card layout

- One card per group: a project, a platform, money, builds, people. 3 to 6 cards in all.
- Header: a Tabler outline icon and a short sentence-case title, like "Money", "Builds running", "YouTube 24h".
- Rows: one line each, written **Name** · key number · short status. About 6 words after the name.
- Muted rows (secondary text color) for waiting, parked or on-hold items, and for caveats.
- Number the rows when order matters.
- Mark anything that needs the reader in the warning color: "· needs you".
- Every item that needs the reader (a decision, a clarification, a step only they can take) gets its own button right under it, so they can act in one tap:
  - an answer or go-ahead: a button that sends a reply (`sendPrompt('…')` where the host provides it);
  - a page they must open: a link button (`openLink('…')` or a plain link).
  - Label it verb-first with ↗, e.g. "Approve the draft ↗".
  - In markdown, give the exact reply to send in a code span, or the link.

## Fixed cards, when they apply

1. **Only you can do** (warning border and title): only the steps the reader alone can take, each with what's already being done toward it. Leave it out when nothing needs them.
2. **What I'd do** (bulb icon): 2 or 3 bold one-line calls, each with a reason of a few words. End with one verb-first button for the next step.
3. **Usage** (gauge icon), last, optional: only when the host exposes a usage or budget reading (tokens, credits, plan limit). One row per window: **This week** · % used · resets day time. Read it fresh. If the reader asked for usage and no reading exists, one muted row saying so.

## Rules

- Most important first: money and blockers before everything else.
- Real numbers and dates, rounded. No "some", "a few", "soon".
- No paragraphs inside cards. Detail lives in the thread, task or linked page.
- Flat styling: the host's CSS variables only, sentence case, no emoji, font weights 400 and 500 only.
- Name what's missing, and why, in its own row or card. Never let a gap look like "all good".
- Verify each status at its source before you write it. A card reads as fact.

## Pre-send check

1. Could the reader act after reading only the headers and the warning rows? If not, reorder.
2. Does every "needs you" item have its own button or exact reply?
3. Any row over one line on a phone? Cut words, not facts.
4. Any paragraph inside a card? Move it out.
