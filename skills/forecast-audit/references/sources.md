# Credible Source Policy

Every figure used as evidence must come from a source on this list, traced to the organization that produced it. If it can't be, say so; never fill the gap from memory.

## Tier A — primary data (use first)

| Kind | Examples (domains) |
|---|---|
| National statistics offices | US Census `census.gov`, BLS `bls.gov`, BEA `bea.gov`; UK ONS `ons.gov.uk`; Eurostat `ec.europa.eu/eurostat`; China NBS `stats.gov.cn`; Japan `stat.go.jp`, `e-stat.go.jp`; Korea KOSTAT `kostat.go.kr`; Canada `statcan.gc.ca`; Australia ABS `abs.gov.au`; India MoSPI `mospi.gov.in`; Germany `destatis.de`; France `insee.fr`; Brazil `ibge.gov.br` |
| Central banks & monetary data | `federalreserve.gov`, FRED `fred.stlouisfed.org` (hosts others' series: cite the original agency), `ecb.europa.eu`, `bankofengland.co.uk`, `boj.or.jp`, `pbc.gov.cn`, BIS `bis.org` |
| Intergovernmental bodies | UN DESA / World Population Prospects `population.un.org`, `un.org`; World Bank `data.worldbank.org`; IMF `imf.org`; OECD `oecd.org`, `data-explorer.oecd.org`; WHO `who.int`; ILO `ilo.org`, `ilostat.ilo.org`; FAO `fao.org`; UNCTAD; WTO; IEA `iea.org`; IRENA |
| Government science & resource agencies | EIA `eia.gov`, USGS `usgs.gov`, NOAA `noaa.gov`, NASA `nasa.gov`, Copernicus, national energy/health ministries' statistical releases |
| Laws, budgets, filings (for commitments) | Official gazettes and legislature sites (`congress.gov`, `legislation.gov.uk`, `eur-lex.europa.eu`), budget offices (CBO `cbo.gov`, OBR `obr.uk`), regulator databases, company filings (SEC EDGAR `sec.gov`, annual reports on the company's investor site) |
| Peer-reviewed research | Journals reporting their own measurement (via publisher site, DOI, PubMed `ncbi.nlm.nih.gov`) |

## Tier B — corroboration and events (use with a label)

- **Wire services and newspapers of record** (Reuters, AP, AFP, Bloomberg, Financial Times, The Economist, Nikkei): acceptable to *date an event or commitment* (a law passed, a plant opened, a contract signed) when no official record is reachable. Not acceptable as the source of a statistic when the primary release exists; follow the link to it.
- **Aggregators** (Our World in Data, Statista, Trading Economics, Wikipedia): use only to *find* the primary source, then cite the primary. Never cite them as the evidence.
- **Independent research institutes** with published methods (e.g. Pew Research Center, NBER, Brookings, IFS, RAND, Lancet/IHME GBD): acceptable as an independent source for 1.3 when they collected or computed the data themselves.

## Tier C — fast signals (social media and creator content; leads, never proof)

Official statistics lag by months or years, so they miss fast-moving news: a launch, a layoff, a policy U-turn, a viral trend. Social platforms (X, Instagram, TikTok, YouTube, Reddit, LinkedIn, Substack, newsletters, podcasts) often show it first. Use them for three jobs only:

1. **The original wording.** A speaker's own post or video is the primary record of *what they said* (not of whether it's true).
2. **Early warning.** A fast change that Tier A data can't show yet. Report it as a *signal*, then look for confirmation from Tier A or B.
3. **Sentiment and spread.** What people are saying, as a fact about attention, never about the world.

Rules for Tier C:
- Label every use **Signal (unconfirmed)** and name the account and date. A signal can never support a figure or a pass mark, and never counts as an independent source.
- Prefer the account closest to the event: the company, agency or person themselves, then a named reporter on the scene; reposts and commentary last.
- Confirm before relying on it: search for a Tier A record or Tier B report of the same event. If none exists, say so.

### The bait check (run on every Tier C item, and on the claim itself)

Content built for views loses credibility. Count these markers:

| Marker | Examples |
|---|---|
| Death and ending words | "dead", "is over", "it's over", "RIP", "finished", "the end of", "obsolete", "collapse" |
| Curiosity bait | "you won't believe", "nobody is talking about", "what they don't want you to know", "this changes everything", "wait for it" |
| False urgency | "BREAKING" without a source, "before it's too late", "act now", "last chance" |
| Certainty and hype | "guaranteed", "100 per cent", "game-changer", "insane", "every expert agrees" |
| Form | headline in capitals, emoji arrows or sirens, round huge numbers with no date or source |
| Incentive | the account sells a course, tool or service that the claim promotes |

- **One marker:** note it and check the substance.
- **Two or more, or any incentive marker:** treat the item as bait. Use it only for job 1 or 3, never for job 2, and say so.
- **On the claim being audited:** bait wording is a finding for test 5 (wish vs forecast: narrative instead of a measurable claim) and test 3 (no measurable variable). Report it in plain words; it never changes the formal marks by itself.

## Excluded — never use as evidence

Blogs, Medium/Substack opinion, SEO "market will reach $X by 2030 at Y% CAGR" market-research press releases, content farms, social media (except as Tier C signals above), forums, AI-generated summaries, advocacy material without data, vendor white papers, and any page that does not name where its figure came from.

**Interested sources**: an industry body measuring the size of its own industry, a company forecasting demand for its own product, or a government reporting its own target is a *statement* or carries a *stake in the outcome*. Use it for direction at most, label it, and flag it under Test 6.

## Rules

1. **Trace to primary.** If a news story cites a statistic, find the release it came from.
2. **Independence is about data collection, not outlets.** Five articles on one release = one source.
3. **Record every figure as:** value · unit · reference date · organization · publication · publication date · URL. Missing any → the figure is at most **Specific (3)**, not **Evidenced (4)**.
4. **Unverified figures** (from memory, or a page you couldn't open) are marked `(≈)` and graded no higher than Specific. Say which release would confirm them.
5. **Latest vintage wins.** Statistics are revised; use the latest release and note revisions or redefinitions.
6. **Language of the place.** For a country-specific claim, prefer that country's own statistics office, in its language if needed.
7. **No figure without a source; no source without a figure.** Don't cite a source for a number it doesn't contain.

## Searching efficiently

- If the search tool accepts a domain allowlist (e.g. `allowed_domains`), pass the Tier A domains relevant to the topic. Otherwise add `site:` operators: `site:population.un.org`, `site:data.worldbank.org`, `site:stats.gov.cn`.
- Query for the *release*, not the claim: "World Population Prospects 2024 population aged 65+ Japan" beats "is Japan ageing".
- One search per load-bearing figure, then fetch the release to confirm the number. Stop once a figure is confirmed; don't keep searching for agreement.
- Spend searches on load-bearing anchors and falsifier data series first; secondary details can stay `(≈)`.
