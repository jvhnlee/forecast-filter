# Forecast Filter

A Claude plugin (a library of skills) for judging and building forecasts with **seven tests** drawn from a study of forecasts that came true and failed over twenty-five centuries, from Thucydides to Keynes.

| # | Test | Asks |
|---|---|---|
| 1 | Hard limits | Is it built on things you can count that change slowly: people, land, capacity, debt? |
| 2 | Already moving | Is the change already visible in measured data, backed by commitments? |
| 3 | Direction, not date | Does it say which way things move without staking everything on a date? |
| 4 | Adaptation | Does it allow people, markets and rivals to see it coming and react? |
| 5 | Wish vs forecast | Has the forecaster's hope been kept out of the evidence? |
| 6 | Who pays | What does the forecaster lose by being wrong? |
| 7 | Old rules | Does it rely on rules from an era that may be ending? |

Each test gets a pass mark (1 / 0.5 / 0), and 32 factors show how *thick* the reasoning is on a five-level depth scale. The full method is in [docs/The Forecast Rubric Manual.md](docs/The%20Forecast%20Rubric%20Manual.md).

## How it works

You bring a direction: one sentence, a paragraph, a link to a podcast, lecture or reel, or just a question. Claude brings the compute. It finds the original source and context, rebuilds the argument, reduces it to first-principles quantities, fact-checks the premises against primary data, runs the numbers, and then grades. It starts researching straight away and, in the same reply, asks where the claim came from: where you found it, how it reached you, whether it's your own hunch (switch this off with `ask_origin: off`). After that it asks only what only you know, and ends each step with a short menu of where it could dig next. You decide where the effort goes.

## Skills

| Skill | Use it to |
|---|---|
| **claim-intake** | Turn media (YouTube, podcasts, lectures, reels, articles, screenshots, PDFs) into a ranked list of forecasts and checkable claims, with speaker, timestamp and quote. |
| **forecast-audit** | Investigate a claim and put it through the seven filters. It reports two layers: the formal grade *as stated* (pass marks, density, components) and what the evidence says *against* each test. It also gives the crux, a fact-check table, the numbers, the fixes needed to pass, and a version of the claim that would pass. It can also just talk a claim through. Depths: `quick`, `standard`, `deep`. |
| **forecast-generation** | Build an original forecast with you: landscape scan → first principles and scenario model → claim, actors and the strongest case against → self-audit and forecast record. Pushes back on weak reasoning from either side. |
| **anchor-check** | Test a bold claim ("AI causes mass unemployment by 2040") against the near-certain anchors of its field instead of scoring it. |
| **source-check** | Find or verify a single statistic from primary sources and classify it as a fast, slow or fixed variable. |

### Designed HTML reports by default

Audits and forecast records are saved as a single self-contained HTML page (or published as an artifact on claude.ai): a finding as the title, the seven pass marks in a strip, the density block drawn to the manual's display rules, test-by-test cards, fact-check table and numbers. Style rules live in [design.md](skills/forecast-audit/references/design.md) and the page skeleton in [report.html](skills/forecast-audit/references/report.html), so every report looks the same. Set `format` in your preferences for text instead.

### Credible sources only

All web research follows [one source policy](skills/forecast-audit/references/sources.md): national statistics offices, central banks, the UN, World Bank, IMF, OECD, WHO, government agencies, legal records, company filings and peer-reviewed research. Aggregators are used only to find the primary release; blogs, SEO market reports and AI summaries are never evidence. Official statistics lag fast-moving news, so social media (X, Instagram, TikTok, YouTube, Reddit) is used as a labelled *signal*: for a speaker's own words, early warning of a change, or what people are saying, never as proof of a figure. Every such post, and the claim itself, gets a bait check for view-chasing wording such as "dead", "it's over" or "you won't believe". Figures that can't be verified are marked `(≈)` and graded down.

### Token use

Each `SKILL.md` is short. The rubric codebook (~4k tokens, condensed from the 95 KB manual), the analysis toolkit and the source policy load only when a skill runs. Lookup budgets scale with the depth you choose and are spent on the crux first. Long transcripts are saved to a file and searched rather than pasted into the conversation.

## Install

**Claude Code**

```
/plugin marketplace add jvhnlee/forecast-filter
/plugin install forecast-filter@forecast-filter
```

Then ask naturally ("audit this forecast: …", "help me forecast X to 2040") or call a skill directly, e.g. `/forecast-filter:forecast-audit`.

**Claude.ai / Claude Desktop**: zip any folder under `skills/` (for example `skills/forecast-audit/`) and upload it in *Settings → Capabilities → Skills*. Every skill is self-contained. Turn on web search for research. Upload `forecast-setup` too if you want saved preferences.

## Set your preferences (optional, two steps)

Run `/forecast-filter:forecast-setup`, or say "set up forecast filter". Pick a preset by number, then confirm or change four things: writing style, format, depth, and whether to ask where a claim came from. Or skip the steps with one line: "preset analyst, format essay, origin questions off".

Afterwards, just say "show my settings", "change format to essay", "turn off the origin questions" or "reset". Check a saved file with `python scripts/check.py --prefs <file>`.

| Preset | For |
|---|---|
| everyday (recommended) | Checking claims you come across, with the defaults |
| quick-check | "Is this reel legit?": short, plain, fast |
| fact-checker | Checking quotes before publishing: neutral, cited, strict sources |
| analyst | Testing executive and market forecasts: tables, scenarios, stakes |
| researcher | Formal grading: academic register, APA, full density block |
| strategist | Long-range decisions: decision memo, deep, firm pushback |
| learner | Learning the method: textbook style, terms explained |
| creator | Threads and scripts that explain or debunk a claim |
| team-standard | Shared house style (e.g. ISO drafting or ASD-STE100) committed to the repo |

Registers: plain, executive, journalistic, academic, encyclopedic (Wikipedia neutral point of view), ISO drafting, ASD-STE100 Simplified Technical English, textbook. Formats: report, bullets, textbook, essay, tables-first, decision memo, HTML, thread/script, slide outline. Full list: [options.md](skills/forecast-setup/references/options.md).

Preferences are saved to `~/.claude/forecast-filter.md`, or `.forecast-filter.md` in a project (it overrides the personal file and can be shared with a team). On claude.ai, paste the generated block into your Project instructions. Anything you say in a message overrides the saved settings. Preferences change style and effort, never the rubric's rules or the source policy.

## Example

> Audit this: "Bitcoin will hit $500k by 2027 as institutions pile in."

Expected result: test 1 fails (a price is a fast variable), test 3 fails (truth depends on the date), and the fix list suggests rewriting it around a slow quantity such as ETF holdings with a direction and a falsifier.

## Contributing

The rubric is v0.1 and every threshold is provisional. Proposals follow the manual's governance section: state the problem, the exact new wording, and a forecast whose grade would change.

Shared reference files are edited only in `skills/forecast-audit/references/`, then copied to the other skills:

```
python scripts/check.py --sync
```

## License

[CC BY 4.0](LICENSE). Use and adapt freely, with attribution.
