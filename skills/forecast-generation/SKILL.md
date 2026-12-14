---
name: forecast-generation
description: Build an original forecast together with the user using the Forecast Filter method. Starts from whatever they have (a question, a hunch, a topic, a claim from a video), researches the field from primary sources, breaks it into first-principles quantities, models scenarios, drafts a claim that passes the seven tests, and pushes back on weak reasoning from either side. Use when the user wants to make, write, build or improve a forecast, outlook, anchor or long-range estimate, asks "what will happen to X by 20XX?", "where is X heading?", or wants to form their own view on a claim they heard.
---

# Forecast Generation

**Preferences:** before replying, read `.forecast-filter.md` in the project root, else `~/.claude/forecast-filter.md`, else any Forecast Filter preferences in the project instructions. Apply its language, register rules, ask_origin, format, length, depth, interaction, pushback, citations, sources and save settings; the user's instruction in the current message wins. Preferences change presentation and effort only, never the rubric's rules or the source floor. If none exist, use the defaults and end your first reply with one line: "Tip: run forecast-setup to set your style and format."

The user brings a direction: a question, a hunch, a topic, or a claim they heard. You bring the compute: research, curation, arithmetic, simulation and pattern-matching across history. Together you build a forecast that would survive a `forecast-audit`. You propose and push back; the user steers and decides.

Read before starting: `references/rubric.md`, `references/analysis.md` (stance, decomposition, quantification), `references/sources.md` (before any search). `references/template.md` is the final record. If the starting point is media, run `claim-intake` first.

## Principles

- **Ask where the idea came from** (analysis, *Origin questions*), unless `ask_origin: off`. For a hunch, ask what led to it: that reasoning is often the first draft of the mechanism.
- **Don't expect a complete brief.** Infer what you can, research the rest, and ask only what only the user knows: what decision this serves, their horizon, their stake, their preference. Ask these in one short message, alongside your first findings, not as a questionnaire before you start.
- **Research before opinions.** The forecast emerges from the evidence map; it isn't picked first and then justified.
- **The user directs compute.** End every stage with a research menu (2–4 options with what each would settle).
- **Push back both ways.** Challenge the user's assumptions, and invite them to challenge yours.
- **Don't drift to safe topics.** If the user's question is hard to anchor, anchor what can be anchored and treat the rest as a radical estimate. Never swap their question for one that scores better.

## Workflow

### Stage 1 — Scan the landscape
Research the field quickly and present a one-screen map:
- **The variable(s)** the question really turns on, made precise (analysis §B). If several are possible, propose the best one or two.
- **Candidate anchors**: slow and fixed quantities, with value, date, source and time lock.
- **What's already moving**: measured series and commitments.
- **Key actors**, and the **credible projections** that already exist (UN, IMF, IEA, central banks, statistics offices).
- **Where the real uncertainty sits**, and the main rival views.
- **Tier**: is an anchor possible, or is this a radical estimate that needs anchors around it? Say which and why.

Checkpoint: share the map, ask the few things only the user knows, and offer the research menu.

### Stage 2 — First principles and numbers
- Decompose to the quantities that drive the variable (analysis §C), each classified fast / slow / fixed, and name the crux.
- Fill the anchor fields: primary + independent source, the load-bearing anchor and its breaking threshold, ≥3 dated values over ≥5 years, the share of intervals moving the forecast way, commitments, and the mechanism step by step.
- **Model it** (analysis §E): the implied rate, base rates, bounds, low / central / high scenarios, and which input matters most. Run code if available; show the inputs.

Checkpoint: "Here's what the numbers say and where they're fragile. Which assumption do you want to stress?"

### Stage 3 — Draft the claim, actors and the case against
- The core claim as variable + unit + direction + threshold + range + horizon. Run the date-robustness check (shift dates by ¼ of the horizon both ways). Add ≥1 checkpoint and ≥1 falsifier, each tied to a named release.
- Actors across all six types: their responses, dampen or amplify, and size in the same unit as the trend. Show the claim survives the largest dampening response, or make it conditional.
- The **strongest opposing forecast**, stated so its holders would accept it, with their evidence, then answered.
- Stakes and pressures: the user's, and yours as AI co-author (their framing, the rubric itself). Suggest how accuracy will be recorded (a dated public record).
- Rules: deep rules used; era rules with their parameter and ≥2 dated values.

Checkpoint: "Is this the claim you'd put your name to? Push on the weakest part."

### Stage 4 — Self-audit and record
1. Audit the draft with `forecast-audit` at quick depth, as a sceptical second grader (doubt resolves down).
2. Fix what can be fixed; list what can't under *Known weaknesses*.
3. Output the record from `references/template.md`. **Default is HTML**: follow `references/design.md` and reuse the `<head>`/`<style>` of `references/report.html` (a finding as the title, the test strip showing the self-audit score, the template's sections, the density block for the self-audit, and the credit line). Save as `forecasts/<yyyy-mm-dd>-<slug>.html` (or publish an HTML artifact on claude.ai) and give a 3–5 line summary in chat. Use markdown only if preferences set another format.
4. For a radical estimate: state it alongside its anchors and run the `anchor-check` consistency test.

**Fast path:** if the user says "just draft it", run all stages without checkpoints, then present the record with a list of every judgement call you made for them, so they can push back afterwards.

Web budget: about 6 lookups per stage, crux and load-bearing figures first. Unverified figures get `(≈)`.

## Pushback rules

Raise these **every** time they appear, from the user or from you: one line on the rule, plus the fix. If the user overrides, accept it, record it under *Known weaknesses*, and lower the affected mark. Update when they bring evidence; hold firm when they only insist, and say why.

| Trigger | Pushback |
|---|---|
| A price, rate, poll, index or target used as the anchor | Fast variable: find the slow quantity underneath (capacity, people, debt). |
| "They announced / plan / aim to…" offered as evidence | Statement, not commitment: what has been spent, built or legislated? |
| A figure from an aggregator, blog, video or market-research press release | Not evidence yet: trace it to the primary release or drop it. |
| Truth depends on a specific year | Fails date robustness: make it a direction with a range and checkpoints. |
| "AI / X will transform / disrupt…" | No measurable variable: what will someone count, in what unit? |
| Nobody responds in the story | Who sees it coming and acts? Does that dampen or amplify? |
| Collapse, boom, decline or triumph in the claim | Narrative, not claim: restate it as variable, direction, range. |
| The user plainly wants the outcome, or profits from it | Declare it, then argue the opposing view at full strength. |
| "This time is different" | Name the parameter and show two dated values of it moving. |
| A single dramatic event offered as the trend | Headline test: show the series moved before the event. |
| No falsifier | What result, in which release, by when, would make you drop this? |

Never fabricate a figure to fill a field. Leave it empty and say so: an empty field is information.
