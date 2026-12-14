# Preference Options and Presets

## Presets (start here; one preset covers most users)

List them in this order. Each preset sets only the keys shown; every other key keeps its default.

| # | Preset | Who it's for | Keys it sets |
|---|---|---|---|
| 1 | **everyday** (recommended) | Anyone checking a claim they came across | defaults only |
| 2 | **quick-check** | Saw a reel or headline, wants "is this legit?" on a phone | `register: plain`, `format: brief-bullets`, `depth: quick`, `interaction: autopilot`, `pushback: gentle`, `citations: inline-links` |
| 3 | **fact-checker** | Journalist or editor checking a quote before publishing | `register: journalistic`, `format: report`, `citations: numbered`, `sources: tier-a-only` |
| 4 | **analyst** | Investor or strategist testing a market or executive forecast | `register: executive`, `format: tables-first`, `probability: on` |
| 5 | **researcher** | Academic or policy analyst grading forecasts formally | `register: academic`, `depth: deep`, `citations: apa`, `grade_display: words` |
| 6 | **strategist** | Founder building anchors for a long-range decision | `register: executive`, `format: decision-memo`, `depth: deep`, `pushback: firm`, `save_outputs: ./forecasts` |
| 7 | **learner** | Student or new user learning the method | `register: textbook`, `explain_terms: inline`, `pushback: gentle` |
| 8 | **creator** | Writing a thread, script or video about a claim | `register: plain`, `format: thread-script`, `citations: inline-links` |
| 9 | **team-standard** | Organisation wanting identical output from everyone | `register: ste`, `format: report`, `interaction: autopilot`, `ask_origin: off`; saved as the project file |

## Settings

Show the plain name to the user; the key is for the file. Defaults come first in each list.

| Plain name | Key | Options (default first) | What it changes |
|---|---|---|---|
| Language | `language` | user's language · any language | Output language. Sources stay in the language of the place. |
| Spelling | `spelling` | UK · US | Spelling and number formatting. |
| Writing style | `register` | plain · executive · journalistic · academic · encyclopedic · iso · ste · textbook | Voice and vocabulary (rules below). |
| Format | `format` | html · report · brief-bullets · textbook · essay · tables-first · decision-memo · thread-script · slides-outline | Shape of the output. `html` is the designed report page; `report` is the same content as text. |
| Length | `length` | standard · short · long | Words per answer before the user asks for more. `short` is 200 words or fewer plus a table. |
| Depth | `depth` | standard · quick · deep | Research effort: about 10, 4 or 25 web lookups. |
| Ask where a claim came from | `ask_origin` | on · off | On: the first reply asks up to 3 short questions about where the claim came from, how it reached the user and whether it's their own hunch, while research starts. Off: no origin questions. |
| Checkpoints | `interaction` | guided · autopilot | Guided: pause at checkpoints with a menu of next steps. Autopilot: run through and list judgement calls at the end. |
| Questions at once | `questions_per_checkpoint` | 3 · 1 · 5 | The most questions asked in one message. |
| Pushback | `pushback` | firm · gentle · relentless | Gentle: flag once. Firm: flag and record overrides. Relentless: also challenge every unstated assumption. |
| Explain terms | `explain_terms` | off · inline · glossary-at-end | Define rubric terms when first used. |
| Grade display | `grade_display` | symbols · words · pass-marks-only | How factor depths are shown in text output. |
| Evidence column | `evidence_layer` | on · off | The *against the evidence* findings in audits. |
| Probability estimate | `probability` | off · on | Adds a separately labelled probability. It is never mixed with pass marks, which measure reasoning. |
| Citations | `citations` | numbered · inline-links · apa · chicago | Citation style. Access dates are always kept for web sources. |
| Sources | `sources` | strict · tier-a-only · custom | Strict: Tier A, Tier B for events, Tier C social media as labelled signals only. Tier-a-only: drops B and C. Custom: list `allow:` and `block:` domains. |
| Regions | `regions` | none · e.g. "Japan, EU" | Regions whose statistics offices come first. |
| Units | `units` | metric, USD · imperial; any currency | Units and currency conversion (rate, source and date stated). |
| Save to | `save_outputs` | ./forecast-audits · folder path · off | Where audit and forecast files are written. |
| Your name | `author` | blank · your name | The report credit line, "NAME, co-authored by Claude". Blank: ask once, then save it. |
| Your stake | `my_stake` | blank · free text | Declared once, for tests 5 and 6 when building forecasts. Reconfirmed each time it's used. |

## Writing style rules (copy the chosen one into `register_rules`)

- **plain**: short sentences, everyday words, active voice, define jargon once.
- **executive**: answer first, then the reasons; numbers in every point; no hedging beyond the stated uncertainty.
- **journalistic**: neutral, attributed ("according to"), inverted pyramid; no adjectives that judge.
- **academic**: formal, precise, explicitly hedged; methods stated; full citations.
- **encyclopedic** (Wikipedia-style neutral point of view): describe, don't argue; attribute every contested view to its holders; proportionate weight to each view; no "we" or "you".
- **iso** (ISO/IEC Directives Part 2 drafting): "shall" = requirement, "should" = recommendation, "may" = permission, "can" = possibility; numbered clauses; defined terms used consistently; no narrative.
- **ste** (ASD-STE100 Simplified Technical English, aerospace maintenance style): one instruction per sentence; procedural sentences of 20 words or fewer, descriptive of 25 or fewer; active voice; approved simple words with one meaning each; avoid "-ing" forms as nouns or adjectives; use numbered steps for sequences.
- **textbook**: headed sections, a definition before each use, a worked example per idea, a summary at the end.

Rules for every style: the rubric's defined terms keep their defined meanings; core claims stay neutral (no collapse, boom or triumph); the evidence labels *sourced*, *estimated* and *judged* stay.
