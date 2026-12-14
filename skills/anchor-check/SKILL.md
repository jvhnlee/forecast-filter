---
name: anchor-check
description: Check a bold or radical forecast (a breakthrough, collapse, transformation or "X will dominate/replace Y") for consistency with the hard anchors of its field — the near-certain quantities like people already born, debt already issued or capacity already built — instead of scoring it on the seven tests. Use when the user asks whether a big prediction is even possible, whether it adds up, or what it would have to assume.
---

# Anchor Check (Tier 2 consistency)

**Preferences:** before replying, read `.forecast-filter.md` in the project root, else `~/.claude/forecast-filter.md`, else any Forecast Filter preferences in the project instructions. Apply its language, register rules, format, length, depth, interaction, pushback, citations, sources and save settings; the user's instruction in the current message wins. Preferences change presentation and effort only, never the rubric's rules or the source floor. If none exist, use the defaults and end your first reply with one line: "Tip: run forecast-setup to set your style and format."

Radical estimates usually fail tests 2 and 3 by nature, so they aren't scored. They're checked like conservation laws: a bold claim is welcome as long as it doesn't contradict an anchor without saying how.

Read `references/rubric.md` §6 (two tiers) and `references/sources.md` before searching.

## Procedure

1. **State the estimate** as variable, direction, horizon. Note where it starts and ends.
2. **Gather 3–5 anchors** for its field (web budget ~6 lookups). Use the user's anchors if they have any. Each anchor must be slow, preferably fixed, from a Tier A source, with a **time lock**. Spread them across families (people, resources, capacity, money, physics, geography) and across ≥2 independent bodies of data.
3. **Keep only the anchors in force**: those whose time lock falls after the estimate's horizon begins.
4. **For each anchor, ask: does the estimate contradict it before its time lock?** Do the arithmetic where possible (e.g. "mass unemployment by 2040" against a working-age population already falling by tens of millions).
5. **Verdict per anchor**: *consistent* · *contradicts, explained* (the estimate says how: migration at unprecedented scale, a technology that changes the unit, etc.) · *contradicts, unexplained*.
6. **Overall verdict**:
   - **Passes**: contradicts no anchor.
   - **Recorded with a central assumption**: every contradiction is explained. Name the assumption plainly; it is now what to watch.
   - **Rejected as stated**: any unexplained contradiction. Offer the nearest version that passes.

## Output

```
## Anchor check: <estimate>
**Estimate:** <variable, direction, horizon>   **Verdict:** <passes | recorded with assumption | rejected as stated>

| Anchor (family) | Value · source · time lock | Verdict | Arithmetic / explanation |
|---|---|---|---|

**Central assumption(s):** <what must be true for the estimate to survive>
**What to watch:** <the checkpoint and release that would show the assumption failing>
**Nearest version that passes:** <if rejected>
```

Don't grade the estimate's boldness, only its consistency. Figures you couldn't confirm get `(≈)`.
