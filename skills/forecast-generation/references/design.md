# Report Design

Build every HTML report from `report.html`: copy its `<head>` and `<style>` unchanged and fill the sections. Never restyle a report.

The idea behind every rule: **counted, not claimed**. A report earns belief by showing its working: a finding stated plainly, the count behind it and the source behind the count. Nothing on the page may compete with the evidence. (This is a compass, never printed.)

Most of this file is prohibitions. If a choice matches anything below, don't make it. If nothing covers it, choose the quieter option.

## Prohibited

### Lines and boxes
- Eyebrow lines: no short accent rule above or below any heading or element, whether from a border, thin div, pseudo-element, SVG line or underline.
- Horizontal rules, dividers, borders and outlined boxes of any kind, including table borders, cell borders and outlined tags. Structure comes from shaded fills and gaps.
- Square boxes. Every fill is rounded (see Shape).

### Labels and furniture
- Eyebrow labels, kickers and category labels above headings or blocks ("THE CRUX", "VERDICT").
- Captions, source lines or notes under figures. A figure has one title above it and nothing below; the interpretation goes in the next paragraph.
- Running heads, status bars, headers, footers, page numbers and badges.
- Labels on legends ("depth", "key"): legend swatches carry their own names only.
- Leader dots, thumbnails or icons in the contents list.
- Sources in boxes, cards, shaded rows or tables. Sources are plain text (see Components).

### Characters and typography
- Text in capitals, letter-spaced lowercase, or a single headline word coloured or italicised for emphasis.
- Bullet lists, and the characters • (bullet), · (middle dot) and … (ellipsis). No three-dot ellipses either. Use numbered rows, tables or card grids.
- Dashes, slashes or middle dots between items or in ranges. Write "and", commas, and "1859 to 1927".
- Questions, teasers or topics as headlines ("Will AI make money irrelevant?", "The surprising truth about…"). Every h1 and h2 states a finding.
- A third typeface, display or script fonts, and weights without a font file (use only Inter 400, 500, 600, 700 and Source Serif 4 400, 400 italic, 700).
- Sans-serif running sentences. Prose is always Source Serif 4; Inter is for headings, labels and numbers.
- Hype and certainty words: proves, clearly, stunning, debunked, destroyed, game-changer, leverage, unlock, deep dive, landscape.
- More than one quotation per source, or any quotation of 15 words or more. Paraphrase instead.

### Colour
- One colour carrying two meanings in one view (one page is one view). On a page with pass cells or depth, #2B63B0 is not used as a chart series or icon colour, and icons are navy.
- Red for a group or category when red also means a miss, fail or loss on the page.
- Tints used as decoration. Each tint has one meaning: blue positive, red negative, ochre discovery.
- Retired or legacy tokens (#7C55B5, #E3EBF7, #DCE7F6, #E9EDF2, #F4F5F7), and colours picked by eye.
- Print greys on screen (#B3B9C3, #8A93A3, #5b6270): use #646C7A and #4A5160 instead.
- Meaning carried by colour alone. Pass marks carry icons, component states carry weight, series carry direct labels.
- White component words, or depth and pass cells set directly on navy.

### Imagery and decoration
- Photographs, portraits, stock images, AI illustration, clip art, 3D, gradients, textures, shadows and glows.
- Emoji, filled icons, and icons used as bullets. Icons are Lucide outline icons only.
- A logo, wordmark, monogram or byline block.

### Charts and scores
- Counts, totals, averages or "n of n addressed" in a density block. Density is never summed or averaged, nor aggregated across forecasters.
- Highlights, underlines or boxes on component words.
- Axis lines, tick marks, gridlines, baselines, frames, dual axes, pies, donuts, radar charts, gauges and rings.
- Showing the score as a percentage, probability or stars. The only total allowed is the TestStrip's "out of 7", printed as 2 or 2.5, never 2.0.
- Simulated or interpolated data drawn as measured. Estimates say so in the paragraph after the figure.

### Build
- External JavaScript, frameworks or trackers. One self-contained file; fonts are the only external request and fall back cleanly.
- Content hidden behind tabs, accordions, carousels or modals; essential information found only on hover. Hover may add a quote, never a finding.
- Animation in a static report.

## Basics

### Typefaces and colour roles

| Role | Value |
|---|---|
| Headings, labels, numbers, figures, legends | Inter, falling back to system-ui; lining tabular numerals |
| Running sentences | Source Serif 4, falling back to Georgia; old-style proportional numerals |
| Heading and emphasis ink | navy `#13233F` |
| Body ink | `#1d1d1f`; card text `#2a2f38`; labels `#3a4150` |
| Secondary text | `#4A5160` (screen) |
| Absence (not addressed, not considered, NR) | `#646C7A` (screen) |
| Page | white `#FFFFFF` |
| Grouping fill | surface `#F3F5F8` |
| Meaning tints | positive `#D9E5F5`, negative `#F3D9D4`, discovery `#FBEFD5` |
| Component tray | `rgba(19,35,63,0.065)` |
| Pass marks | full `#2B63B0` + white check; half `#A9C2E6` + navy minus; none `#E8EBF0` + `#646C7A` cross |
| Depth 0 to 4 | `#EEF0F3`, `#E3ECF8`, `#C5D7F0`, `#94B5E3`, `#2B63B0` (text navy, white on 4, `#646C7A` on 0) |
| Chart series, in order | `#2B63B0`, `#B8483A`, `#14998A`, `#C8901A` (always labelled); projections and targets `#A9C2E6`. On pages with pass cells, start at `#14998A` |

### Type scale (screen: print points × 1.6 px)

| Role | Face and weight | Size | Line height | Notes |
|---|---|---|---|---|
| H1 | Inter 700, navy | 40px (30px under 640px) | 1.12 | Letter spacing -0.022em; title case; a finding |
| H2 | Inter 700, navy | 23px | 1.22 | Title case; a finding |
| H3, card title | Inter 700, navy | 17px | 1.3 | Numbered: "1. Hard limits" |
| Body | Source Serif 4 400, ink | 17px | 1.56 | 12px after paragraphs; paragraphs of 2 to 6 sentences |
| Bold lead | Source Serif 4 700, navy | as body | as body | Opens every key paragraph and carries its argument |
| Panel text | Source Serif 4 400 | 16px | 1.45 | Labels Inter 600 15px navy, ending in a colon |
| Card text | Source Serif 4 400, `#2a2f38` | 15px | 1.42 | |
| Figure title | Inter 700, navy | 16px | 1.3 | Sentence case noun phrase with unit; no full stop |
| Legend, table text | Inter 400, `#3a4150` | 14px | 1.4 | 10px swatches, radius 2px |
| Density test name | Inter 600, navy | 15px | 1.2 | |
| Factor cell | Inter 400 | 12px | 1.18 | Cell min height 40px, padding 6px |
| Tray words | Inter, by state | 13px | 1.3 | |
| TestStrip label | Inter 400, `#3a4150` | 12px | 1.2 | Total: Inter 700 24px navy |
| Hero number | Inter 700, navy | 48px | 1 | Label Source Serif 4 16px, at most 8 words |
| Credit line | Inter 400, `#4A5160` | 13px | 1.4 | Exactly "NAME, co-authored by Claude" |

Hierarchy comes from size, weight and space alone.

### Shape and spacing

| Token | Value |
|---|---|
| Radius | cell 4px, tray 6px, card and panel 8px, tile 10px |
| Gaps | cells 3px, cards 7px, list rows 4px |
| Page column | max 760px, padding 48px top, 24px sides, 80px bottom |
| Between sections | 48px above each h2 |
| Figures | 16px above, 22px below, never split across a print page |
| Padding | panel 16px 20px; card 14px 18px 10px; list row 10px 16px; tray 8px 12px |

## Components

| Component | Use | Rule |
|---|---|---|
| Panel | Directly under the h1 | Shaded fact box, navy Lucide icon left, four labelled lines: Forecaster, Position when forecasting, Forecast, Outcome |
| TestStrip | Under the panel | Seven pass cells with short test names, then the total "of 7" |
| DensityBlock | The hero figure | Figure title, two unlabelled legend lines (depth swatches; state words in a tray), rows of test name, pass cell and six-column factor cells ending early, trays under tests 1 and 4 spanning the row's factor count, then a bold-lead reading paragraph |
| Card | Parallel items (the seven tests) | Two-column grid, shaded or tinted by meaning, title "1. Hard limits", serif text |
| NumberedList | Anything that would be a bullet list | Shaded rows, navy numeral, sentence opening with a bold lead |
| HeroNumber | Up to three key numbers | Navy number with unit, short serif label, on a surface tile |
| BarChart | At most one per report | Figure title above; horizontal bars with direct value labels, no axes; one meaning per colour |
| Table | Fact-checks | Rows as shaded fills with 3px gaps, no borders; verdict words on meaning tints |
| Sources | The end of the report, before the credit | Plain text under an h2 "Sources": a numbered list in Source Serif 4 at 15px, no fill, box or rule. Each entry reads `Organisation, *Publication title*, date. URL`, with the URL in secondary grey and never underlined |
| CreditLine | The foot of the page | One line, nothing above it |

Disclose co-authorship where it bears on a judgement: say in the text that the grade was made by one AI grader.
