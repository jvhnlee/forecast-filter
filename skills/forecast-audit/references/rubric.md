# Forecast Rubric Codebook (v0.1, compact)

Condensed from *The Forecast Rubric Manual* v0.1 (docs/). Where they differ, the manual governs.

## 1. Defined terms (use only these meanings)

**Forecast terms**
- **Core claim**: the one statement that, if false, makes the forecast wrong. Several claims → the one stated with highest confidence; tie → the one stated first. Others are secondary claims (grade separately if they matter).
- **Variable**: the observable quantity the core claim is about, defined so two people would measure it the same way.
- **Horizon**: forecast date → latest date the core claim refers to.
- **Material**: a change that would alter whether the core claim is true.

**Evidence terms**
- **Anchor**: a quantity cited as a reason the core claim will be true.
- **Stock** (point-in-time, changes only via flows: people, capacity, debt, reserves, land in use) / **Flow** (per period).
- **Price or sentiment variable**: set by trading, voting, polling, announcements or beliefs. Always **fast**.
- **Slow variable**: a stock or flow that cannot change materially within 12 months through one decision or a change in beliefs.
- **Fast variable**: anything not slow.
- **Fixed variable**: a slow variable whose value over the horizon is already set by past events (people already born; bonds already issued at fixed rates).
- **Time lock**: last date a fixed variable is still fully determined by past events. After it, the variable is an assumption.
- **Binding**: no change in beliefs, preferences or announcements within the horizon can move it materially.
- **Load-bearing**: removing or reversing it makes the core claim false or reverses it.

Classifying a variable: (1) set by trading/voting/polling/announcements/beliefs → fast. (2) one decision or belief shift moves it materially within 12 months → fast. (3) value over horizon already set by past events → fixed (state time lock). (4) else → slow, not fixed.

**Source terms**
- **Primary source**: published by the organization that collected or computed the figure (statistics office, central bank, company filing, regulator database, peer-reviewed paper reporting its own measurement).
- **Secondary source**: anything else that reports a figure (news, aggregator, summary).
- **Independent sources**: different underlying data collection, or different methods by different organizations. Many reports of one release = one source.
- **Commitment**: an action already taken that is costly or hard to reverse (money spent/contracted, things built, laws enacted, people born, units disbanded).
- **Statement**: an announced plan, target, intention, prediction or opinion. Never a commitment, whoever makes it.
- **Mechanism**: causal chain anchor → variable, each step named.
- **Checkpoint**: dated intermediate value that should be observed if on track.
- **Falsifier**: specific observable result, tied to a date/period, accepted as showing the forecast wrong. "Unless something unexpected happens" is a hedge, not a falsifier.

**Response terms**: **Actor** (can change the variable within the horizon) · **Response** (action taken because it anticipates/observes the change) · **Dampen** (slows/shrinks/reverses) · **Amplify** (speeds/enlarges).

**Rule terms**: **Deep rule** (held across eras and systems: physical laws, accounting identities, ageing, compound growth, incentive responses, great-power rivalry) · **Era rule** (holds only while parameters stay in a period's range: "energy use rises with output", "many workers per retiree") · **Parameter** (measurable quantity an era rule depends on).

**Stake terms**: **Stake in the outcome** (gains/loses if the event happens) · **Stake in being right** (gains/loses if the forecast proves accurate; requires recorded accuracy: public track record or money at risk) · **Costly action** (consistent with the forecast, taken before the outcome, costs them if wrong) · **Pressure** (non-financial influence: audience, employer, institution, ideology, the rubric itself).

## 2. Depth scale (density)

| Level | Label | Meaning |
|---|---|---|
| 0 | Not addressed | Nothing bears on this factor. |
| 1 | Asserted | Stated, no reason or detail. |
| 2 | Reasoned | A reason given, no checkable detail. |
| 3 | Specific | Concrete checkable detail: numbers with units and dates, named orgs/actors/laws/events. |
| 4 | Evidenced | Specific detail attributed to a locatable source that is primary or independently corroborated. |

Rules: levels are cumulative (4 must meet 1–3). **Doubt resolves downwards** (depth and pass marks). Depth measures thoroughness, not favourability. **Never total, average or sum density.**

**Not relevant (NR)** allowed only here, with one-sentence reason; otherwise grade 0:
- 1.3: only one organization in the world measures the variable (name it).
- 1.5: no anchor is a fixed variable.
- 3.4: core claim is a single event with no observable intermediate stage.
- 7.3, 7.4: forecaster states no era rule is used and grader agrees.
- 6.3: never NR.

## 3. The seven tests

Format per factor: **ID Name** — Specific (3) requires / Evidenced (4) requires.

### Test 1 — Hard limits: built on slow, binding, countable quantities?
Pass: **1** = ≥1 load-bearing anchor is slow and binding, and no load-bearing support is fast. **0.5** = slow binding anchor present but a fast variable is also load-bearing; or load-bearing anchor slow but not binding. **0** = every load-bearing support is fast, a statement or a belief.
- **1.1 Quantified anchor** — number + unit + reference date / plus primary source or independent corroboration.
- **1.2 Primary source** — names org and publication / gives publication date and the figure can be found in it.
- **1.3 Independent source** — second figure from a named independent org / locatable and reconciled with the first, differences stated.
- **1.4 Load-bearer named** — states how far that anchor must move to falsify the claim / threshold derived from cited data.
- **1.5 Time lock stated** — a date / date derived from cited data (e.g. birth year + age).
- **1.6 Binds regardless of belief** — states as a number the largest change behaviour could cause within horizon / that bound is cited.
Mistakes: crediting a number because it is a number (a share price is fast); counting repeated reports as independent; treating slow as binding (labour participation: slow, not binding over decades → max 0.5); accepting "locked in" without a date.

### Test 2 — Already moving: change visible in measured data?
Pass: **1** = variable or load-bearing anchor has ≥3 dated values over ≥5 years, moving the forecast way in ≥70% of intervals, plus ≥1 commitment. *Precursor route* (thing not yet at scale): a working prototype/demonstration exists. **0.5** = series shorter/fewer values/<70%; or support is statements only; or precursor route with only a physical principle. **0** = no measured movement, prototype or principle; or series moves against the forecast.
- **2.1 Multi-year series** — ≥3 dated values spanning ≥5 years / sourced.
- **2.2 Consistent direction** — share or count of intervals given, reversals identified / sourced.
- **2.3 Commitments, not statements** — ≥1 commitment with amount or date / sourced.
- **2.4 Mechanism named** — every step named with the quantity it acts on / ≥1 step backed by cited data.
- **2.5 Survives the headline test** — names current events that could be mistaken for the trend and shows the series moved before them / with data.
Mistakes: announcements as movement; one dramatic event as a trend; ignoring reversals.

### Test 3 — Direction, not date
**Date-robustness check**: shift every date in the core claim by ¼ of the horizon, earlier and later. Still true both ways → robust.
Pass: **1** = variable and direction stated, any date is a range or checkpoint, passes the check. **0.5** = direction stated but truth depends on a specific date/narrow window; or variable vague. **0** = mainly a date for an event with no checkable variable; or no direction.
- **3.1 Variable named** — measurable definition with unit / tied to a published series that will report it.
- **3.2 Which way** — sign of change + threshold / threshold referenced to cited data.
- **3.3 Rough size** — magnitude or range with unit / derived from cited data or projection.
- **3.4 Checkpoints** — ≥1 dated intermediate value / tied to a named data release.
- **3.5 What would disprove it** — observable result with date/period / tied to a named data release.
Mistakes: penalising every date (ranges/checkpoints are good); accepting a vague variable ("AI will transform work" → 3.1 stays 1, pass ≤0.5); a hedge as a falsifier.

### Test 4 — Adaptation: survives the people it describes? (symmetric)
Pass: **1** = names actors able to change the variable within horizon, each one's likely response and whether it dampens or amplifies, and either shows the claim holds after the largest dampening response or states the claim as conditional on named responses not happening. **0.5** = actors and responses named but survival not shown; or a clearly applicable actor type missing. **0** = assumes no response, or ignores responses that would materially change the variable.
- **4.1 Actors named** — names orgs/groups / shows awareness via cited plans, policies, statements.
- **4.2 Their responses** — concrete actions (laws, programmes, prices) with amounts or dates / sourced.
- **4.3 Dampen or amplify** — classification with reason for every response / supported by effect data.
- **4.4 Size against the trend** — largest response and the forecast change in the same unit / both sourced.
- **4.5 Conditions stated** — responses that would break the forecast, with thresholds / thresholds sourced.
Mistakes: reading adaptation only as dampening; accepting named actors without sizes (4.4 ≤2).

### Test 5 — Wish vs forecast
Conditions: (a) preferences declared, or the forecast runs against a declared preference/interest; (b) core claim in neutral checkable terms (no "decline", "collapse", "triumph"; interpretation labelled); (c) strongest opposing forecast stated in a form its proponents would accept, and answered with evidence.
Pass: **1** = all three. **0.5** = two. **0** = one or none.
- **5.1 Preferences declared** — names preferred outcome, or states none *and why* / consistent with cited earlier positions.
- **5.2 Claim kept apart from narrative** — core claim as variable, direction, range / names the popular narrative and what it does not claim.
- **5.3 Opposing view argued** — names rival forecast, its holder, evidence against / presents it with its own sources in a form proponents accept.
Mistakes: bare "no preference" is level 1; a straw man fails (c).

### Test 6 — Who pays
Pass: **1** = no stake in the outcome (or one against the forecast) **and** a stake in being right. **0.5** = no stake in outcome but no stake in being right; or aligned stake in outcome backed by a costly action taken before the outcome. **0** = aligned stake in outcome, no costly action.
AI systems usually have neither stake → expected **0.5**; 6.4 should name AI pressures (training, the user's framing, the rubric itself).
- **6.1 Stake in outcome disclosed** — names it or states absence with reasons / documented (holdings, employer, role).
- **6.2 Stake in being right** — names the loss and how accuracy is recorded / public track record or wager.
- **6.3 Costly action or record** — names one, or states clearly there is none / documented with date and amount.
- **6.4 Pressures named** — ≥2 pressures specific to this forecaster / direction each could push the claim.
Mistakes: treating interest as error (it weakens evidence, not truth); counting fame as a stake in being right.

### Test 7 — Old rules
Pass: **1** = names rules used, classifies each deep or era, names each era rule's parameters, and shows with data they are stable over the horizon or the claim doesn't depend on them. **0.5** = rules named but parameters unchecked; or moving parameter acknowledged but effect not worked out. **0** = era rule treated as permanent while its parameter moves; or "the rules are changing" without a named, measured parameter.
- **7.1 Deep rules named** — each rule and where it enters / data showing it held in ≥1 earlier era.
- **7.2 Era rules named** — each rule and the period observed / data from that period.
- **7.3 Changing parameter named** — parameter with unit / sourced.
- **7.4 Parameter shown moving** — ≥2 dated values / sourced.
Mistakes: rewarding "this time is different"; treating deep rules as era rules (they need no parameter check).

**Overall**: ≥5/7 = passing overall, but always show every mark.

## 4. Components (tests 1 and 4 only)

Test 1 families: **People** (counts, ages, health, location; births, deaths, migration) · **Resources** (land, water, energy resources, minerals, food, ecology) · **Capacity** (built stock and output limits: plants, grids, housing, fabs, data centres) · **Money** (debt, interest, reserves, budgets, deficits) · **Physics & engineering** (energy density, efficiency, build times, failure rates) · **Geography** (distance, terrain, borders, chokepoints, climate zones).
Classify each anchor into exactly one family **by unit of measurement** (installed solar in GW → Capacity).

Test 4 actor types: **Government** (incl. central bank, courts, regulators, armed forces) · **Voters** · **Households & workers** (incl. unions) · **Firms** (incl. state-owned) · **Markets** (wages, prices, rates, FX, assets) · **Rival states**. Classify by what the actor *is*.

States: **Not considered** · **Considered and set aside** (mentioned, with a reason it doesn't matter; the most informative state) · **Used** (supplies support/response, claim survives without it) · **Load-bearing** (claim fails or reverses without it; for actors: depends on them responding or not as stated).
"Not considered" counts against a forecast only when the component **clearly applies** (directly measures, produces or responds to the variable). Name it and say why.

## 5. Grading rules (every step)

1. Grade the text and its cited sources, **not your own knowledge**. Do not supply reasoning the forecaster didn't give.
2. Grade as of the forecast date (historical: nothing written after).
3. One core claim at a time.
4. **Factors first, pass marks second**, with the passage behind every factor.
5. Doubt → lower level / lower mark.
6. Justify each pass mark in one sentence citing the deciding factors.
7. Never total density.

## 6. Two tiers

**Anchor (Tier 1)**: scores ≥6.5/7, dense, with a stated time lock. Must carry six fields: Claim (variable, direction, threshold, horizon) · Pass marks with justifications · Density profile (esp. 1.2, 1.3, 1.5) · Valid until (time lock of load-bearing anchor) · Checkpoints tied to named releases · Sources (≥2 independent; an anchor set should draw on ≥2 independent bodies of data).

**Radical estimate (Tier 2)**: bold forecast (breaks, transformations, many uncertain steps). **Not scored on the seven tests.** Checked against every anchor in its field whose time lock falls after the estimate's horizon begins: contradicts none → passes; contradicts one and explains how it's overcome → recorded with that explanation as its central assumption; contradicts without explanation → rejected.

## 7. Known biases to watch

Continuity (mitigated by precursor route) · Moderation (test 4 is symmetric) · Detachment (costly actions count) · Scorer (second grader) · Hindsight (grade as of date) · Survivorship · **Optimisation pressure** (used as a target, the rubric pulls toward safe topics, especially demography; don't pick or reshape a question because it scores well) · Source concentration (1.3) · Language/data bias (seek sources in the language of the place) · Data quality (name the release; record redefinitions).
