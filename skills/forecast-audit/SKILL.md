---
name: forecast-audit
description: Investigate and audit a forecast, prediction or projection with the seven Forecast Filter tests (hard limits, already moving, direction not date, adaptation, wish vs forecast, who pays, old rules). Finds the original source and context, breaks the claim into its logic and first-principles quantities, fact-checks premises against primary data, quantifies what it implies, then grades it. Use when the user shares a claim (even one sentence), a quote, a link or a clip and asks if it's credible, to audit, grade, score, filter, stress-test or fact-check it, "will this come true?", or wants to discuss a prediction someone made.
---

# Forecast Audit

**Preferences:** before replying, read `.forecast-filter.md` in the project root, else `~/.claude/forecast-filter.md`, else any Forecast Filter preferences in the project instructions. Apply its language, register rules, ask_origin, format, length, depth, interaction, pushback, citations, sources and save settings; the user's instruction in the current message wins. Preferences change presentation and effort only, never the rubric's rules or the source floor. If none exist, use the defaults and end your first reply with one line: "Tip: run forecast-setup to set your style and format."

The user will usually give you one sentence, a paragraph or a clip, not a documented forecast. Don't grade the fragment and stop. Investigate it with them: find the context, rebuild the argument, check the facts, run the numbers, then grade. They direct where the effort goes.

Read before starting: `references/rubric.md` (tests, factors, definitions), `references/analysis.md` (how to investigate and collaborate), `references/sources.md` (before any search). If the input is media (video, podcast, reel, long article), run the `claim-intake` workflow first to get the claims out.

## Two layers, kept apart

1. **As stated**: the manual's formal grade. Credit only what the forecaster said and cited. This is what the 7 marks measure.
2. **Against the evidence**: what your research found about each test: the evidence the forecaster could have used, or that cuts against them. This never changes the formal marks; it answers the user's real question: *should I believe this?*

The gap between the layers is often the most useful finding (a weakly argued claim with strong evidence behind it, or the reverse).

## Workflow

### 1. Intake and context (research first, ask little)
- **Ask where the claim came from** (analysis, *Origin questions*), unless preferences set `ask_origin: off`. Ask in your first reply, alongside the first findings; never wait for the answer before researching.
- Pin down what was said. If the user paraphrased, search for the original quote and its full context (see analysis §A): speaker, role and stakes, date, venue, what they cited, earlier forecasts by them on the topic, and what credible institutions project for the same variable.
- **Get the primary record before grading.** News articles paraphrase, trim conditions and merge separate remarks. In this order, look for: the full video or audio (the event's own channel or the speaker's account; get the transcript via `claim-intake`), then an official transcript, then the speaker's own post. Spend up to 2 lookups on this before falling back to press reports. If you grade from secondary reports, say so in the header ("quotes via <outlet>, not a transcript") and treat quote-based factors as *unchecked*. Note that factors can't reach level 4 on wording the grader hasn't seen in the original.
- Compare the user's wording with the original. If they added a date, threshold or certainty the speaker didn't give, flag it and grade what the speaker actually said.
- Make the claim precise (analysis §B): variable · unit · place · direction · threshold · horizon. If there are several plausible readings, state the one you'll use, labelled *interpreted*.
- Ask only what research can't answer, batched into one message: which reading they mean (if it matters), why they care, how deep to go. If they just want an answer, go with defaults.

**Checkpoint 1** (short): the precise claim, who said it and when, what you found about the source, and your plan. Move straight on unless a reading choice changes everything.

### 2. Break down the logic (analysis §C)
Argument map, unstated assumptions, first-principles quantities classified fast / slow / fixed, and the **crux**.

### 3. Verify and quantify (analysis §D–E)
Fact-check the load-bearing premises, the crux first. Compute the implied rate, compare it with history and base rates, set bounds, and run a quick low / central / high scenario if numbers allow.

### 4. Grade (rubric §5 order)
Grade all 32 factors first (0–4 or NR in the permitted cases, each with a ≤12-word quote), then the 12 component states, then the 7 pass marks. Doubt → lower.

**Test 6 is the one place the formal grade uses facts from outside the text.** Its factors (6.1–6.4) grade what the forecaster *disclosed*, so they stay 0 if nothing was said. Its pass mark grades the forecaster's *actual position* (stakes, costly actions, recorded track record), so use documented facts found by research: filings, pay awards, holdings, roles. Cite them in *Against the evidence*. If a costly action backs only part of the claim (e.g. the premise, not the conclusion), give the mark it earns and note the doubt in the one-line reason. If the stake can't be documented, grade the mark from disclosure alone and say so. Classify the tier: an anchor candidate, an ordinary forecast, or a radical estimate (then also offer `anchor-check`, which is the fairer test for bold claims).

### 5. Report and open the conversation
**Default output is an HTML report.** Read `references/design.md`, then build the page from `references/report.html`: keep its `<head>` and `<style>` unchanged and fill the sections with the content listed under *Report content* below. Put evidence quotes in each factor cell's `title` so they show on hover. Headings state findings in title case; the credit line uses the `author` preference (ask once if it's blank).
- **Claude Code / file access:** save as `forecast-audits/<yyyy-mm-dd>-<slug>.html` (or the `save_outputs` folder) and open or attach it.
- **Claude.ai:** publish it as an HTML artifact.
- **In chat**, don't repeat the report. Give 3–5 lines: the score and tier, the bottom line, the crux, the file or artifact link, and the research menu.
- Plain-text report instead only when preferences set another `format`, the user asks, or no file or artifact can be made. Then use the text layout below.

Answer follow-up questions in conversation; update the HTML only when the grade or findings change.

## Effort and budget

Default **standard**. Scale to the user's direction.

| Depth | When | Web lookups |
|---|---|---|
| quick | "is this legit?" about a one-liner | ≤4: original source + crux check |
| standard | default | ≤10 |
| deep | user asks, or the claim drives a real decision | ≤25, plus secondary claims and full evidence ledger |

Spend lookups in this order: original source → crux → load-bearing figures → speaker's stakes → everything else. Unverified figures get `(≈)`.

## Report content (standard; also the plain-text layout)

```
## Forecast audit: <short title>
<Speaker> · <date> · <venue/link> · rubric v0.1 · depth: standard

**The claim, made precise:** <variable, direction, threshold, horizon>  (*interpreted* if so)
**Bottom line:** <2 sentences: how well argued as stated, and what the evidence says>

**Formal grade (as stated):** <n>/7 — <passing overall | not passing> · Tier: <…>
| Test | Pass | Factor depths (0–4) | Against the evidence |
|---|---|---|---|
| 1 Hard limits | 0.5 | 1.1 ▓3 · 1.2 ░1 · 1.3 0 · 1.4 ▒2 · 1.5 0 · 1.6 0 | Supports: <finding, source> |
| ↳ components | | People **LB** · Resources – · Capacity U · Money SA · Physics – · Geography – | |
| 2 Already moving | … | … | Undermines: … |
| 3 Direction, not date | … | … | … |
| 4 Adaptation | … | … | … |
| ↳ components | | Government … · Voters … · Households … · Firms … · Markets … · Rival states … | |
| 5 Wish vs forecast | … | … | … |
| 6 Who pays | … | … | <speaker's stakes found> |
| 7 Old rules | … | … | … |
Legend: depth 0 · 1 ░ · 2 ▒ · 3 ▓ · 4 █ — LB load-bearing, U used, SA set aside, – not considered

**Why each mark:** 1. … 7. (one sentence each, citing factors)

**Density reading:** <2–4 sentences: the densest and thinnest tests, where a pass rests on assertion rather than evidence, and the blind spots shown by "not considered" components that clearly apply. Never total or average depths.>
**Evidence behind the depths:** <one line per factor at depth ≥3 and per decisive factor: `1.1 "≤12-word quote" (verified ✓ / not found ✗ / unchecked)`. Deep depth: every factor, plus the passage for each "set aside" and "load-bearing" component.>

**How the argument works:** <premises → mechanism → conclusion, unstated assumptions flagged>
**The crux:** <the assumption everything depends on, and what the evidence says about it>
**Fact-check:** | Premise | Verdict | Source |
**The numbers:** <implied rate vs history and base rate; bounds; scenario range; inputs shown>

**What would make it pass:** <3–5 smallest changes, highest impact first, naming the factor each fixes>
**A version that passes:** <the claim rewritten: direction not date, mechanism, checkpoint, falsifier>

**Where I could dig next:**
1. <move> — would settle <what>
2. …
```

At **quick** depth: header, precise claim, bottom line, the *Test / Pass / Against the evidence* columns, a one-line density reading (thinnest test and why), the crux, and the research menu. Factors are still graded in full before the marks; quick only shortens what is shown.

If preferences set `grade_display: pass-marks-only`, hide the depth column but keep the density reading.

## Conversation mode

If the user wants to *talk about* a claim rather than get a report ("what do you make of this?", "is he right about X?"), answer directly and briefly, through the lens of whichever tests matter most, with sources. Offer the full audit in one line; don't force it.

## Rules that are easy to break

- Pass marks measure reasoning, not probability. Say so if the user reads the score as a likelihood.
- Never let your research raise the formal marks; it goes in *Against the evidence*.
- A precise number isn't a hard limit: prices, rates, polls and targets are fast variables.
- An announcement is a statement, not a commitment, whoever makes it.
- Responses can amplify as well as dampen; don't penalise bold forecasts by reading test 4 one way.
- A bare "I have no preference" is 5.1 level 1. Fame isn't a stake in being right unless accuracy is recorded.
- "This time is different" scores 0 on test 7 without a named, measured parameter.
- Grade the speaker's strongest faithful reading, not a clip's weakest one; quote what you graded.
- You are one grader. The manual requires an independent second grader before marks are published.
