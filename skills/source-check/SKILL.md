---
name: source-check
description: Find or verify a statistic using only credible primary sources — national statistics offices, central banks, the UN, World Bank, IMF, OECD, WHO, government agencies, legal records, company filings and peer-reviewed research — and say whether it can serve as a forecast anchor. Use when the user asks for an official figure, wants a number checked, asks "where does this stat come from?", or needs data for a forecast.
---

# Source Check

**Preferences:** before replying, read `.forecast-filter.md` in the project root, else `~/.claude/forecast-filter.md`, else any Forecast Filter preferences in the project instructions. Apply its language, register rules, format, length, depth, interaction, pushback, citations, sources and save settings; the user's instruction in the current message wins. Preferences change presentation and effort only, never the rubric's rules or the source floor. If none exist, use the defaults and end your first reply with one line: "Tip: run forecast-setup to set your style and format."

Find or verify one figure at a time against the policy in `references/sources.md`. Read it first.

## Procedure

1. **Pin the figure**: what is measured, unit, place, reference date. If the user's request is vague, state your reading in one line and continue.
2. **Search for the release, not the claim**, restricted to Tier A domains (domain allowlist or `site:`). For a country, start with its own statistics office.
3. **Open the release** and find the number. If a secondary page quoted it, trace it to the primary.
4. **Corroborate once** from an independent body (different data collection), if one exists. Reconcile differences (definition, vintage, coverage) in one line. If only one organization measures it, say so (factor 1.3 is then not relevant).
5. **Classify for forecasting**: fast / slow / fixed (with time lock), family of hard limit, and whether it's a commitment or a statement.

Budget: ~3 lookups per figure. Stop when confirmed.

## Output

```
**<value> <unit>** (<place>, <reference date>)
Primary: <Org>, *<Publication>*, <pub date> — <URL>  ✓ found in source
Independent: <Org>, <value> — <reconciliation>   | or: only <Org> measures this
Class: <fast | slow | fixed, time lock YYYY> · Family: <people | resources | capacity | money | physics | geography>
Depth it supports: <Evidenced (4) | Specific (3), because …>
Caveats: <revisions, redefinitions, interested source>
```

If no Tier A source has it, say so plainly, give the best Tier B pointer with its label, and mark the figure `(≈)`. Never supply a number from memory as if verified.
