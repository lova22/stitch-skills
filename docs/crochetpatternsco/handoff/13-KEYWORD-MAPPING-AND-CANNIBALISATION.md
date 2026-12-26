# 13. Keyword mapping and cannibalisation control

Goal: every page owns ONE primary keyword and no two pages compete for it. This file is the rulebook; `scripts/check-keyword-conflicts.py` enforces it and `scripts/scan-pdfs.py` produces the first draft of the map for the PDF library.

## Research status (what was tried on 2026-12-26)
| Source | Result |
|---|---|
| Semrush exports (US, UK, CA, AU, ES, FR, DE), competitor reports | Done in October. All usable data is in `keywords.csv` and file 04. This is still the best data. |
| Search Console MCP keyword tools (volume, ideas, live results) | Not available on the free plan (Team plan, 29.99 euro a month). Not used. |
| Web search | Gives trends and topics, no search volumes. Trend signal: character and "ugly cute" amigurumi, kawaii animals, Christmas miniatures, beginner animal patterns (koala, penguin, owl, whale). |
| Search Console queries for this site | Almost nothing yet (about 22 impressions a month in October). Re-check; it becomes the best source once pages are indexed. |
| The 2,000+ PDFs | Not reachable from the AI sandbox. Needs the file list (run `scan-pdfs.py` on the owner's computer). |
So: no new volume numbers were invented. Items without a volume in `keywords.csv` need one Semrush lookup before they are prioritised.

How to get more volumes cheaply: Semrush Keyword Magic Tool with one seed per item from the scan ("crochet penguin pattern"), US database, volume 50+, export CSV; Google Keyword Planner (free with a Google Ads account); Pinterest Trends (free, shows seasonal timing); Google Trends; Google autocomplete and "People also ask" for wording; later Search Console queries.

## The grammar of a keyword
- Pattern pages: `crochet <item> pattern` (US words). The bare phrase is owned by ONE page per item.
- A second page for the same item must add a real modifier that people search: size (mini, giant), style (amigurumi, realistic), outfit (with sweater), skill (easy, for beginners), season (christmas), use (keychain, baby rattle). If no modifier is searched, do not create a second page: put the second pattern in the same page as a "variation" or in the roundup.
- Roundup pages own the plural and list intent: `free crochet <item> patterns`, `best crochet <item> patterns`, `<n> free crochet <item> patterns`.
- Hubs (categories, levels) own the broad head terms: baby blankets, hats, beginner patterns.
- Guides and tutorials own `how to ...` and chart or technique keywords.
- Tools own tool words (`converter`, `calculator`).
- Local synonyms are NOT new pages: bunny = rabbit, sweater = jumper = jersey, hat = beanie = toque, bag = purse, Christmas = xmas, dishcloth = washcloth. Put them in the text, FAQ or headings of the one page.

## Who may own what (page-type ownership)
| Intent | Owner page type | Example |
|---|---|---|
| Browse everything | Home, `/patterns/` | "free crochet patterns", "free crochet patterns pdf" |
| Broad category | Category hub | "crochet blanket pattern", "crochet hat pattern" |
| Skill level | Level hub | "crochet patterns for beginners" |
| List of one item | Roundup | "free crochet bunny patterns" |
| One specific pattern | Pattern page | "crochet bunny pattern" |
| How to do something | Guide or tutorial | "magic ring crochet", "moss stitch crochet" |
| Reference chart | Chart guide | "crochet hook size chart" |
| Calculate or convert | Tool page | "crochet hook size converter" |
A pattern page never targets a "how to" phrase, and a tutorial never targets "[item] pattern".

## Decision tree for a new page or PDF
1. Normalise the keyword (US words, singular, synonyms merged). 2. Does any live or planned page already have it as primary or secondary? If yes: do not create a page; improve that page, or add this PDF as a variation there. 3. Does a page cover the same intent with 2 or more shared main words? Make the new keyword differ by a searched modifier, or merge. 4. Is it a list intent? Create or extend the roundup, not a pattern page. 5. Assign one primary and 2 secondaries that no other page uses. 6. Run the checker on the full CSV. 7. Add links: new page to hub and to siblings; hub or roundup and two related pages to the new page.

## Rules the checker enforces
- ERROR: two pages share a primary keyword; one page's primary is another page's secondary.
- WARN: any keyword of one page has the same significant words as any keyword of another (generic words such as crochet, pattern, free, easy, how, to are ignored; synonyms and plurals are merged); two pages target the same item with no different modifier.
- REVIEW: two pages share two or more significant words: a human decides if the pages answer different questions (the hook size chart and the converter do).
Usage: `python3 scripts/check-keyword-conflicts.py content-inventory.csv pdf-keyword-map.csv`.

## Current ownership of the main keywords (live site)
| Keyword (primary unless noted) | Owner |
|---|---|
| free crochet patterns | Home (page 11) |
| free crochet patterns pdf | `/patterns/` archive (set in theme, no post field) |
| crochet patterns for beginners | `/level/beginner/` (term text) |
| how to find good free crochet patterns | post 40 |
| how to read crochet patterns | post 26 |
| crochet abbreviations / us vs uk crochet terms | post 23 (draft 90 must not reuse them) |
| crochet hook size chart | post 24 |
| crochet hook size converter | page 63 |
| crochet hat size chart | post 36 |
| crochet yarn weight chart | post 25 |
| crochet gauge swatch | post 37 (drafts 86 and 87 must use different keywords or merge) |
| how to read crochet charts | post 39 (drafts 88 and 89 must use different keywords or merge) |
| crochet bunny pattern / koala / sheep / christmas van / elf doll | posts 41, 42, 69, 80, 83 |
| moss stitch crochet; how to crochet a blanket; how to join yarn in crochet; crochet borders; front post double crochet; how to hold a crochet hook; magic ring crochet; crochet washcloth | posts 91 to 94, 99 to 102 |
| crochet christmas ornaments; amigurumi for beginners; how to join granny squares; crochet baby toys safety; best yarn for crochet blankets; beginner crochet stitches | posts 31 to 35 and 38 |

## Fixes applied on 2026-12-26 (Rank Math focus keywords)
- Post 26: removed the secondary "crochet pattern abbreviations" (belongs to post 23); added "understand crochet pattern instructions".
- Post 40: removed the secondary "free crochet patterns" (belongs to the home page); now "how to find good free crochet patterns, find free crochet patterns, best free crochet pattern sites".
- Post 34: "safe yarn for baby blanket" (too close to post 35) became "safe yarn for crochet baby toys".
- Home (11): focus keywords were empty; now "free crochet patterns, crochet patterns pdf, free crochet pattern library".
Result of the checker after the fixes: 0 errors, 0 warnings, 2 reviews (hook chart vs converter: tool vs chart; hook chart vs hat chart: different subject).
Still unresolved: the five drafts 86 to 90 have no keywords; they overlap posts 37, 39 and 23 (file 05).

## How to map 2,000 PDFs
1. `scan-pdfs.py` creates `pdf-keyword-map.csv` (one row per file, proposed primary keyword from the detected item, `needs_modifier` where files share an item).
2. Sort by `item_group`. For each group decide: one roundup page, one head pattern page, modifiers for the rest, or merge. Write the final `primary_keyword` and 2 `secondary_keywords`.
3. Look up volume for each item and modifier (Semrush) and write it in `keywords.csv`.
4. Run the checker; fix until 0 errors and 0 warnings.
5. Create pages in batches (file 12) and re-run the checker with the live `content-inventory.csv` regenerated from WordPress (query in file 07).
`pdf-keyword-map-template.csv` shows the columns, filled with the five published patterns.
