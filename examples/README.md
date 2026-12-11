# Before and after

The same end-of-week summary, written five ways. Token counts from `scripts/count_tokens.mjs`.

| File | Style | Tokens |
|---|---|---:|
| `same-summary/1-default-prose.md` | Default assistant prose | 315 |
| `same-summary/2-caveman-style.md` | Written by us following caveman's rules | 141 |
| `same-summary/3-adhd-style.md` | Written by us following i-have-adhd's rules | 159 |
| `same-summary/4-summary-cards-markdown.md` | summary-cards, markdown fallback | 252 |
| `same-summary/5-summary-cards-html.html` | summary-cards, HTML (style block is 660 of these) | 1,531 |

## Before: default prose

> Here's where everything stands after this week's work.
>
> On the money side, invoice 144 for $4,200 was paid on December 9, which is great. The $320 refund request has unfortunately been refused twice now, so we may need to think about escalating it ... There are a couple of things that only you can do. Most importantly, the vendor contract needs your signature by Friday ...

The one thing only you can do is in paragraph four.

## After: summary-cards

<img src="../docs/img/example-cards.svg" width="420" alt="The same summary as six stacked cards">

The contract is the first thing you see, with a button to open it. Each other ask has its own button. What couldn't be checked has its own card.
