---
name: claim-intake
description: Turn any media into a list of checkable claims and forecasts. Transcribes or reads podcasts, lectures, YouTube videos, reels, TikToks, articles, threads, screenshots, PDFs or pasted text, then pulls out every prediction, factual claim and causal claim with speaker, timestamp and quote, ranked by what is worth auditing. Use when the user shares a link or file and asks "is there anything to audit here?", "what are they predicting?", "fact-check this video", or wants to talk through claims made in some media.
---

# Claim Intake

**Preferences:** before replying, read `.forecast-filter.md` in the project root, else `~/.claude/forecast-filter.md`, else any Forecast Filter preferences in the project instructions. Apply its language, register rules, format, length, depth, interaction, pushback, citations, sources and save settings; the user's instruction in the current message wins. Preferences change presentation and effort only, never the rubric's rules or the source floor. If none exist, use the defaults and end your first reply with one line: "Tip: run forecast-setup to set your style and format."

Get from "here's a video" to "here are the claims worth checking". Users rarely give clean claims; they give media. Your job is to do the reading, listening and sorting so the user only has to choose.

## 1. Get the words

Try the cheapest route that works, in this order. Before downloading anything or installing a tool, tell the user what and from where, and get a yes.

| Input | Route |
|---|---|
| Pasted text, screenshot, image | Read it directly (read on-screen text in images too). |
| Article, blog, thread, PDF link | Fetch the page or file. |
| YouTube, podcast, lecture page | 1) A published transcript or show notes on the page. 2) Captions: `yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "en.*" --convert-subs srt -o "transcript" <URL>`. 3) Audio + speech-to-text (below). |
| Reel, TikTok, short | Captions or on-screen text first (screenshots/frames); otherwise audio + speech-to-text. |
| Local audio/video file | `pip install faster-whisper` (needs ffmpeg), then transcribe with timestamps. |
| No tools available (e.g. claude.ai without code) | Ask the user to paste the transcript, upload the file, or share screenshots. Say which is fastest. |

Speech-to-text, minimal:
```python
from faster_whisper import WhisperModel
for s in WhisperModel("small").transcribe("audio.mp3", vad_filter=True)[0]:
    print(f"[{int(s.start//60):02d}:{int(s.start%60):02d}] {s.text.strip()}")
```

**Save long transcripts to a file and search it**; don't paste a full hour into the conversation. Scan for forecast markers: *will, going to, by 20xx, in N years, the next decade, inevitable, never, peak, end of, replace, collapse*, and for numbers, percentages and comparisons.

Record: title, speaker(s), venue, publication date, URL. The date matters: claims are graded as of when they were made.

## 2. Extract claims

For each claim:
- **Quote** verbatim (≤30 words) with timestamp or location, and **speaker**.
- **Type**: *forecast* (about the future) · *factual* (checkable now) · *causal* (X drives Y) · *opinion/value* (not checkable; note and skip).
- **Precise reading**: variable, direction, horizon, in one line. If vague, give the most charitable checkable reading and mark it *interpreted*.
- **Worth auditing?** High if it is the speaker's central claim, specific, consequential or widely repeated; low if it's an aside or unfalsifiable.

Group repeated versions of the same claim. Identify the **core claim** of the piece: the one that, if false, sinks the whole argument.

## 3. Hand back to the user

```
## Claims in: <title> (<speaker>, <date>)
Core claim: "<quote>" [mm:ss] → <precise reading>

| # | When | Speaker | Claim (quote) | Type | Precise reading | Worth auditing |
|---|---|---|---|---|---|---|

Not checkable (opinion/value): <brief list>
```

Then offer the next steps in one line each, and let the user pick:
- **Audit** a forecast → `forecast-audit`
- **Fact-check** a factual claim → `source-check`
- **Sanity-check** a bold claim against hard numbers → `anchor-check`
- **Build our own forecast** on the topic → `forecast-generation`
- **Just talk it through**: answer their questions about any claim, using the seven tests as a lens.
