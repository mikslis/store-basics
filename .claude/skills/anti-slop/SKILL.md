---
name: anti-slop
description: Find and remove generic AI-sounding copy and template-looking design from a store, page, document or code. Use when the user types /anti-slop, says something reads "AI-generated", "generic" or "template-y", or before shipping customer-facing copy.
---

Adapted from rand/cc-polymath `anti-slop` (MIT, © 2025 rand). Changes: the Python scripts are dropped (they only did phrase swaps), and storefront rules are added. The general pattern catalogues are in `references/`.

## Workflow

1. **Collect the real text.** Read the live copy from the source (theme JSON, locale files, product descriptions), not from memory. For design, take screenshots, mobile first.
2. **Check claims before style.** List every factual promise (shipping price, delivery days, returns, stock, "handmade", reviews) and check each against the store's actual settings. A false claim is the worst slop there is; fix it or flag it first.
3. **Mark the slop.** Use the rules below and `references/text-patterns.md` / `references/design-patterns.md`. Quote each line you'd change.
4. **Rewrite.** Keep the brand's voice. Shorter, specific, concrete nouns. One idea per line.
5. **Show before/after**, apply, screenshot, and verify nothing broke.

## Copy rules (storefront)

- **Specific beats pretty.** "Warm white, 10 m, plugs into the wall" beats "the pieces that turn a house into Christmas".
- **No denial-of-a-negative.** "No fake countdowns", "No hidden fees", "No jargon" tell the shopper the bad thing exists. Say what you do instead.
- **No triplet rhythm** ("clear X, straightforward Y, and real Z") unless the three items are genuinely parallel facts.
- **Em dashes:** at most one per block of copy. Use a full stop.
- **Ban list:** elevate, curated, hand-picked (unless true and shown), seamless, effortless, journey, magic/magical, cozy vibes, "we've got you covered", "look no further", "something for everyone", "make it right", "turn X into Y".
- **Headlines say what's sold or what it does.** "Light up the season" is fine once; every section heading being a slogan is not.
- **CTAs name the destination:** "Shop string lights", not "Shop now" or "Learn more".
- **Empty states explain and route:** why it's empty, and where to go next.
- **Numbers over adjectives:** "30-day returns" not "easy returns"; "reply within 2 working days" not "real human support".

## Design rules (storefront)

- **One accent treatment, used sparingly.** If every heading has the same flourish (gold underline, icon, eyebrow label), none of them stand out.
- **Not everything centred.** Centre the hero and short headings; left-align body copy, lists and product info.
- **Icon + title + one line, ×4** is the default AI trust row. Prefer a single line of facts, or show proof (photo of packaging, a real review, the returns address).
- **Inputs at readable width.** A full-width email field on desktop looks unfinished; cap it.
- **Hover lift on everything** is noise. Keep motion for things you can click, under 300 ms, and respect `prefers-reduced-motion`.
- **Photos must show the actual product** in use. Illustrated tiles are a stopgap until real photography exists; say so when reviewing.

## Context

Not every pattern is always slop: a legal policy needs set phrasing, and a seasonal slogan in the hero is fine. Flag the overuse and the unconscious repetition, not the single instance.
