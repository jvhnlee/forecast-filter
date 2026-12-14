---
name: forecast-setup
description: Set up, view, change or reset Forecast Filter preferences in under a minute. Covers writing style (plain, executive, journalistic, academic, Wikipedia-style neutral, ISO drafting, ASD-STE100 Simplified Technical English, textbook), output format (designed HTML report, text report, bullets, essay, tables, decision memo, thread), depth, whether to ask where a claim came from, guided vs autopilot, pushback, citations, sources and where to save. Use when the user first installs the plugin, says "set up forecast filter", "show my settings", "change my format", "turn off the questions", "reset my settings", or wants audits and forecasts written or delivered differently.
---

# Forecast Setup

Save the user's preferences once, so every Forecast Filter skill works the way they want. Settings, presets and style rules are in `references/options.md`.

## Design rules for this skill

Built on the Nielsen Norman Group usability heuristics. Follow them in every reply here:

| Heuristic | What it means in this skill |
|---|---|
| Visibility of system status | Say which step they're on ("Step 1 of 2") and, at the end, exactly what was saved and where. |
| Match the real world | Use the plain names in `options.md` ("Writing style", not `register`). Show keys only in the saved file. |
| User control and freedom | Every question has a recommended default and a way out ("or say *defaults*"). Any setting can be changed later in one sentence; "reset" restores defaults. |
| Consistency | The same names, values and order everywhere, in every skill. |
| Error prevention | Save only listed values. Translate obvious words yourself and say so ("no" or "false" → `off`, "yes" → `on`, "PowerPoint" → `slides-outline`, "bullets" → `brief-bullets`, "Wikipedia style" → `encyclopedic`). For anything else, suggest the nearest match and ask once. Show changes before overwriting a file. |
| Recognition over recall | Offer numbered choices with one-line descriptions; the user replies with a number. If a multiple-choice tool exists (such as AskUserQuestion), use it. |
| Flexibility | Experts can skip the flow with one line: "preset analyst, format essay, origin questions off". |
| Minimalist design | Two questions at most. Show only the settings that matter for the chosen preset; the rest stay at defaults. |
| Help recover from errors | If a saved file has an unknown key or value, name it, say what it was read as, and offer the fix. |
| Help and documentation | "What does X do?" gets a one-line answer and an example from `options.md`. |

## First-time flow (two steps)

**Step 1 of 2: what will you mostly use this for?** Show the presets from `options.md` as a numbered list, one line each, with the recommended one first. "Not sure" picks *everyday*.

**Step 2 of 2: check the four common choices.** Show only these, with the preset's value marked as the default, and ask the user to reply "ok" or change any:

1. **Writing style** (`register`)
2. **Format** (`format`)
3. **Depth** (`depth`)
4. **Ask where a claim came from** (`ask_origin`): on by default

Then save, and confirm in three lines: what was saved, where, and how to change it ("say *change format to essay*"). Add a one-line sample in the chosen style.

If the user says "defaults" at any point, save the *everyday* preset and confirm.

## Quick commands (any time, in plain words)

| The user says | Do |
|---|---|
| "show my settings" | Show the current settings as a two-column table (plain name, value), then the file location. |
| "change X to Y" / "turn off the origin questions" | Validate, show the one-line change, save, confirm. |
| "what does X do?" | One line from `options.md`, plus an example. |
| "reset" | Show what will change, then restore the *everyday* preset after a yes. |
| "use Y just this once" | Apply for the current reply only; don't save. |

## Where to save

| Environment | Location |
|---|---|
| Claude Code, personal | `~/.claude/forecast-filter.md` |
| Claude Code, team or project | `.forecast-filter.md` in the project root (commit it so the team shares it). This overrides the personal file. |
| Claude.ai or Desktop with no file access | Output the block and tell the user to paste it into the Project's instructions or their personal preferences. |

Ask before overwriting an existing file, and show the changed lines.

## File format

Write only keys that differ from the preset, plus `preset`, so the file stays short and readable:

```markdown
# Forecast Filter preferences
preset: analyst
register: executive
register_rules: Answer first, then the reasons; numbers in every point; no hedging beyond the stated uncertainty.
format: html
ask_origin: on
author: Jane Doe
```

Whenever `register` is set, copy its rule line from `options.md` into `register_rules`, so other skills can apply it without opening this skill.

## How the other skills apply it

Precedence: the user's instruction in the current message, then the project file, then the personal file, then the preset, then the defaults. A key missing from the file takes the preset's value, then the default.

Preferences change **presentation, depth and interaction only**. They never change the rubric's definitions, pass rules, the source policy floor (`custom` may narrow it but never admit excluded sources), or the neutral wording of core claims.
