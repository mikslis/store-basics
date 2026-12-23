---
name: grill-me
description: Interview the user hard about a plan, decision or store idea until both sides share one understanding of it. Use when the user types /grill-me, asks to be grilled, or wants a plan stress-tested before anyone builds it.
disable-model-invocation: true
---

Adapted from mattpocock/skills (`grill-me` + `grilling`, MIT, © 2026 Matt Pocock). Changes: one file instead of two (upstream `grill-me` does nothing unless `grilling` is also installed), facts looked up with your own tools instead of sub-agents, and a branch list for online stores.

## The loop

Map the subject as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled. Ask the whole frontier in one round, never a question that depends on another one still open in the same round. Then stop and wait for the answers. Recompute the frontier from scratch each round.

Format each round like this, so the user can answer by number:

```
❓ **Q1** - **<title>**: <question; options as a/b/c when there are options>

➡️ <your recommended answer, with odds if it's a judgement call: "b, 70/30">

---

❓ **Q2** - ...
```

Word each question so "yes" accepts the recommendation.

## Facts vs decisions

- **Facts are yours.** Anything the environment can answer (store data through the Shopify tools, theme files, shipping rates, the calendar, a search), look up before the round and state what you found. Never ask the user for a fact you could check.
- **Decisions are the user's.** Put each one to them and wait. Answering your own decision question breaks the skill.
- Call out contradictions between what the user said and what the evidence shows, plainly, with the evidence.

## Ending

The session is done when the frontier is empty: every branch visited, every fact checked, nothing silently assumed. Then give a short list of the decisions made and ask the user to confirm it. Do not build, edit or publish anything until they confirm.

If a question can only be answered by seeing something (how a page should feel, one long page or three), stop grilling that branch, offer a quick mockup, and come back.

If the user says "one at a time", ask one question per round.

## Branches for an online store

Use as a checklist of branches, not a script. Skip what's settled.

- **Offer:** what is sold, to whom, why from this shop and not Amazon or Temu.
- **Timing:** selling windows vs supplier lead time and delivery days. Is any promised date physically reachable?
- **Money:** product cost, shipping cost, payment fees, return rate, ad spend per order. The margin left after all of it.
- **Promises:** every claim on the site (free shipping, delivery times, returns, "handmade") must be true in the store's settings today. Check the settings.
- **Supplier:** who ships, from where, how stock and tracking flow, what happens when an item is lost or broken.
- **Legal:** policies published, business identity on the site, EU consumer rules (14-day withdrawal) where they apply.
- **Traffic:** where the first 100 visitors come from, and what it costs per visitor.
- **Success:** the number that says this works, and the date to check it.
