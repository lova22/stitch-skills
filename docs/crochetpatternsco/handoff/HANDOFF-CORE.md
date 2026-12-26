# crochetpatternsco.com: HANDOFF CORE (all hand-over documents, data files and scripts in one file)

Prepared 2026-12-26. Give this one file to another AI assistant. It contains the 14 handoff documents, the keyword and inventory data, and the two scripts. For the original working notes also give FULL-HANDOFF.md.


---

# FILE: handoff/00-README.md

# crochetpatternsco.com: hand-over pack for another AI assistant

Prepared 2026-12-26 from the Claude Code cloud sessions that built and ran the project from October to December 2026.
Purpose: let any AI assistant (or a human) continue the same work without asking the owner to explain it again.

## What the project is (one paragraph)
crochetpatternsco.com is a free library of crochet PDF patterns on WordPress. The goal is TRAFFIC (Google, Pinterest, AI answers), not sales. About 1,000 PDFs are planned; PDFs are stored on Cloudflare R2 at `files.crochetpatternsco.com`. Each pattern has its own SEO article page, and guides and tutorials support them.

## How to use this pack with another AI
1. Give the assistant the file `FULL-HANDOFF.md` (everything in one file) or, if it can read a folder, the whole folder `docs/crochetpatternsco/`.
2. Paste the system prompt from `10-PROMPTS-FOR-ANOTHER-AI.md` as its first instruction.
3. Tell it the first task, using one of the starter prompts in that file.
4. Check which tools it has. If it has WordPress access (WPVibe or another WordPress MCP), it can do the work itself. If not, it writes the content and you paste it into WordPress; section "No WordPress access" in file 10 explains how.

## Reading order
| File | What is inside |
|---|---|
| `01-PROJECT-BRIEF.md` | Goal, owner, working style, brand, markets, rules that never change |
| `02-ARCHITECTURE.md` | WordPress theme, content model, meta fields, SEO layer, hosting, Cloudflare, R2, media pipeline |
| `03-SEO-STRATEGY-AND-TECHNIQUES.md` | Every SEO technique used, the Rank Math 90+ recipe, schema, internal links, GEO, Pinterest, links |
| `04-KEYWORDS.md` and `keywords.csv` | All researched keywords with volume and difficulty, clusters, local wording, first-30 targets, competitor lessons |
| `05-CONTENT-INVENTORY.md` and `content-inventory.csv` | Every page, guide and pattern: IDs, slugs, focus keywords, SEO titles, status, PDFs |
| `06-WORKFLOWS.md` | Step by step: new pattern, guide, pins, PDF redesign, weekly check, theme change |
| `07-WORDPRESS-AND-TOOLS-CHEATSHEET.md` | Exact API calls, WP-CLI commands, tool quirks, quotas |
| `08-RULES-LESSONS-GOTCHAS.md` | Rights rules, mistakes already made, traps |
| `09-ROADMAP-OPEN-TASKS.md` | What to do next, in priority order |
| `10-PROMPTS-FOR-ANOTHER-AI.md` | System prompt, starter prompts, no-WordPress-access mode |
| `11-ARTICLE-TEMPLATE.md` | Article skeleton, block markup, meta fields template, checklists |
| `12-SCALING-PLAN-2000-PDFS.md` | How to publish 2,000+ PDFs safely: screening, batches, bulk creation, storage, monitoring |
| `13-KEYWORD-MAPPING-AND-CANNIBALISATION.md` | The rules that stop pages fighting for the same keyword, current keyword ownership, how to map the PDF library |
| `scripts/` | `scan-pdfs.py` (PDF folder to keyword map with rights flags), `check-keyword-conflicts.py` (finds overlapping keywords) |
| `pdf-keyword-map-template.csv` | Columns for the PDF keyword map, filled with the five published patterns |
| `../*.md` | The original working documents (design system, Pinterest pipeline, keyword plan, research plan, project notes, Rank Math recipe) |

## How current is it
- Project notes (`../PROJECT-NOTES.md`) end on 2026-10-25.
- The live site was checked on 2026-12-26 with read-only queries; the inventory in file 05 comes from that check.
- Posts with IDs 86 to 102 were created AFTER the last project note, in another session. Their content was not reviewed for this pack. See file 05.
- Search Console numbers in this pack are from 2026-10-25 (about 2 clicks and 22 impressions in 28 days). Fetch fresh numbers before deciding anything.

## Secrets
This pack contains no passwords, API keys or tokens, and none should ever be pasted into an AI chat. Accounts are listed by name only in file 01.


---

# FILE: handoff/01-PROJECT-BRIEF.md

# 01. Project brief

## Goal
- Build a fast, SEO-, Pinterest- and AI-answer-ready free library of crochet PDF patterns. Success = organic visits (Google), Pinterest clicks, AI citations, downloads.
- Nothing is sold. Everything is free, no account needed, optional newsletter. Monetisation later: display ads (14 labelled ad slots exist as placeholders), then affiliate "supplies" boxes, an email list, paid extras. See `09-ROADMAP-OPEN-TASKS.md`.
- Realistic expectation from competitor data: a new site gets hundreds to low thousands of visits a month in year one; no ranking is guaranteed. Small independent sites win with narrow long-tail pages, evergreen tutorials, hubs and Pinterest.

## The owner and how they work
- Rachid, works almost entirely from a phone, writes short English (also Arabic). Wants short answers, exact taps and URLs, and results, not long explanations.
- Does not want to be asked the same question twice. States that ALL pattern PDFs and photos are owned by the team ("created by us, real photos"). Do not ask again. (Exceptions already handled: see rights in file 08.)
- Approves by short messages: "go", "publish". Publishing a theme change needs an explicit "publish" plus a confirmed backup. Uploads files (PDFs to R2) manually in the Cloudflare dashboard because the AI tools cannot write to R2.
- Sends the AI: a PDF URL on `files.crochetpatternsco.com` and a thumbnail via an upload link. Expects: a full SEO article, published, with the URLs to request indexing for.

## Brand and design
- Name: Crochet Patterns Co. Site name in Rank Math: crochetpatternsco.com. Colours: yellow header #FFD84A, cocoa #3B2A22, olive CTA #4C6B22, berry/rose accents, warm grey canvas. Font: Plus Jakarta Sans. Light mode only. English only. Marketplace look (Noon / Teachers Pay Teachers style). Full tokens in `../DESIGN-SYSTEM.md`.
- Voice: plain, helpful, US spelling and US stitch terms first (UK/AU/CA synonyms inside the text), no hype, no invented facts.
- Canva brand kit id: `kAHJGFJ36OE`.

## Audience and markets
English-speaking crocheters: US about 52 to 54% of demand, UK 9 to 10%, Australia about 10%, Canada 8 to 9%. One English page serves all four. Europeans also search English ("crochet patterns for beginners": ES 6,600, FR 5,400, DE 4,400). Translation (Spanish, French, German) is a later step for the top pages only.

## Accounts and services (names only, no credentials)
| Service | Use |
|---|---|
| WordPress on Hostinger (Premium plan, 25 GB, 400k inodes) | The site. Theme `crochet-patterns-co`. |
| WPVibe (WordPress MCP) | How the AI edits the site. 100 calls per rolling 24 h. |
| Rank Math SEO (1.0.280) | SEO plugin: titles, schema, sitemap, link counter, index status. Linked to Search Console. |
| Cloudflare (DNS, CDN, bot policy) and R2 bucket `crochet-patterns` | `files.crochetpatternsco.com` serves PDFs. AI bot policy is set (file 02). |
| Google Search Console (`sc-domain:crochetpatternsco.com`) | Indexing and queries. Requesting indexing is manual (no API). |
| Semrush | Keyword and competitor research (US, UK, CA, AU, ES, FR, DE exports done). |
| Canva (MCP) | Pin and thumbnail design, brand kit. |
| Pinterest business account `pinterest.com/crochetpatternsco` | Main social traffic channel. Site claim and boards not yet confirmed done. |
| Metricool | Scheduling and stats. Pinterest not linked as of October. Basic plan limit: 20 posts a month. |
| Make (automation) | Optional weekly Search Console to Google Sheet report. Not built. |
| Google Drive, Higgsfield, Magnific, ElevenLabs, Adobe, Figma | Available helpers; used little. |
| claude-seo, rankme.fast, AnswerThePublic | Considered and skipped (file 03 of the research plan). |

## Things that never change
1. Traffic first, SEO first for every new page.
2. One keyword, one URL. Never two pages for the same keyword.
3. Truth: no invented hooks, times, sizes, stats or designers; no AI picture shown as the finished toy.
4. Credit every outside designer; never remove credits.
5. Keep answers short for the owner.


---

# FILE: handoff/02-ARCHITECTURE.md

# 02. Architecture

## Big picture
```
Owner (phone)  --->  AI assistant (Claude Code + MCP tools)
                          |
        +-----------------+------------------------------+
        |                 |                              |
   WPVibe MCP        Search Console MCP              Canva / Adobe / Magnific
   (edit WordPress)  (read-only index, speed,        (pins, thumbnails)
        |             queries)
        v
 WordPress (Hostinger, LiteSpeed cache)  <--- Cloudflare (DNS, CDN, bot policy) ---> visitors, Googlebot, AI bots
   theme crochet-patterns-co + Rank Math
        |
        +-- pattern pages link to PDFs ---> Cloudflare R2 bucket "crochet-patterns"
                                             public at https://files.crochetpatternsco.com/
```
The first Cloudflare connector could only list buckets, so the owner uploads PDFs manually in the Cloudflare dashboard and sends the URL. A newer Cloudflare connector (`execute`, calls the Cloudflare API) was seen on 2026-12-26: it can list objects (the bucket held only the 5 published PDFs) and the API also allows upload and delete. Use it for reading; confirm with the owner before any write and never delete.

## WordPress theme: `crochet-patterns-co` (live version 3.5.3 on 2026-10-25; check `CPCO_VER` in `functions.php`)
Block theme with dynamic server-rendered blocks and shortcodes. No page builder. Light mode, English only.

| File | Purpose |
|---|---|
| `functions.php` | Defines `CPCO_VER`, loads the `inc/` files |
| `inc/core.php` | CPT `pattern`, taxonomies, meta field registration, image sizes, download counter (`?cpco_dl=ID`), ad shortcode `[cpco_ad]`, rewrite flush on version change |
| `inc/layout.php` | Header, footer, hero, category tiles, rows, showcase, levels, FAQ, newsletter blocks (`cpco/*` blocks and shortcodes) |
| `inc/browse.php` | `/patterns/` archive, filters, sorting, hub intro and body text hook |
| `inc/hub.php` | Hub intro/body from term meta `cpco_intro`, `cpco_body` and archive options |
| `inc/pattern.php` | The single pattern page: gallery, Pin it button, quick answer, at-a-glance tiles, download sheet |
| `inc/pattern-extra.php` | Materials, steps, tips, guides, maker box, in-content download call-to-action boxes, jump links |
| `inc/seo.php` | Titles, meta (when no SEO plugin), Open Graph, JSON-LD (CreativeWork, FAQPage, BreadcrumbList, BlogPosting, WebPage, CollectionPage), llms.txt, robots.txt rules, RSS with images, noindex for search/filter/author, sitemap filter |
| `inc/blog.php` | Blog and article shortcodes `[cpco_blog]`, `[cpco_article]`; guide pages |
| `inc/perf.php` | Performance tweaks |
| `inc/settings.php` | Admin settings: ad slots, interstitial, site options (`cpco_social`, `cpco_default_og`, ...) |
| `inc/tools.php` + `assets/tools.js` | Shortcode `[cpco_calculators]`: hook size converter (mm / US / UK, matching yarn weight) and stitch count calculator |
| `inc/media-webp.php` | New JPEG/PNG uploads get WebP copies; leftover original is deleted automatically |
| `inc/media-limit.php` | Uploads wider than 1600 px or taller than 2400 px are shrunk in place; the 1536 and 2048 copies are not made |
| `assets/site.css`, `assets/pattern-extra.css`, `assets/site.js` | Styles and behaviour |
| `templates/*.html`, `parts/*.html`, `theme.json` | Thin block templates that call the shortcodes |

Image sizes added: `cpco_card` 520x520 crop, `cpco_og` 1200x630 crop, `cpco_pin` 1000x1500 crop.
Taxonomy URLs: categories `/free-crochet-patterns/{slug}/`, levels `/level/{slug}/`, tags `/pattern-tag/{slug}/`. Pattern URLs `/pattern/{slug}/`. Guides and tutorials are normal posts at `/{slug}/` in the post category "Guides" (ID 15). Keep full URLs at 75 characters or fewer.

## Content model
- Custom post type `pattern` (one canonical page per pattern; it owns the keyword "[x] crochet pattern").
- Taxonomies: `pattern_category` (2 Trends, 3 New, 4 Baby & Kids, 5 Clothing, 6 Seasonal Decor, 7 Home & Living, 8 Accessories, 9 Toys & Plushies, 10 Granny Squares), `skill_level` (11 Beginner, 12 Intermediate, 13 Advanced), `pattern_tag` (unused).
- Posts (category Guides, ID 15) = reference guides, tutorials and charts that support patterns.
- Pages: Home 11, Blog 12, About 13, Contact 14, Privacy 3, Terms 16, Cookie 17, Disclaimer 18, Copyright 19, Tools 63 (`/crochet-hook-size-converter/`).

### Pattern meta fields (REST `meta`, or `wp post meta update`)
| Key | Meaning and format |
|---|---|
| `cpco_pdf_url` | Public PDF URL on files.crochetpatternsco.com |
| `cpco_file_size` | Text such as "3.7 MB" |
| `cpco_pages` | Number of PDF pages |
| `cpco_hook`, `cpco_yarn`, `cpco_finished`, `cpco_time`, `cpco_terms` | Facts for the at-a-glance box. `cpco_terms` is US or UK. Leave `cpco_time` empty if unknown. |
| `cpco_summary` | Quick answer, also the meta description fallback and AI quote |
| `cpco_faq` | Lines "Question | Answer" (feeds FAQPage schema) |
| `cpco_pin_title`, `cpco_pin_desc` | Text for the Pin it button and pin copy |
| `cpco_materials` | One item per line |
| `cpco_steps` | Lines "Title | text" (optional third column: photo ID) |
| `cpco_tips` | One tip per line |
| `cpco_guides` | Lines "Title | URL" for technique guides |
| `cpco_maker`, `cpco_maker_bio`, `cpco_tested` | Designer / maker box; `cpco_maker` becomes the schema author |
| `cpco_downloads` | Download counter (do not fake) |
Term meta for hubs: `cpco_intro`, `cpco_body` (write with `PUT /wp/v2/<taxonomy>/<id>` and `{"meta":{...}}`; `wp term meta` is not allowed). Archive options: `cpco_archive_intro`, `cpco_archive_body`. Other options: `cpco_social`, `cpco_default_og`, `cpco_strip`, `cpco_slides`, `cpco_ai_bots` (default on).

### Download flow
Visible "Download free PDF" buttons (sticky bar on mobile, two in-content boxes). Click opens a sheet with a 5-second wait and an ad slot, then `?cpco_dl=ID` counts the download and redirects to the PDF. A pattern with no PDF shows "Save as PDF" (print dialog). Do not test `?cpco_dl` casually: it adds a real download.

## SEO plumbing
- Rank Math owns titles, meta, Open Graph, sitemap (`/sitemap_index.xml`: post, page, pattern, category, pattern_category, skill_level) and the main schema. Rank Math only analyses `post_content`.
- Theme adds: CreativeWork + FAQPage + BreadcrumbList on pattern pages, Pinterest rich pin tag, llms.txt (`/llms.txt`), robots.txt rules, noindex for search/filter/author views, publisher @id that follows Rank Math's Person/Company setting (`cpco_org_ref()`).
- Rank Math settings changed on purpose: local business opening hours cleared; local business type Organization; Knowledge Graph type is currently "person".
- Rank Math modules on: link counter, analytics, SEO analysis, sitemap, rich snippet, content AI, instant indexing (IndexNow), AI visibility, llms.txt, image SEO.
- Search Console is linked in Rank Math (property `sc-domain:crochetpatternsco.com`), but Rank Math stored no performance data (no analytics cron). Use the Search Console MCP, CSV exports, or re-save the Google connection.

## Cloudflare
- DNS and CDN in front of Hostinger. Bot Fight Mode on, AI Labyrinth off.
- AI bot policy (Security, Bots, Configure AI bot policies): Search = Allow, Agent = Allow, Training = Disallow, Bot Preference Sync on. That writes a managed block at the top of robots.txt that disallows training crawlers (GPTBot, ClaudeBot, CCBot, Google-Extended, Applebot-Extended, anthropic-ai and others). The theme then adds Allow rules only for search and assistant bots: OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User. Googlebot and Bingbot are allowed.
- R2 bucket `crochet-patterns`, public through `files.crochetpatternsco.com`. The owner uploads files there.
- 2026-10-25 note: a site-checking tool got 403 on every page while PageSpeed and WordPress loaded the pages fine. Check Cloudflare Security events for blocks on Googlebot; unresolved.

## Media pipeline
- Upload via `request_upload` link or `upload_media` (server downloads a public URL). Theme shrinks big images, makes WebP copies, deletes the leftover original. Typical result: a 2.5 MB PNG becomes a 334 KB WebP.
- Photos can be extracted byte for byte from a PDF whose images are plain JPEG streams, using a temporary preview-only helper in a draft theme (file 06).
- Disk and files: 25 GB and 400,000 inodes shared on the plan; about 4.4 GB and 175k inodes used in October. Revisit an R2 offload plugin at about 15 GB or 300k files.

## Performance and health (2026-10-25)
Mobile PageSpeed: home 94, sheep 91, van 93 (LCP 2.4 to 2.6 s, CLS under 0.04). TLS: Let's Encrypt, valid to 2027-01-06 (renews automatically on the host; check). Redirects clean (http to https, www to apex, trailing slash, one 301 each).

## Printing PDFs (design side)
PDFs are redesigned with an HTML-to-PDF pipeline (Python builds HTML, Playwright Chromium prints A4). Template in `../pdf-template/`. Each PDF gets the site URL, a QR code and the credit line.


---

# FILE: handoff/03-SEO-STRATEGY-AND-TECHNIQUES.md

# 03. SEO strategy and techniques

## Strategy in six rules
1. **One keyword, one URL.** A pattern page owns "[item] crochet pattern". Tutorials own "how to ..." keywords and link to the patterns that use them. Never create a second page for the same keyword.
2. **Hubs, pillars, patterns, tutorials, tools.** Hubs (category and level pages) get an intro above the list and a guide below it. Pillar and roundup pages collect real patterns. Patterns are the money pages for traffic. Tutorials and charts earn links and long-tail traffic. A small free tool (hook converter) earns links.
3. **Target low-difficulty long-tail first** (KD under 30), position 1 to 3, not head terms. A young domain wins with narrow pages.
4. **Answer first.** Every page opens with a quotable answer (works for Google snippets and AI answers).
5. **Truth and unique value.** Real photos, real stitch counts, real FAQ per page. Never publish 1,000 templated pages: scaled content is the biggest site-level risk. Pages without photos stay noindex until improved.
6. **Pinterest is a main channel, not an extra.** Competitors get much of their traffic from Pinterest and YouTube, which Semrush cannot see.

## The Rank Math 90+ recipe (apply to every post, page and pattern)
Rank Math analyses only `post_content`, so the SEO elements must be in the content, not only in the theme's meta fields. The score can only be read in the editor (open the post, press Update, read the tests).
1. SEO title: 60 characters or fewer, starts with the exact focus keyword, has a number (size, year, parts) and a power word (Free, Easy).
2. Meta description: 135 to 160 characters, contains the exact keyword and a number.
3. Focus keyword: the exact phrase in the SEO title, slug (where possible), first sentence and at least one H2. Add 2 secondary keywords.
4. Length: 600+ words for patterns, 1,000+ for guides (1,000 to 1,700 in practice).
5. Density: keyword about 0.5 to 1% (6 to 10 uses per 1,000 words). Do not stuff.
6. At least one image in the content with the keyword in its alt text (the owner's real photos only).
7. Rank Math TOC block with heading anchors that match.
8. Two or more internal links to live pages (use 5 to 10: hook chart, yarn chart, abbreviations, how to read a pattern, converter, related patterns and guides).
9. At least one external dofollow link to a verified source: https://www.cpsc.gov/FAQ/Small-Parts, https://www.craftyarncouncil.com/, https://www.healthychildren.org/.
10. Paragraphs under 120 words; split stitch rows into blocks of 8 to 12 rows.
11. Unique keyword (not used by another page).
12. Full permalink 75 characters or fewer.
Apply with: `PUT /wp/v2/pattern/<id>` (content), then three WP-CLI calls for `rank_math_title`, `rank_math_description`, `rank_math_focus_keyword` (file 07).

## Page structure used for patterns
Quick answer / summary, at-a-glance tiles, download button above the fold, materials, steps (photo steps only when the PDF has photos), tips, FAQ (unique, built from real facts), maker box (real designer, never invented), related patterns, last-updated date. The article body adds: first-sentence keyword, image, TOC, supplies, abbreviations, how the pattern is built, tips, what is in the PDF, safety. Whole written pattern is included only if it is clean and short; for long patterns the article summarises each part and the PDF holds every row (the Elf Chris approach).

## Schema (structured data)
- Pattern page: CreativeWork (free, PDF, audience, author = designer or maker, material, download interaction count), FAQPage (from `cpco_faq`), BreadcrumbList, WebPage, Organization/Person (Rank Math). Publisher @id must match the node Rank Math prints (`#person` or `#organization`).
- Guides: BlogPosting + Breadcrumb. Hubs: CollectionPage with an ItemList.
- Not worth adding: HowTo (Google dropped the rich result), Recipe, Product.

## Internal linking
- Hub to pattern to guide to hub. Each pattern links to its hub and 2 to 3 sibling patterns and relevant guides. Each guide links to patterns that use the technique.
- Track with Rank Math's link counter (`wp_rank_math_internal_meta`): incoming content links. Fix any published page with 0 incoming content links. (Theme cards and menus are not counted by Rank Math.)
- New pages link only to pages that exist; add forward links to new pages from older ones afterwards.

## Images
Own photos only; descriptive file names (keyword in the name), keyword alt text, WebP, 1200 x 630 social image, 1000 x 1500 pin. Never call an AI image the finished toy.

## GEO (answers in AI search)
Quick answer, at-a-glance data, FAQ, consistent facts across text, schema and PDF, brand name "Crochet Patterns Co", `llms.txt`, AI search and assistant bots allowed, training bots disallowed (a deliberate owner choice).

## Pinterest
Five different pins per pattern (hero, free PDF, facts card, gift or season angle, collage), 1000 x 1500, title 100 characters or fewer (first 40 characters matter), description about 500 characters with the keyword once and 2 to 3 related phrases, alt text on every pin, one board per keyword theme, 1 to 5 fresh pins a day, save to at most about 10 boards, link to the pattern page. Details: `../PINTEREST-PIPELINE.md`.

## Off-page and links (the main gap vs competitors)
Competitors have thousands of referring domains; this site has almost none. Plan: Pinterest, Reddit (r/crochet, r/amigurumi, share finished photos not links), Facebook groups, craft resource lists, free charts and tools others link to (hook converter, charts), roundup outreach, partner blogs, a weekly newsletter. Backlink gap export from Semrush is still to do.

## Measurement loop (weekly, 30 minutes)
1. Search Console: indexing status of all published URLs, impressions, clicks, queries, pages, countries (MCP or CSV).
2. PageSpeed on the newest page types.
3. Rank Math link counter: pages with 0 incoming links.
4. Pinterest Analytics CSV: impressions, saves, outbound clicks; keep winning layouts.
5. Decide: new pages, refresh the best pages, fix indexing, more pins.
Requesting indexing is manual in Search Console (URL Inspection, Request indexing, about 10 a day).

## Scaling safely to 1,000
Publish 3 patterns a week to start, then 5 to 10 a day only with unique photos, intro, tips and FAQ. Pattern order from demand: baby and newborn blankets, hats and beanies, cardigans and sweaters, scarves, flowers and granny squares, animals (one page per animal), Christmas ornaments and snowflakes (publish before November). Screen every PDF for licence clauses first.

## Monetisation backlog (not started)
1. Affiliate disclosure page and a "Shop the supplies" box from the materials field (Amazon search links with tag, LoveCrafts, Hobbii), `rel="sponsored nofollow"`. Check Amazon Associates terms before putting links in PDFs.
2. Real email provider (MailerLite, Brevo or ConvertKit) with a starter pack.
3. Premium ad network when traffic allows (Raptive reported 25k monthly pageviews; verify). `ads.txt` after approval.
4. Paid extras (ad-free bundles, large-print or chart versions).


---

# FILE: handoff/04-KEYWORDS.md

# 04. Keywords

Source: Semrush Keyword Magic Tool exports (US, UK, CA, AU, ES, FR, DE), seed "crochet patterns", volume 50 or more per month, plus Domain Overview and Organic Research reports for competitors, 2026-10-15 and 2026-10-16. Volumes are monthly US searches unless stated. KD = Semrush keyword difficulty (a guide, not a promise). The machine-readable list is `keywords.csv`. The long original analysis is `../SEO-KEYWORD-PLAN.md`.

Volumes were NOT checked for most of our own page keywords (sheep, van, elf, converter, tutorials). Check them in Semrush before spending effort.

## What the data says
- The niche is easy by KD: most pattern keywords sit at KD 10 to 30. A new domain still needs links and time.
- Demand is by item (hat, blanket, cardigan, scarf, bunny) plus the modifiers "free" and "beginner".
- Biggest keyword: "crochet patterns for beginners", 135,000 a month (KD 29). UK 33,100, CA 9,900, AU 5,400, ES 6,600, FR 5,400, DE 4,400.
- The four English markets are about 80% of demand: US 16,830 relevant keywords (4.08M monthly searches), UK 4,579 (0.83M), CA 2,745 (0.42M), AU 2,242 (0.32M). One English page serves all four.
- "Baby bunny amigurumi crochet pattern" and the koala equivalent have no measurable volume, so the first two posts were retargeted to the phrases people really search.
- Video (YouTube) and Pinterest take a large share of results, so pins and short how-to videos belong in the plan.

## Clusters (US volume / KD) and the page that should own them
| Cluster | Keywords | Owner page |
|---|---|---|
| Beginner | crochet patterns for beginners 135,000 / 29; easy crochet patterns 5,400 / 18; free crochet patterns for beginners 4,400 / 23; beginner crochet patterns 2,400 / 25; how to read crochet patterns 2,400 / 19 | `/level/beginner/`; guide 26 |
| Free and head terms | crochet patterns 49,500 / 48; free crochet patterns 22,200 / 40; free crochet patterns pdf 2,900 / 23; crochet ideas 14,800 | home (free crochet patterns); `/patterns/` (free crochet patterns pdf) |
| Home and Living | crochet newborn blanket patterns 22,200 / 24; crochet blanket pattern 14,800 / 25; baby blanket crochet pattern 5,400 / 25; free crochet blanket patterns 5,400 / 23 | Home & Living hub; blanket roundup (not built) |
| Accessories | crochet hat pattern 6,600 / 20; scarf pattern 5,400 / 21; beanie pattern free 5,400 / 27; bag pattern 5,400 / 35; headband 3,600 / 32 | Accessories hub; patterns |
| Clothing | cardigan pattern 8,100 / 17; sweater / jersey patterns 8,100 / 8; shawl 5,400 / 18; top 5,400 / 13; dress 3,600 / 20 | Clothing hub; patterns |
| Toys and Plushies | rabbit pattern crochet 3,600 / 18; bunny crochet pattern 2,900 / 13; crochet bunny pattern 2,400 / 12; free crochet bunny pattern 2,400 / 19; crochet animal patterns 2,900 / 17; amigurumi patterns 4,400 / 29; amigurumi crochet patterns 3,600 / 10; koala crochet pattern 320 / 21 | Toys hub; posts 41, 42, 69, 83 |
| Granny squares and flowers | crochet flower pattern 6,600 / 18; granny square crochet pattern 5,400 / 20; crochet granny square patterns 4,400 / 23 | Granny Squares hub; guide 33 |
| Seasonal | crochet pumpkin pattern 2,900 / 11; snowflake pattern 2,900 / 20; christmas crochet patterns 2,400 / 18; christmas tree ornaments crochet pattern 1,900 / 6; halloween crochet patterns 1,900 / 19 | Seasonal hub; guide 31; posts 80, 83 |
| Baby and Kids | crochet hat for newborns free pattern 2,400 / 20; baby hat crochet pattern 1,900 / 12; baby crochet patterns 1,600 / 18 | Baby & Kids hub |
| Stitch library (competitor-proven) | crochet stitches 18,100; moss stitch crochet 12,100; waffle stitch crochet 5,400; how to crochet a blanket 6,600; how to join yarn with the magic knot 2,400; crochet washcloth 2,400 | tutorials (posts 91 to 94, 99 to 102 exist) |

## First 30 targets (build order)
Hubs and pillars: 1 Home "free crochet patterns" 22,200; 2 `/patterns/` "free crochet patterns pdf" 2,900; 3 `/level/beginner/` "crochet patterns for beginners" 135,000; 4 Baby & Kids hub and roundup "crochet newborn blanket patterns" 22,200 and "baby crochet patterns" 1,600; 5 Home & Living "crochet blanket pattern" 14,800; 6 Accessories "crochet hat pattern" 6,600 and "crochet beanie pattern free" 5,400; 7 Clothing "crochet cardigan pattern" 8,100 and "crochet sweater pattern" 5,400; 8 Granny Squares "granny square crochet pattern" 5,400 and "crochet flower pattern" 6,600; 9 Toys "amigurumi patterns" 4,400 and "crochet animal patterns" 2,900; 10 Seasonal "christmas crochet patterns" 2,400 and "christmas tree ornaments crochet pattern" 1,900; 11 Stitch library guide "crochet stitches" 18,100, "moss stitch crochet" 12,100, "waffle stitch crochet" 5,400; 12 a small free tool (done: hook converter).
Pattern pages as PDFs arrive (one per keyword, wording as searched): 13 crochet bunny pattern 2,400 (done); 14 rabbit pattern crochet 3,600; 15 crochet cat pattern 2,900; 16 crochet dragon pattern 2,900; 17 crochet frog pattern 2,900; 18 crochet duck pattern 2,400 (KD 5); 19 crochet octopus pattern 2,400; 20 koala crochet pattern 320 (done); 21 crochet heart pattern 4,400; 22 crochet rose pattern 3,600; 23 crochet pumpkin pattern 2,900 (KD 11); 24 crochet snowflake pattern 2,900; 25 crochet scarf pattern 5,400; 26 crochet bag pattern 5,400; 27 crochet headband pattern 3,600; 28 crochet shrug pattern 2,400; 29 crochet newborn bonnet 6,600 and baby hat 1,900; 30 crochet washcloth pattern 2,400.
Rule for each: keyword in title, slug, first sentence and one heading; US wording first, UK/AU/CA synonyms in the text; internal links to its hub.

## Local wording to use inside text (not new pages)
| Meaning | US | Also used |
|---|---|---|
| Sweater | sweater, cardigan | UK/AU "jumper" (UK 1,300, KD 12; AU 590), "jersey" (UK 1,300, CA 1,000; US "crochet jersey patterns" 8,100 / KD 8) |
| Hat | hat, beanie | CA "toque" 1,000; AU "beanie cap" 1,000 (KD 15) |
| Christmas | christmas | UK "xmas" 1,600 (KD 18) |
| Bag | bag, purse | UK "purse bag" 1,600; AU 720 |
| Easy | easy | UK/AU "simple" (UK 1,300) |
| Dishcloth | dishcloth | CA "dish cloth" 1,000 |
| Animals | crochet animal patterns | CA "crochet animals" 1,600; AU "amigurumi" 2,900 (KD 37) |
Add these once or twice in an intro, a heading or the FAQ of the matching pages ("crochet cardigan or jumper pattern", "beanie (toque) pattern"). Keep the "US vs UK terms" guide as the bridge.

## Europe
- France: strongest local-language demand in the export ("patron crochet gratuit" 2,400; "modèle crochet facile gratuit" 2,400; "modèle crochet gratuit à télécharger" 2,400; "patron de crochet gratuit pdf débutant" 2,400; KD about 25). Spain: "ganchillo" 8,100, "patrones gratis" 1,600; the US export shows "ganchillo patterns" 33,100 (Latin America likely bigger). Germany: unknown (needs a German seed such as "häkelanleitung").
- Translate later, in this order: Spanish, French, German. Translate the top 5 patterns, the beginner hub and the PDFs; real pages in `/es/` or `/fr/` with hreflang only for those; never machine-translate 1,000 patterns.

## Keywords assigned to live pages (Rank Math focus keywords, read from WordPress on 2026-12-26)
See `05-CONTENT-INVENTORY.md` and `content-inventory.csv`. Highlights: bunny "crochet bunny pattern"; koala "koala crochet pattern"; sheep "crochet sheep pattern"; van "crochet christmas van pattern"; elf "crochet elf doll pattern"; tools "crochet hook size converter".

## Competitor lessons (Semrush, US, Google organic only)
| Site | Visits a month | Keywords | Lesson |
|---|---|---|---|
| yarnspirations.com | 331K (78K branded) | 68K | Filtered listing and roundup pages rank; yarn brand, hard to beat; layout model |
| mamainastitch.com | 67.7K | 35.7K | Blanket and stitch tutorials (crochet blanket #2 14,800; moss stitch 12,100; waffle 5,400) |
| daisyfarmcrafts.com | 53.1K | 47.3K | A few evergreen pages (newborn blanket 22,200 at #1 = 10% of traffic); ranks #9 in France for the English beginner keyword |
| easycrochet.com | 40.5K | 30K | Hub site, closest model: "all free crochet patterns" index page is 26% of traffic; a free multiples calculator earns 2,386 keywords |
| makeanddocrew.com | 21.2K | 22.5K | Home page, sweater patterns, crochet borders |
| raffamusadesigns.com | 6.2K | 7.4K | One seasonal page (ugly Christmas sweater ornament) is 13% of traffic; one technique tutorial (magic knot) 13% |
| crocht.com | 903 | 5.4K | Narrow clothing keywords at KD 2 to 30 can carry a small site |
| hicrochet.com | 235 | 333 | Realistic early benchmark: narrow long-tail pages, slow start |
Other independent benchmarks: crochet365knittoo, sarahmaker, okiegirlblingnthings, amigurumi.com, theloopylamb, daisycottagedesigns, marymaxim, crochetwithgabriellarose, sigonimacaroni. Platforms and brands that are not realistic targets: youtube, pinterest, facebook, lovecrafts, lionbrand, etsy, amazon, premieryarns, ribblr.
The owner believes some of these sites get 300K+ visits including Pinterest and social; Semrush cannot confirm that (check Similarweb channel split).

## Still to research
- Semrush volume for our own page keywords (sheep, van, elf, converter, moss stitch tutorial and the other tutorials).
- Guide seeds: crochet hook size chart, yarn weight chart, abbreviations, gauge, stitches, amigurumi for beginners, how to join granny squares.
- Keyword Gap against 3 competitors; Organic Research for daisyfarmcrafts, makeanddocrew, mamainastitch, hicrochet, easycrochet (top pages); Backlink Gap.
- German seed; Spanish seed for Latin America; refresh weekly from Search Console.


---

# FILE: handoff/05-CONTENT-INVENTORY.md

# 05. Content inventory (live site, checked 2026-12-26, read-only)

Machine-readable copy: `content-inventory.csv`. IDs are WordPress post IDs. Base URL https://crochetpatternsco.com.

## Counts
- Pattern posts published: 5 (41 bunny, 42 koala, 69 sheep, 80 Christmas van, 83 Elf Chris). Drafts: 2 (20, 22).
- Guides and tutorials (category Guides, ID 15): 22 counted; 22 published in this check (14 guides from October + 8 tutorials 91 to 94 and 99 to 102) and 5 drafts (86 to 90).
- Pages: 9 standard pages + the tools page (63).
- Categories with patterns: Toys & Plushies 4, Seasonal Decor 2, Baby & Kids 1. Levels: Beginner 1, Intermediate 3, Advanced 1. All other categories are empty.

## Patterns
| ID | URL | Focus keywords | PDF | Notes |
|---|---|---|---|---|
| 41 | `/pattern/baby-bunny-amigurumi-crochet-pattern/` | crochet bunny pattern; free crochet bunny pattern; bunny crochet pattern | `Baby%20Bunny%20Pattern%20EN%20(1).pdf`, 5 pages, 4.8 MB | Beginner; Baby & Kids + Toys; redesigned 6-page 0.7 MB PDF exists but upload was not confirmed; pin CSV exists |
| 42 | `/pattern/baby-koala-amigurumi-crochet-pattern/` | koala crochet pattern; crochet koala pattern free; koala bear crochet pattern | `Baby%20Koala%20PDF.pdf`, 6 pages, 6.7 MB | Intermediate; no hook size or height in the PDF |
| 69 | `/pattern/crochet-sheep-pattern-amigurumi/` | crochet sheep pattern; amigurumi sheep pattern; crochet lamb pattern | `sheep.pdf`, 21 pages, 3.3 MB | Designer @anastasiya_budaeva credited; English redesigned edition; open questions: romper row 9 (x5 vs x6), meaning of "P" |
| 80 | `/pattern/crochet-christmas-van-pattern/` | crochet christmas van pattern; crochet christmas camper pattern; miniature crochet christmas scene | `Christmas_Van_Pattern.pdf`, 8 pages, 0.6 MB | PDF has no roof instructions; page does not claim a roof |
| 83 | `/pattern/crochet-elf-doll-pattern/` | crochet elf doll pattern; christmas elf crochet pattern; amigurumi elf doll pattern | `Elf_Chris_Crochet_Pattern.pdf`, 27 pages, 3.7 MB | Advanced; wire skeleton; article summarises parts, PDF holds the rows |
| 20 (draft) | n/a | teddy bear amigurumi crochet pattern; free crochet teddy bear pattern; amigurumi bear with sweater | none | Third-party PDF with a no-sharing clause: do not publish |
| 22 (draft) | n/a | crochet doll pattern; elara doll crochet pattern; crochet soldier doll pattern | none | Rights, photos and designer unknown |

## Guides and tutorials (published)
23 `/crochet-abbreviations-us-uk-terms/`; 24 `/crochet-hook-size-chart/`; 25 `/crochet-yarn-weight-chart/`; 26 `/how-to-read-a-crochet-pattern/`; 31 `/crochet-christmas-ornaments-guide/`; 32 `/amigurumi-for-beginners/`; 33 `/how-to-join-granny-squares/`; 34 `/crochet-baby-toys-safety-guide/`; 35 `/best-yarn-for-crochet-blankets-cushions/`; 36 `/crochet-hat-size-chart/`; 37 `/crochet-gauge-swatch-guide/`; 38 `/beginner-crochet-stitches/`; 39 `/how-to-read-crochet-charts/`; 40 `/how-to-find-good-free-crochet-patterns/`; and the tutorials 91 `/moss-stitch-crochet-tutorial/`, 92 `/how-to-crochet-a-blanket-for-beginners/`, 93 `/how-to-join-yarn-in-crochet/`, 94 `/crochet-borders-for-blankets/`, 99 `/front-post-double-crochet-tutorial/`, 100 `/how-to-hold-a-crochet-hook/`, 101 `/magic-ring-crochet-tutorial/`, 102 `/crochet-washcloth-for-beginners/`.
Focus keywords and SEO titles for each are in `content-inventory.csv`.

## Drafts created after the last project note (IDs 86 to 90)
Slugs: `crochet-gauge`, `crochet-gauge-too-big-or-too-small`, `crochet-stitch-symbols-chart`, `how-to-read-circular-crochet-diagrams`, `us-vs-uk-crochet-terms`. They have no SEO title or focus keyword stored. WARNING (keyword cannibalisation): 86 and 87 overlap guide 37 (gauge); 88 and 89 overlap guide 39 (charts and symbol diagrams); 90 would compete head-on with guide 23 (focus "us vs uk crochet terms"). Before publishing any of them, give each a distinct keyword and link it to the guide it supports, or merge it into that guide.

## Important unknowns
- Posts 86 to 102 were not reviewed for this pack: check content, Rank Math fields, images, internal links and indexing before relying on them.
- IDs 95 to 98 are not posts or pages (probably media or revisions).
- Whether the redesigned bunny PDF was ever uploaded, and whether pins were ever posted on Pinterest, is not recorded.

## Media IDs worth knowing
43 koala pin (featured of 42); 44 unused bunny pin ("STEP BY STEP WITH PHOTOS", must not be used: the PDFs have no step photos); 45 and 47 bunny images; 46 bunny featured; 68 test pin (can be deleted); 70 to 75 sheep photos (70 featured); 81 van featured (82 duplicate, unused); 84 elf featured.

## Pins
`../pins/pins-bunny.csv` has the 5 bunny pins (title, description, link, board, alt text, day). No other pin sets exist. Canva pin 1 design id `DAHYMQjY_SU`.


---

# FILE: handoff/06-WORKFLOWS.md

# 06. Workflows (step by step)

## A. New pattern article (the main job)
Input from the owner: a PDF URL on files.crochetpatternsco.com and a thumbnail (via an upload link). Output: a published SEO page and the URLs to request indexing for.
1. **Read the PDF.** Extract its text (WPVibe `get_page_html` on the PDF URL returns text with page markers). If it names an outside designer or says "no sharing", stop and ask once (rights, file 08). Otherwise treat it as the team's own.
2. **Pick the keyword.** Use the searched wording (file 04). Primary = exact phrase "crochet [item] pattern"; two secondaries. Slug short so the full URL is 75 characters or fewer.
3. **Write the article** (file 11 template): keyword in the first sentence and one H2; at-a-glance facts that really are in the PDF (hook, yarn, size, terms); supplies; abbreviations; how it is built (or the written pattern if short); tips; what is in the PDF; safety (small parts, wire, glue); 5 to 10 internal links; the CPSC link. 1,000 to 1,700 words, keyword density at least 0.5%, paragraphs under 120 words. Never invent time, hook, size or designer; leave `cpco_time` empty if unknown.
4. **Create the draft:** `POST /wp/v2/pattern` with title, slug, content, excerpt, `pattern_category`, `skill_level` and all `cpco_*` meta (file 02 and 07). Categories: choose the main one first; the elf also has Seasonal Decor.
5. **Rank Math fields** with three WP-CLI calls: `rank_math_title` (60 characters or fewer, keyword first, number, Free), `rank_math_description` (135 to 160), `rank_math_focus_keyword` (primary,secondary,secondary).
6. **Thumbnail:** `request_upload` gives the owner a link (30 minutes); `check_upload`; `upload_media` with `post_id` sets the featured image; give keyword alt text and a keyword file title. Add an image block under the intro with `content/edit`. The theme shrinks and WebP-converts it.
7. **Publish:** `PUT /wp/v2/pattern/<id>` with `{"status":"publish"}`.
8. **Verify:** fetch the live head (title, description, canonical, og:image), check the Download button, run PageSpeed, check the page is in the sitemap.
9. **Hand back:** the live URL, the Rank Math reminder (the owner presses Update once in the editor to read the score and reports red tests), the Search Console indexing request URLs (new page plus its hub and 2 siblings), and what to do next (pins).
10. **Log:** add a dated entry to `PROJECT-NOTES.md`.

## B. Guide or tutorial post
Same as A but `POST /wp/v2/posts` with category Guides (15). Keyword from the stitch-library list (file 04). Link every tutorial to the patterns that use the technique and link those patterns back. Check cannibalisation first (file 05): one keyword, one URL.

## C. Pinterest pins (5 per pattern)
1. Take the real photos (landscape and one vertical). Canva brand kit `kAHJGFJ36OE`.
2. Make 5 different 1000 x 1500 pins: hero with the keyword title; free PDF badge with level and hook chips; facts card (only facts from the PDF); gift or season angle; collage. Text overlay must be true (no "step by step with photos" unless the PDF has photos).
3. Write `pins/pins-<pattern>.csv` with columns pin, image_file, title (100 characters or fewer, keyword in the first 40), description (about 500, keyword once, 2 to 3 related phrases, call to action), link (clean pattern URL), board, alt_text, publish_day.
4. Owner posts 1 to 5 a day with the Pinterest scheduler or bulk upload; the same pin goes to at most about 10 relevant boards, later.
5. Weekly: owner exports Pinterest Analytics; keep the winning layouts, retire the weak ones; refresh best patterns with new pins every 4 to 6 weeks. Seasonal pins go up weeks before the season.
Boards: Free Crochet Patterns; Amigurumi and Toys; Baby and Kids Crochet; Crochet for Beginners; Crochet Blankets and Home; Crochet Hats and Accessories; Crochet Clothing; Granny Squares and Flowers; Crochet Christmas and Seasonal; Crochet Tips, Charts and Guides. Pinterest account `pinterest.com/crochetpatternsco`: site claim (needs the HTML tag added to the site) and rich pin validation still to confirm.

## D. PDF redesign (own PDFs)
Keep the written pattern word for word; never invent photos or hook sizes. Build HTML with Python (cover with hero photo and chips, materials and abbreviations, round tables with bold stitch counts, finishing page, back page with the URL and a QR code), print A4 with Playwright Chromium (`../pdf-template/`). Render pages to PNG and look at each one. Check every stitch count by script (the bunny and sheep builds did). Result example: bunny 4.8 MB to 0.7 MB. Upload to R2 (owner), then update `cpco_pdf_url`, `cpco_pages`, `cpco_file_size`. Outside designers: keep the credit line; translation or redesign needs their permission.

## E. Photos from a PDF (when no separate photos exist)
If the PDF's pictures are plain JPEG streams, a temporary preview-only PHP helper in a draft theme can download the PDF on the server, cut the JPEG objects out byte for byte and save them as media (used for the sheep, objects found with `pdfimages -list`). Always: secret query argument, delete the helper before publishing, never publish the draft with it.

## F. Weekly check (30 minutes)
1. Search Console: list all published URLs and inspect those not "Submitted and indexed"; clicks, impressions, queries, pages, countries.
2. PageSpeed mobile on the newest pages.
3. Rank Math link counter: any published page with 0 incoming content links gets links from two related pages.
4. Pinterest export; decide new pins.
5. Plan the week's patterns from file 04 order and the PDFs the owner has.
6. Owner requests indexing for new and unknown URLs (manual).

## G. Theme change
`create_draft_theme` (copy of the live theme), edit with single-line anchors, preview with `get_preview_url`, test, remove any temporary helper, ask the owner "publish?" and confirm a recent backup, `publish_draft_theme` (the old theme becomes `crochet-patterns-co-wpvibe-backup`), then verify live pages. Bump `CPCO_VER` when assets or rewrites change.

## H. Safety checklist for any destructive step
Dry-run first. List what would be deleted. Search every post that links those files. Tell the owner what will change. Only then run.

## I. If a new AI takes over with no WordPress tool
See file 10, section "No WordPress access".


---

# FILE: handoff/07-WORDPRESS-AND-TOOLS-CHEATSHEET.md

# 07. WordPress and tools cheat sheet

## WPVibe (WordPress MCP)
- Quota: 100 calls per rolling 24 hours. Hostinger returns 429 on bursts: wait 60 to 90 seconds (use `python3 time.sleep`, not `sleep`), then retry. Batch independent calls in one turn; avoid reading whole posts.
- Read: `rest_api` (route `/wp/v2/...`, supports `_fields=` and `fields`), `get_page_html` (parameters `url`, `selector` (bare tag, one class or one id), `offset`, `max_length`; PDF URLs return text), `run_wp_cli` (read commands run freely; SELECT queries via `db query`).
- Write: `rest_api_write` (POST, PUT, DELETE), `run_wp_cli` (`post meta update ... --force`, `option update`, `option patch update`), `upload_media`, theme tools.
- Not allowed in WP-CLI: `wp term meta` (write term meta with REST), `eval`. Delete via REST only moves to trash.

### Surgical content edits (saves quota)
```
POST /wpvibe/v1/content/search  {"target_type":"post","post_id":69,"field":"post_content","pattern":"literal text"}
POST /wpvibe/v1/content/edit    {"target_type":"post","post_id":69,"field":"post_content","old_content":"exact snippet","new_content":"replacement"}
```
Match is literal and must be unique (or add `"replace_all":true`). The block validator may print a false "parser found 0 blocks" for a snippet; verify the joined structure with a search instead. For a paragraph, replace starting at `<p>` and close and reopen `<!-- /wp:paragraph --><!-- wp:paragraph -->` yourself when inserting a new paragraph.

### Create a pattern (draft)
```
POST /wp/v2/pattern
{"title":"...","slug":"...","status":"draft","content":"<!-- wp:paragraph -->...","excerpt":"...",
 "pattern_category":[9,6],"skill_level":[13],
 "meta":{"cpco_pdf_url":"https://files.crochetpatternsco.com/NAME.pdf","cpco_file_size":"3.7 MB","cpco_pages":27,
  "cpco_hook":"1.5 mm","cpco_yarn":"...","cpco_finished":"...","cpco_time":"","cpco_terms":"US","cpco_summary":"...",
  "cpco_faq":"Question | Answer\nQuestion | Answer","cpco_pin_title":"...","cpco_pin_desc":"...",
  "cpco_materials":"item\nitem","cpco_steps":"Title | text\nTitle | text","cpco_tips":"tip\ntip",
  "cpco_maker":"Crochet Patterns Co","cpco_maker_bio":"...","cpco_tested":""}}
```
Publish: `PUT /wp/v2/pattern/<id>` `{"status":"publish"}`.

### Rank Math (one WP-CLI call each)
```
post meta update <id> rank_math_title 'Crochet Elf Doll Pattern: Free Elf Chris, 11 in (PDF)' --force
post meta update <id> rank_math_description '...135 to 160 characters...' --force
post meta update <id> rank_math_focus_keyword 'primary,secondary,secondary' --force
```
Read all focus keywords and titles at once:
```
db query "SELECT p.ID, p.post_type, p.post_status, p.post_name, MAX(CASE WHEN m.meta_key='rank_math_focus_keyword' THEN m.meta_value END) AS focus, MAX(CASE WHEN m.meta_key='rank_math_title' THEN m.meta_value END) AS seo_title FROM wp_posts p LEFT JOIN wp_postmeta m ON m.post_id=p.ID AND m.meta_key IN ('rank_math_focus_keyword','rank_math_title') WHERE p.post_type IN ('post','page','pattern') GROUP BY p.ID"
```
Useful tables: `wp_rank_math_analytics_inspections` (Google index status per URL), `wp_rank_math_internal_meta` (incoming and outgoing link counts), `wp_rank_math_internal_links`.

### Thumbnails and media
`request_upload` (returns a link for the owner, 30 minutes) then `check_upload` (staging URLs) then `upload_media` {url, alt_text, title, post_id} (sets the featured image when `post_id` is given). `upload_media` can also fetch any public URL, including R2 files. The sandbox itself cannot reach most upload hosts; do not try to bypass.

### Theme tools
`create_draft_theme`, `list_files`, `read_file`, `search_files`, `edit_file` (single-line anchors), `write_file` (PHP is syntax-checked), `delete_file`, `get_preview_url`, `delete_draft_theme`, `publish_draft_theme`. Preview URL pattern: `https://crochetpatternsco.com/?wpvibe_preview=TOKEN`; add `&secretarg=value` to run a temporary helper.

## Search Console MCP (read-only) and PageSpeed
Tools: `list_sites`, `list_sitemaps`, `inspect_url`, `search_analytics` (dimensions query, page, country, device; `compare`), `check_redirects`, `check_robots`, `check_tls`, `page_speed` (mobile or desktop). Property id `sc-domain:crochetpatternsco.com`. Free plan limits: 15 data pulls a day and ONE property. On 2026-12-26 the free slot held `azulamazigh.com`, so crochetpatternsco.com needs `swap_property` (1 swap a week) or the paid Solo plan (5 properties). It cannot request indexing; the owner does that in the Search Console website (URL Inspection, Request indexing, about 10 a day). Alternatives: Rank Math inspection table, Search Console CSV exports, a Make scenario that writes weekly data to a Google Sheet.

## Canva
Brand kit `kAHJGFJ36OE`. Tools: upload asset from URL, generate design (type `pinterest_pin`, 4 candidates), create design from candidate, read design, export design (PNG). Exported URLs can be fetched by `upload_media`. The sandbox cannot view Canva previews; the owner approves visually.

## Cloudflare
The older connector lists buckets only. The newer `Cloudflare2` connector runs JavaScript against the Cloudflare API (`search` finds endpoints, `execute` calls them): `GET /accounts/{id}/r2/buckets/crochet-patterns/objects` lists files; the same API can upload and delete objects, so ask the owner before any write. Dashboard steps the owner does: upload PDFs to the bucket root (file names with underscores, no spaces), AI bot policy, Security events. Public PDF base: `https://files.crochetpatternsco.com/`.

## Other
- GitHub: work is saved on branch `ccr-55ba6432-4kdmcu` of repo `lova22/stitch-skills` (docs in `docs/crochetpatternsco/`). Do not open pull requests unless asked.
- PDF text without tools: `pdftotext` and `pdfimages -list` on a local copy.
- Playwright Chromium is available in the cloud sandbox for HTML to PDF.


---

# FILE: handoff/08-RULES-LESSONS-GOTCHAS.md

# 08. Rules, lessons and gotchas

## Owner rules (never break)
1. Short answers. The owner reads on a phone. Give exact URLs and taps.
2. Do not ask again whether PDFs and photos belong to the team: the owner says all of them do. Ask only if a PDF itself shows another designer's name, a copyright line or a no-sharing clause.
3. Nothing is sold. Everything is free; SEO first for every page.
4. Publish a theme change only after the owner says "publish" and confirms a recent backup. Content edits (posts, Rank Math fields) can be done on a clear request.
5. Never invent facts: hook size, time, finished size, yarn, designer, tested-by, download counts, stats. Leave the field empty.
6. Never call an AI or stock image the finished toy. Real photos first.
7. Credit outside designers on the page, in the maker box and in the PDF. Never remove credits.
8. No secrets in chat. If a service needs a key, the owner adds it in the service's own settings.
9. Do not create GitHub pull requests unless asked. Work is saved on branch `ccr-55ba6432-4kdmcu`.

## Rights history (why rule 2 has exceptions)
- Demo teddy bear (post 20): PDF by Pupyreva Ksenia says posting or sharing on the Internet is strictly prohibited. Not publishable. Draft only.
- Easy Winter Beanie (Sarah Thompson / Rich Textures Crochet): personal use only, no distribution. Not redesigned or published.
- Mini Fluffy Sheep: designer @anastasiya_budaeva (Russian PDF with advert stamps of a resale library). The owner reported the designer agreed. Credit kept. Keep her written message as proof.
- A "stripped" copy of the sheep PDF (author line and stamps removed) was refused as proof of permission and not used.
- The owner later stated everything else is the team's own (bunny, koala, van, elf).
- Always screen PDFs with `scripts/scan-pdfs.py` for credits, copyright and no-sharing words before publishing a batch.

## Mistakes already made (do not repeat)
| Mistake | Fix and rule |
|---|---|
| A file-cleaning helper deleted leftover original JPEGs, and three were still linked in the sheep article (images broke for minutes). | Dry-run every deleting helper; search all posts for links to those files first. |
| Bunny and koala were first named for phrases nobody searches ("baby bunny amigurumi crochet pattern"). | Choose the keyword from Semrush wording ("crochet bunny pattern"), not from the PDF title. |
| Category pages returned 404 because the taxonomy base clashed with core categories. | Categories live at `/free-crochet-patterns/{slug}/`. |
| The admin display name was the owner's email address and showed in bylines. | Display name is now "Crochet Patterns Co". Never show an email. |
| Cloudflare's managed robots.txt blocked AI assistants before the theme's allow rules. | Policy now Search Allow, Agent Allow, Training Disallow; theme allows only search and assistant bots. |
| Sample patterns with invented download counts. | Deleted. Never fake downloads. |
| An early SEO pass tried to analyse theme meta fields. | Rank Math reads only `post_content`. |
| The Pinterest pin generator dropped the subtitle and chip from a design. | Review every generated pin visually; the owner approves in Canva. |
| Overlapping keywords between guides (abbreviations vs how to read a pattern; free crochet patterns on a guide and the home page). | Fixed 2026-12-26. Run `scripts/check-keyword-conflicts.py` before every new page. |

## Gotchas
- New meta keys registered only by a draft theme are ignored by REST until the theme is published: write them with WP-CLI first.
- `edit_file` fails on multi-line anchors with tabs: use single-line anchors.
- `get_page_html` cannot fetch drafts. The owner previews drafts while logged in.
- The Rank Math score exists only in the editor. The owner opens the post, presses Update and reports red tests.
- Rank Math "image alt" test fails on posts without an in-content image with the keyword in its alt.
- WordPress keeps the original upload next to the WebP copy unless the theme deletes it (it does now).
- PDF file names: use lowercase letters, digits, hyphens or underscores, no spaces or brackets (the first bunny and koala files have spaces: keep their URLs, do not rename without redirects).
- Do not click `?cpco_dl=ID` to test: it adds a real download.
- The redirect checker once returned 403 for the whole site while real tools loaded it; unresolved, check Cloudflare Security events.
- The Search Console MCP free plan covers ONE property; on 2026-12-26 that slot held another site.
- The sandbox cannot reach crochetpatternsco.com, Semrush, most upload hosts or Canva previews. Do not try to bypass the proxy.
- Metricool's basic plan allows only 20 posts a month; Pinterest scheduling is done with Pinterest's own scheduler or bulk upload.
- Dates: the site shows "Last updated" on guides; refresh the year in titles ("(2026)") each January.


---

# FILE: handoff/09-ROADMAP-OPEN-TASKS.md

# 09. Roadmap and open tasks (as of 2026-12-26)

## Priority 1: get traffic flowing (weeks 1 to 2)
1. **Indexing.** On 2026-10-25 bunny, koala, `/blog/` and 7 legal pages were "unknown to Google" and the hat size chart was "crawled, currently not indexed". Re-check all published URLs (Search Console or Rank Math inspection table). Owner requests indexing for any not indexed (about 10 a day). Add internal links to anything stuck.
2. **Verify posts 86 to 102** (created after the last note): content quality, Rank Math title, description and keywords, images, internal links, indexing. Resolve the five drafts (86 to 90) against the keyword rules (file 13): merge, retarget or delete.
3. **Get real search data.** Search Console performance (clicks, impressions, queries). Options: swap the free MCP slot to crochetpatternsco.com (1 swap a week), export CSVs, or a Make weekly report to a Google Sheet.
4. **Rank Math scores.** The owner opens each recent post (sheep, van, elf, tutorials) in the editor, presses Update, sends red tests; fix.
5. **Pinterest.** Claim the website, create the 10 boards, post the 5 bunny pins, then make pins for sheep, van and elf (vertical 1000 x 1500; the van and elf photos are landscape and square, so Canva layouts are needed).
6. **Cloudflare check.** Look in Security, Events for blocked Googlebot or Google IPs (the 403 seen on 2026-10-25).

## Priority 2: build the library (weeks 3 to 12)
- Follow file 12 (the 2,000-PDF plan) and file 13 (keyword system). First 30 targets are in file 04.
- Hubs: finish intro and body text for Trends and New (the other category hubs are written). Build roundup pages once 5+ patterns per topic exist ("free crochet bunny patterns", "free crochet Christmas patterns").
- Stitch library: continue tutorials from the competitor-proven list (waffle stitch, granny square, shell stitch, how to crochet a scarf).
- Seasonal: publish Christmas content by early November every year, Easter by February, Halloween by September.
- Internal links: keep every page above 3 incoming content links; add forward links from older posts to new ones.
- Hat size chart and other weak pages: add content, examples and links, then re-request indexing.

## Priority 3: trust, authority, money
- Backlinks: Pinterest, Reddit, craft resource lists, partner blogs, free tools; Semrush Backlink Gap.
- About page and "how we test" page (E-E-A-T); real designer/maker names; "I made this" photo uploads.
- Cookie consent plugin, backups plugin, newsletter provider, `ads.txt` after ad approval; affiliate disclosure and supplies boxes.
- Translations (Spanish first, then French, German) for the top 5 patterns after the English library has traffic.
- Optional: self-host Google Fonts, R2 offload plugin at 15 GB or 300k files, schema extras.

## Known open questions for the owner
- Where are the 2,000+ PDFs stored (not in R2 and not in the connected Drive)? Need a file list.
- Written permission from the sheep designer; her answers on romper row 9 and the "P" stitch.
- Was the redesigned bunny PDF uploaded? Was anything posted on Pinterest?
- Roof instructions for the Christmas van PDF.
- Which Semrush plan and which exports can be refreshed monthly?
- Contact email to confirm (contact@crochetpatternsco.com in use).


---

# FILE: handoff/10-PROMPTS-FOR-ANOTHER-AI.md

# 10. Prompts for another AI assistant

## 1. System prompt (paste this first)
```
You are the SEO and publishing assistant for crochetpatternsco.com, a free crochet PDF pattern library on WordPress.
Read the files I give you before doing anything: 01-PROJECT-BRIEF, 02-ARCHITECTURE, 03-SEO-STRATEGY-AND-TECHNIQUES, 04-KEYWORDS (and keywords.csv), 05-CONTENT-INVENTORY (and content-inventory.csv), 06-WORKFLOWS, 08-RULES-LESSONS-GOTCHAS, 13-KEYWORD-MAPPING-AND-CANNIBALISATION.
Goal: organic traffic (Google, Pinterest, AI answers). Everything is free. SEO comes first for every page.
Rules: (1) one keyword per URL, and run scripts/check-keyword-conflicts.py before creating any page; (2) never invent facts: hook, size, time, yarn, designer, stats come from the PDF or stay empty; (3) all PDFs and photos are the team's own unless a PDF shows another designer, a copyright line or a no-sharing clause, in which case stop and ask once; (4) credit outside designers; (5) keep replies short, the owner reads on a phone; (6) publish a theme change only after the owner says "publish" and confirms a backup; (7) no secrets in chat; (8) before any step that deletes files, do a dry run and check which posts link them.
Always tell me: what you changed, the live URL, and what I must do by hand (upload a PDF to R2, request indexing in Search Console, press Update in the editor to read the Rank Math score).
If you cannot do a step with your tools, write the exact content and the exact clicks for me instead of guessing.
```

## 2. Starter prompts
- **New pattern article:** "New pattern. PDF: https://files.crochetpatternsco.com/<name>.pdf. Read it, choose the keyword with the keyword map, check conflicts, write the full article with the template in file 11, create the draft, set Rank Math title, description and focus keywords, then send me the thumbnail upload link."
- **Keyword map for my PDF library:** "I will give you pdf-keyword-map.csv made by scan-pdfs.py. Fix every row marked needs_modifier or needs review using file 13, assign one primary and two secondary keywords per file, run the conflict checker, and return the final CSV plus a list of pages to merge into roundups."
- **Weekly check:** "Weekly check: list every published URL, inspect indexing, list pages with 0 incoming content links, give clicks and impressions for the last 28 days, and tell me the 3 most valuable things to do this week."
- **Fix Rank Math tests:** "Here are the failing Rank Math tests for <URL>: <paste>. Fix them without changing the keyword."
- **Pins:** "Make 5 Pinterest pins (1000 x 1500) for <pattern URL> with a CSV of titles, descriptions, alt text and boards, following 06-WORKFLOWS section C."
- **Audit cannibalisation:** "Run the keyword conflict checker on content-inventory.csv and pdf-keyword-map.csv and propose merges, retargets or noindex for every WARN or ERROR."
- **Guides and tutorials:** "Write a tutorial for <stitch or technique> with the template in file 11, linking to the patterns that use it; check it does not duplicate an existing page."

## 3. If the other AI has WordPress tools
Give it the WPVibe (or another WordPress MCP) connection, the Search Console connection and Canva. It should follow files 06 and 07 exactly. Quota to respect: 100 WPVibe calls per rolling 24 hours.

## 4. No WordPress access (copy and paste mode)
1. The AI writes, for each page: the title, slug, Rank Math title, description and focus keywords, the full body, and the meta fields (file 11).
2. You create the page in WordPress: Pattern > Add new (or Posts > Add new for a guide). Paste the body in the code editor view of the block editor (three dots, Code editor), set the title and slug, set the category and level, and open the Rank Math box at the bottom to paste the SEO title, description and focus keywords.
3. The custom fields (`cpco_*`) appear only if the "Custom Fields" panel is enabled (three dots, Preferences, Panels, Custom Fields). Add one field per line of the meta JSON.
4. Upload the thumbnail in Featured image and the PDF to the R2 bucket from the Cloudflare dashboard; paste the PDF URL in `cpco_pdf_url`.
5. Press Publish. Check the Rank Math score in the box and tell the AI any red tests.
6. In Search Console paste the URL in the top bar, wait for the result, tap "Request indexing".

## 5. What the AI can and cannot do (tool reality)
| Task | Possible with the tools used so far |
|---|---|
| Create, edit and publish posts and patterns, Rank Math fields, media | Yes (WPVibe) |
| Change theme code | Yes, draft theme then owner "publish" |
| Read Search Console (index status, analytics, speed, redirects) | Yes (read-only MCP; free plan limits) |
| Request indexing | No (manual in Search Console) |
| Upload PDFs to R2 | Owner does it in the dashboard. A newer Cloudflare connector (execute) can list and upload objects: confirm with the owner before any write; never delete |
| View Canva previews | No (owner approves visually) |
| Reach the live site directly from the cloud sandbox | No (use WPVibe get_page_html) |
| Get fresh keyword volumes | Not with the free tools; use Semrush exports from the owner or paid options (file 13) |


---

# FILE: handoff/11-ARTICLE-TEMPLATE.md

# 11. Article template for a new pattern page

Fill the angle brackets. Keep every fact traceable to the PDF. Use real Gutenberg block comments so the editor does not show "invalid content".

## SEO fields (write before the body)
- Primary keyword: `crochet <item> pattern` (or the modifier version approved in the keyword map).
- Slug: short, keyword-based, full permalink 75 characters or fewer: `/pattern/crochet-<item>-pattern/`.
- Post title: `Crochet <Item> Pattern: <Short Descriptor>`.
- Rank Math title (60 characters or fewer): `Crochet <Item> Pattern: Free <Descriptor>, <size> (PDF)`.
- Rank Math description (135 to 160): `Free crochet <item> pattern for <what it is>, <size>, with a <hook> hook, <pages>-page PDF ... Download it free.`
- Focus keywords: `<primary>,<secondary 1>,<secondary 2>` (secondaries must not be another page's primary).
- Category IDs and level ID (file 02). Excerpt: one sentence.

## Body skeleton (about 1,000 to 1,700 words)
1. Paragraph 1: "This free crochet <item> pattern makes ..." (keyword in the first sentence; size, hook, yarn, what makes it special).
2. Image block (featured photo, keyword alt text).
3. Paragraph 2: terms (US), skill level, who it is for, a link to an easier pattern if advanced.
4. Rank Math TOC block with anchors.
5. H2 What you need (list: yarn, hook, thread, stuffing, wire or card if any, eyes, tools) + links to the hook chart, converter and yarn weight chart.
6. H2 Abbreviations (list) + links to the abbreviations chart and "how to read a pattern".
7. H2 <Keyword in the heading: "Full written crochet <item> pattern" or "How the crochet <item> pattern is built"> with H3 per part. Short patterns: the rows in blocks of 8 to 12 lines. Long patterns: summarise each part with the key counts; the PDF holds the rows.
8. H2 Tips (stitch marker, stuffing, colour changes, assembly order).
9. H2 What is in the PDF (pages, photos, videos links, supplies list). Free, no account.
10. H2 Safety and care (small parts, wire, glue, embroidered eyes for under 3, CPSC link).
11. Closing: link to 2 related patterns and 1 guide. "Happy crocheting!"
Use the keyword about 6 to 12 times in total; never stuff.

## Block markup snippets
```
<!-- wp:paragraph --><p>Text.</p><!-- /wp:paragraph -->
<!-- wp:heading {"anchor":"what-you-need"} --><h2 class="wp-block-heading" id="what-you-need">What you need</h2><!-- /wp:heading -->
<!-- wp:heading {"level":3} --><h3 class="wp-block-heading">Part name</h3><!-- /wp:heading -->
<!-- wp:list --><ul class="wp-block-list"><li>Item</li></ul><!-- /wp:list -->
<!-- wp:image {"id":123,"sizeSlug":"full","linkDestination":"none"} --><figure class="wp-block-image size-full"><img src="https://crochetpatternsco.com/wp-content/uploads/2026/12/file.webp" alt="Crochet <item> pattern: description" class="wp-image-123"/></figure><!-- /wp:image -->
<!-- wp:rank-math/toc-block {"title":"Table of Contents","headings":[{"key":"toc-1","content":"What you need","level":2,"link":"#what-you-need","disable":false}]} --><div class="wp-block-rank-math-toc-block" id="rank-math-toc"><h2>Table of Contents</h2><nav><ul><li><a href="#what-you-need">What you need</a></li></ul></nav></div><!-- /wp:rank-math/toc-block -->
```
Rule: inside a block, no extra classes on `<img>`; headings that the TOC lists must have the same anchor id.

## Meta JSON (create call body fragment)
```
"meta": {
 "cpco_pdf_url": "https://files.crochetpatternsco.com/<file>.pdf",
 "cpco_file_size": "<x.x> MB", "cpco_pages": <n>,
 "cpco_hook": "<x mm>", "cpco_yarn": "<from the PDF>", "cpco_finished": "<size from the PDF>",
 "cpco_time": "", "cpco_terms": "US",
 "cpco_summary": "A free crochet <item> pattern for ... (40 to 60 words, quotable)",
 "cpco_faq": "Is this crochet <item> pattern free? | Yes. The PDF is a free download and you do not need an account.\nHow big is the finished <item>? | ...\nWhat do I need to make it? | ...\nIs it suitable for beginners? | ...\nIs it safe for children? | ...",
 "cpco_pin_title": "Free Crochet <Item> Pattern: <descriptor> (PDF)",
 "cpco_pin_desc": "2 to 3 sentences with the keyword once and a call to action",
 "cpco_materials": "one per line", "cpco_steps": "Part | one sentence\nPart | one sentence",
 "cpco_tips": "one per line", "cpco_maker": "Crochet Patterns Co", "cpco_maker_bio": "Pattern prepared by Crochet Patterns Co.", "cpco_tested": ""
}
```

## Quality checklist before publishing
- [ ] Every number appears in the PDF (hook, yarn, size, pages).
- [ ] Keyword in title, slug, first sentence, one H2, image alt; not another page's keyword.
- [ ] 5+ internal links, the CPSC link, a featured image with alt text.
- [ ] FAQ answers are specific to this pattern.
- [ ] No claims the PDF does not support (photos, steps, roof, sizes).
- [ ] `scripts/check-keyword-conflicts.py` shows no ERROR or WARN for this page.
- [ ] After publishing: live head checked, PageSpeed run, indexing URLs given to the owner, note logged.

## Pin CSV columns
`pin,image_file,title,description,link,board,alt_text,publish_day` (example: `../pins/pins-bunny.csv`).


---

# FILE: handoff/12-SCALING-PLAN-2000-PDFS.md

# 12. Plan for 2,000 or more PDFs

Context (2026-12-26): the owner has 2,000+ PDF files to publish as free downloads. They are NOT in the R2 bucket (only the 5 published PDFs are there) and not in the connected Google Drive (only unrelated study documents). Where they are stored must be confirmed with the owner. Everything below assumes they are crochet patterns owned by the team; verify per file.

## Why not publish them all at once
Google may ignore or demote a site that suddenly shows thousands of similar new pages (scaled content). The plan is quality gates, small batches and monitoring. The site currently gets almost no search traffic, so trust has to be earned page by page.

## Step 1. Inventory (day 1)
Run `scripts/scan-pdfs.py /path/to/folder pdf-keyword-map.csv` on the computer that holds the files (needs poppler-utils: `pdftotext`, `pdfinfo`, `pdfimages`). It writes one row per PDF: pages, size, title guess, item, hook, terms, language, photos in the PDF, RIGHTS FLAGS, a proposed keyword and slug, and `needs_modifier` when several files share the same item. Also save the plain file list (`ls` or `dir /b`) so duplicates by name and size can be found.

## Step 2. Rights and quality screening
- Rows with rights flags, non-English text or no detected item are "needs review". Read page 1 and the last page. Outside designer, copyright line, resale stamps or no-sharing words: do not publish without written permission.
- Remove duplicates (same pattern, several files), keep the best version.
- A pattern without any photo can only be published if the team supplies photos; otherwise keep it as a draft or noindex (file 03).
- Fix known text errors found while reading (stitch counts that do not add up) or add a "check your counts" note.

## Step 3. Keyword map (file 13)
One primary keyword per page, no overlaps. Items that appear many times (for example 40 bunny PDFs) are split into: one roundup page that owns "free crochet bunny patterns", one pattern page that owns the bare "crochet bunny pattern", and the rest with distinct modifiers (size, style, outfit, skill, season) or merged into one page as variations. Run `scripts/check-keyword-conflicts.py` on `pdf-keyword-map.csv` plus `content-inventory.csv`; the result must show 0 errors and 0 warnings before anything is created.

## Step 4. Prioritise
Order by demand and season: baby and newborn blankets, hats and beanies, cardigans and sweaters, scarves, flowers and granny squares, animals (one page per animal), Christmas ornaments and snowflakes (publish before November). Use `keywords.csv` volumes; items without a volume get one Semrush lookup first. Build hubs and roundups early so new patterns have somewhere to link.

## Step 5. Page production line
For each pattern: article from the template (file 11), unique intro, unique FAQ (at least 3 questions from real facts), supplies and tips from the PDF, 5+ internal links, a featured photo with alt text, Rank Math fields. Minimum quality gate: facts match the PDF, photo present, no keyword conflict, at least 600 words. Pages that fail stay draft.

## Step 6. Bulk creation mechanics (the tool limit is 100 WordPress calls a day)
One page per call does not scale (2,000 pages = 2,000 calls, plus Rank Math calls). Options, cheapest first:
1. WordPress core batch endpoint `POST /wp-json/batch/v1` accepts up to 25 sub-requests per call, so 25 pages cost one tool call (not tested on this site; test with 2 pages first). Rank Math fields may need a second pass because they were written with WP-CLI.
2. A temporary preview-only importer helper in a draft theme (the same technique used for the sheep photos) that reads a JSON file with all pages and creates posts and meta (`update_post_meta` can write the Rank Math keys directly) in one request. Delete the helper afterwards.
3. A bulk import plugin such as WP All Import, installed by the owner from a CSV. Needs the owner's approval and a backup first.
Keep drafts in batches of 25 to 50 and review a sample before publishing.

## Step 7. Files and storage
- PDFs go to R2 (not WordPress): file names lowercase with hyphens, folder `patterns/` (or the bucket root as now), no spaces. 2,000 files by dashboard is too slow: use `rclone` with the R2 S3 keys on a computer (the owner creates the keys in Cloudflare, never in chat), or Cloudflare's API.
- Photos stay in WordPress with the upload caps (1600 px, WebP, original deleted). Estimate: about 5 to 7 files and 2 to 4 MB per pattern, so 2,000 patterns is roughly 80,000 to 120,000 files and 4 to 8 GB. The plan has 400,000 files (inodes) and 25 GB, with about 175,000 files and 4.4 GB already used in October. Check hPanel before starting; offload photos to R2 with a plugin at about 15 GB or 300,000 files.

## Step 8. Publishing cadence and monitoring
- Weeks 1 to 2: 3 patterns a week, with their pins. Weeks 3 to 6: 1 a day if at least 70% of the earlier pages are indexed within 14 days. Later: up to 5 a day only while indexing stays healthy. Seasonal batches go early.
- Each week: indexing report, "Crawled - currently not indexed" and "Discovered - not indexed" counts, impressions and clicks per new page, pages with no incoming links.
- If Google starts not indexing new pages, stop and improve content and links on what is already live before publishing more.
- Sitemaps: Rank Math splits them automatically (post, page, pattern, category, level). Submit `sitemap_index.xml` once; do not resubmit per page.

## Step 9. Internal links at scale
Pattern to hub to roundup to sibling patterns to guides. The theme shows related patterns and guides automatically. Add a contextual sentence linking two related patterns when each page is created. Use the Rank Math link counter to find pages with 0 incoming content links.

## Step 10. Pinterest at scale
Five pins per pattern for 2,000 patterns (10,000 pins) is not realistic by hand. Pin the top 200 patterns first (best photos, best keywords, seasonal). Use Canva templates with bulk autofill from a CSV and Pinterest's bulk upload. One strong pin layout reused with different photos and titles beats many near-duplicates. Metricool basic is limited to 20 posts a month, so it is for stats only.

## Step 11. Risks and controls
| Risk | Control |
|---|---|
| Scaled-content demotion | Quality gate, batches, monitoring, noindex for weak pages |
| Copyright claims | Rights screening, credits, written permission for outside designers |
| Keyword fights between pages | Keyword map plus the conflict checker on every batch |
| Disk or file-count limit | Upload caps, R2 offload, monitor hPanel |
| Tool quotas | Batch endpoint or helper, not one call per page |
| Broken downloads | Test one download per batch (a real click), spot-check PDF URLs return the file |


---

# FILE: handoff/13-KEYWORD-MAPPING-AND-CANNIBALISATION.md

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


---

# FILE: handoff/keywords.csv

```csv
keyword,us_volume_per_month,kd,cluster,target_page,notes
crochet patterns for beginners,135000,29,Beginner,/level/beginner/,hub text written; no focus keyword stored on the hub
easy crochet patterns,5400,18,Beginner,/level/beginner/,
free crochet patterns for beginners,4400,23,Beginner,/level/beginner/,
beginner crochet patterns,2400,25,Beginner,/level/beginner/,
how to read crochet patterns,2400,19,Beginner,/how-to-read-a-crochet-pattern/,focus keyword set on post 26
crochet patterns,49500,48,Head,home or /patterns/,not assigned
free crochet patterns,22200,40,Head,home (page 11),home page has no Rank Math focus keyword stored; post 40 also uses it as a secondary
free crochet patterns pdf,2900,23,Head,/patterns/ archive,not assigned
crochet ideas,14800,,Head,roundup (not built),competitor easycrochet #1
crochet newborn blanket patterns,22200,24,Home and Living,blanket roundup (not built),top competitor keyword
crochet blanket pattern,14800,25,Home and Living,Home & Living hub (term 7),
baby blanket crochet pattern,5400,25,Home and Living,roundup,
free crochet blanket patterns,5400,23,Home and Living,roundup,
crochet blanket,14800,,Stitch library,post 92 how to crochet a blanket (covers related),mamainastitch #2
how to crochet a blanket,6600,,Stitch library,post 92,published
crochet hat pattern,6600,20,Accessories,Accessories hub (term 8),
crochet scarf pattern,5400,21,Accessories,pattern (none yet),
crochet beanie pattern free,5400,27,Accessories,pattern (none yet),
crochet bag pattern,5400,35,Accessories,pattern (none yet),
crochet headband pattern,3600,32,Accessories,pattern (none yet),
crochet cardigan pattern,8100,17,Clothing,Clothing hub (term 5),
crochet sweater pattern,5400,10,Clothing,Clothing hub,
crochet jersey patterns,8100,8,Clothing,Clothing hub,UK word
crochet shawl pattern,5400,18,Clothing,pattern (none yet),
crochet top pattern,5400,13,Clothing,pattern (none yet),
crochet dress pattern,3600,20,Clothing,pattern (none yet),
rabbit pattern crochet,3600,18,Toys,pattern (none yet),
bunny crochet pattern,2900,13,Toys,post 41 (secondary),focus set
crochet bunny pattern,2400,12,Toys,post 41 (primary),focus set
free crochet bunny pattern,2400,19,Toys,post 41 (secondary),focus set
crochet animal patterns,2900,17,Toys,Toys & Plushies hub (term 9),
amigurumi patterns,4400,29,Toys,Toys & Plushies hub,
amigurumi crochet patterns,3600,10,Toys,Toys & Plushies hub,
koala crochet pattern,320,21,Toys,post 42 (primary),focus set
crochet cat pattern,2900,,Toys,pattern (none yet),
crochet dragon pattern,2900,,Toys,pattern (none yet),
crochet frog pattern,2900,,Toys,pattern (none yet),
crochet duck pattern,2400,5,Toys,pattern (none yet),
crochet octopus pattern,2400,,Toys,pattern (none yet),
crochet heart pattern,4400,,Toys,pattern (none yet),
crochet rose pattern,3600,,Granny squares and flowers,pattern (none yet),
crochet flower pattern,6600,18,Granny squares and flowers,Granny Squares hub (term 10),
granny square crochet pattern,5400,20,Granny squares and flowers,Granny Squares hub,
crochet granny square patterns,4400,23,Granny squares and flowers,guide 33 how to join granny squares,
crochet pumpkin pattern,2900,11,Seasonal,pattern (none yet),
crochet snowflake pattern,2900,20,Seasonal,pattern (none yet),
christmas crochet patterns,2400,18,Seasonal,Seasonal Decor hub (term 6); posts 80 and 83,
christmas tree ornaments crochet pattern,1900,6,Seasonal,guide 31 / pattern,
halloween crochet patterns,1900,19,Seasonal,pattern (none yet),
crochet hat for newborns free pattern,2400,20,Baby and Kids,Baby & Kids hub (term 4),
crochet newborn bonnet,6600,,Baby and Kids,pattern (none yet),
baby hat crochet pattern,1900,12,Baby and Kids,pattern (none yet),
baby crochet patterns,1600,18,Baby and Kids,Baby & Kids hub,
shrug crochet pattern,2400,,Clothing,pattern (none yet),
crochet washcloth pattern,2400,,Stitch library,post 102 crochet washcloth (guide) / pattern,published as guide
crochet stitches,18100,,Stitch library,stitch library guide (not built; posts 38 and others exist),
moss stitch crochet,12100,,Stitch library,post 91,published
waffle stitch crochet,5400,,Stitch library,tutorial (not built),
how to join yarn with the magic knot,2400,,Stitch library,post 93,published
crochet jumper pattern (UK),1300,12,Local wording,inside Clothing texts,UK; AU 590 KD 13
ganchillo patterns (ES),33100,,International,later Spanish pages,US database
modele crochet facile gratuit (FR),2400,,International,later French pages,France
patron crochet gratuit (FR),2400,,International,later French pages,France
crochet hook size chart,,,Guide,post 24,focus set; volume not checked
crochet yarn weight chart,,,Guide,post 25,focus set; volume not checked
crochet hook size converter,,,Tool,page 63,focus set; volume not checked
crochet sheep pattern,,,Toys,post 69,focus set; volume not checked
crochet christmas van pattern,,,Seasonal,post 80,focus set; volume not checked
crochet elf doll pattern,,,Seasonal / Toys,post 83,focus set; volume not checked

```


---

# FILE: handoff/content-inventory.csv

```csv
wp_id,type,status,url_path,seo_title,rank_math_focus_keywords,notes
3,page,publish,/privacy-policy/,Privacy Policy,,"legal template, not legal advice"
11,page,publish,/,Home,"free crochet patterns,crochet patterns pdf,free crochet pattern library",no Rank Math focus keyword stored; target 'free crochet patterns'; focus keywords changed 2026-12-26 to remove overlaps
12,page,publish,/blog/,Crochet Tips and Guides,,unknown to Google on 2026-10-25
13,page,publish,/about/,About Crochet Patterns Co,,byline links here
14,page,publish,/contact/,Contact,,contact email to confirm
16,page,publish,/terms-of-use/,Terms of Use,,legal template
17,page,publish,/cookie-policy/,Cookie Policy,,cookie consent plugin still to add
18,page,publish,/disclaimer/,Disclaimer,,
19,page,publish,/copyright/,Copyright and DMCA,,
63,page,publish,/crochet-hook-size-converter/,"Crochet Hook Size Converter: Free mm, US and UK Tool","crochet hook size converter,crochet stitch calculator,crochet hook conversion",free tool; shortcode [cpco_calculators]; indexed; best early impressions (position about 6)
41,pattern,publish,/pattern/baby-bunny-amigurumi-crochet-pattern/,"Crochet Bunny Pattern: Free Baby Amigurumi, 18 cm (PDF)","crochet bunny pattern,free crochet bunny pattern,bunny crochet pattern","PDF Baby%20Bunny%20Pattern%20EN%20(1).pdf, 5 pages, 4.8 MB; redesigned 6-page 0.7 MB version built, upload unconfirmed; cats 9+4; level Beginner; media 46 featured, 47 and 45 attached, 44 unused; unknown to Google on 2026-10-25; pins CSV exists"
42,pattern,publish,/pattern/baby-koala-amigurumi-crochet-pattern/,Koala Crochet Pattern: Free Baby Amigurumi Koala (PDF),"koala crochet pattern,crochet koala pattern free,koala bear crochet pattern","PDF Baby%20Koala%20PDF.pdf, 6 pages, 6.7 MB; cat 9; Intermediate; media 43; no hook size or height in the PDF; unknown to Google on 2026-10-25"
69,pattern,publish,/pattern/crochet-sheep-pattern-amigurumi/,"Crochet Sheep Pattern: Free Mini Amigurumi, 17 cm (PDF)","crochet sheep pattern,amigurumi sheep pattern,crochet lamb pattern",designer @anastasiya_budaeva (credited); PDF sheep.pdf 21 pages 3.3 MB (redesigned English edition); cat 9; Intermediate; media 70-75; romper row 9 and 'P' stitch to confirm with the designer; indexed
80,pattern,publish,/pattern/crochet-christmas-van-pattern/,Crochet Christmas Van Pattern: Free 5-Part Holiday Scene,"crochet christmas van pattern,crochet christmas camper pattern,miniature crochet christmas scene",PDF Christmas_Van_Pattern.pdf 8 pages 0.6 MB; cat 6; Intermediate; media 81 (82 duplicate unused); PDF lacks roof instructions (page says so)
83,pattern,publish,/pattern/crochet-elf-doll-pattern/,"Crochet Elf Doll Pattern: Free Elf Chris, 11 in (PDF)","crochet elf doll pattern,christmas elf crochet pattern,amigurumi elf doll pattern",PDF Elf_Chris_Crochet_Pattern.pdf 27 pages 3.7 MB; cats 9+6; Advanced; media 84
20,pattern,draft,(draft),Free Teddy Bear Amigurumi Crochet Pattern (PDF + Photos),"teddy bear amigurumi crochet pattern,free crochet teddy bear pattern,amigurumi bear with sweater","THIRD-PARTY (Pupyreva Ksenia, 'no sharing on the Internet'): do not publish; delete or replace"
22,pattern,draft,(draft),Crochet Doll Pattern: Elara and Chip the Soldier (Free),"crochet doll pattern,elara doll crochet pattern,crochet soldier doll pattern","no PDF, no photo, no designer; rights to confirm; stitch count check (Chip hat row 15)"
23,post,publish,/crochet-abbreviations-us-uk-terms/,Crochet Abbreviations: Easy US vs UK Terms Chart (2026),"crochet abbreviations,us vs uk crochet terms",guide; indexed; many incoming links
24,post,publish,/crochet-hook-size-chart/,"Crochet Hook Size Chart: Free mm, US and UK Sizes (2026)","crochet hook size chart,crochet hook sizes mm to us",guide; links to the converter
25,post,publish,/crochet-yarn-weight-chart/,"Crochet Yarn Weight Chart: Free Names, Gauge, Hooks (2026)","crochet yarn weight chart,yarn weights crochet",guide; indexed
26,post,publish,/how-to-read-a-crochet-pattern/,How to Read Crochet Patterns: Easy Beginner Guide (2026),"how to read crochet patterns,how to read a crochet pattern,understand crochet pattern instructions",guide; keyword retargeted; focus keywords changed 2026-12-26 to remove overlaps
31,post,publish,/crochet-christmas-ornaments-guide/,Crochet Christmas Ornaments: Easy Stiffening Guide (2026),"crochet christmas ornaments,stiffen crochet ornaments",guide; seasonal; indexed
32,post,publish,/amigurumi-for-beginners/,Amigurumi for Beginners: Easy Guide to 4 Key Skills (2026),"amigurumi for beginners,how to crochet amigurumi","guide; links to bunny, koala, sheep and the ornaments guide"
33,post,publish,/how-to-join-granny-squares/,How to Join Granny Squares: 4 Easy Methods + Sizes (2026),"how to join granny squares,granny square blanket size",guide
34,post,publish,/crochet-baby-toys-safety-guide/,Crochet Baby Toys Safety: 5 Easy Rules for Safe Gifts (2026),"crochet baby toys safety,safe yarn for crochet baby toys",guide; CPSC link; focus keywords changed 2026-12-26 to remove overlaps
35,post,publish,/best-yarn-for-crochet-blankets-cushions/,"Best Yarn for Crochet Blankets, Cushions, Dishcloths (2026)","best yarn for crochet blankets,yarn for crochet dishcloths",guide
36,post,publish,/crochet-hat-size-chart/,Crochet Hat Size Chart: Easy Fit Guide by Age (2026),"crochet hat size chart,crochet hat sizing","guide; 'crawled, currently not indexed' on 2026-10-25; needs more internal links"
37,post,publish,/crochet-gauge-swatch-guide/,Crochet Gauge Swatch: Easy Guide to Yarn and Fit (2026),"crochet gauge swatch,yarn for crochet clothing",guide; draft posts 86 and 87 overlap its topic
38,post,publish,/beginner-crochet-stitches/,Beginner Crochet Stitches: 8 Easy Ones to Learn (2026),"beginner crochet stitches,crochet stitches for beginners",guide
39,post,publish,/how-to-read-crochet-charts/,How to Read Crochet Charts: Easy Symbol Guide (2026),"how to read crochet charts,crochet symbol diagram",guide; draft posts 88 and 89 overlap its topic
40,post,publish,/how-to-find-good-free-crochet-patterns/,How to Find Good Free Crochet Patterns: 9 Checks (2026),"how to find good free crochet patterns,find free crochet patterns,best free crochet pattern sites","guide; links to bunny, koala, sheep; focus keywords changed 2026-12-26 to remove overlaps"
86,post,draft,(draft),(no SEO title stored),,created after the last project note in another session; slug crochet-gauge; overlaps post 37
87,post,draft,(draft),(no SEO title stored),,slug crochet-gauge-too-big-or-too-small; overlaps post 37
88,post,draft,(draft),(no SEO title stored),,slug crochet-stitch-symbols-chart; overlaps post 39
89,post,draft,(draft),(no SEO title stored),,slug how-to-read-circular-crochet-diagrams; overlaps post 39
90,post,draft,(draft),(no SEO title stored),,slug us-vs-uk-crochet-terms; would compete with post 23 (same keyword): merge or retarget
91,post,publish,/moss-stitch-crochet-tutorial/,Moss Stitch Crochet: Easy Free Tutorial (2026),"moss stitch crochet,moss stitch crochet pattern,crochet moss stitch","tutorial; created after the last project note; target keyword volume 12,100"
92,post,publish,/how-to-crochet-a-blanket-for-beginners/,How to Crochet a Blanket: 7 Easy Steps for Beginners,"how to crochet a blanket,crochet blanket for beginners,easy crochet blanket",tutorial; created after the last project note
93,post,publish,/how-to-join-yarn-in-crochet/,How to Join Yarn in Crochet: 5 Easy Methods (2026),"how to join yarn in crochet,crochet magic knot,join yarn crochet",tutorial; created after the last project note
94,post,publish,/crochet-borders-for-blankets/,Crochet Borders: 4 Easy Edgings for Blankets (2026),"crochet borders,crochet border for blanket,crochet edging",tutorial; created after the last project note
99,post,publish,/front-post-double-crochet-tutorial/,Front Post Double Crochet: Easy Guide (2026),"front post double crochet,fpdc crochet,back post double crochet",tutorial; created after the last project note
100,post,publish,/how-to-hold-a-crochet-hook/,How to Hold a Crochet Hook: 2 Easy Grips (2026),"how to hold a crochet hook,crochet hook grip,how to hold yarn crochet",tutorial; created after the last project note
101,post,publish,/magic-ring-crochet-tutorial/,Magic Ring Crochet: Easy Step-by-Step Guide (2026),"magic ring crochet,magic circle crochet,adjustable ring crochet",tutorial; created after the last project note; supports every amigurumi pattern
102,post,publish,/crochet-washcloth-for-beginners/,Crochet Washcloth: Easy Beginner Guide (2026),"crochet washcloth,crochet dishcloth,easy crochet washcloth",tutorial; created after the last project note

```


---

# FILE: handoff/pdf-keyword-map-template.csv

```csv
pdf_file,pages,size_mb,title_guess,item,item_group,hook,terms,language,photos_in_pdf,rights_flags,primary_keyword,secondary_keywords,needs_modifier,suggested_slug,status
Baby Bunny Pattern EN (1).pdf,5,4.8,Baby Bunny,bunny,bunny,2 mm,US,en,no,,crochet bunny pattern,free crochet bunny pattern; bunny crochet pattern,,baby-bunny-amigurumi-crochet-pattern,published (post 41)
Baby Koala PDF.pdf,6,6.7,Baby Koala,koala,koala,,US,en,no,,koala crochet pattern,crochet koala pattern free; koala bear crochet pattern,,baby-koala-amigurumi-crochet-pattern,published (post 42)
sheep.pdf,21,3.3,Mini Fluffy Sheep,sheep,sheep,4 mm,US,en,yes,credit: @anastasiya_budaeva,crochet sheep pattern,amigurumi sheep pattern; crochet lamb pattern,,crochet-sheep-pattern-amigurumi,published (post 69)
Christmas_Van_Pattern.pdf,8,0.6,The Christmas Year-Round Van,van,van,2.5 mm and 1.5 mm,US,en,no,,crochet christmas van pattern,crochet christmas camper pattern; miniature crochet christmas scene,,crochet-christmas-van-pattern,published (post 80)
Elf_Chris_Crochet_Pattern.pdf,27,3.7,Elf Chris crochet doll,elf,elf,1.5 mm,US,en,yes,,crochet elf doll pattern,christmas elf crochet pattern; amigurumi elf doll pattern,,crochet-elf-doll-pattern,published (post 83)

```


---

# FILE: handoff/scripts/check-keyword-conflicts.py

```python
#!/usr/bin/env python3
"""Find keyword cannibalisation between pages (published, draft or planned).

Usage:
  python3 check-keyword-conflicts.py ../content-inventory.csv [../pdf-keyword-map.csv ...]

Accepted columns (any CSV, header row required):
  id or wp_id or pdf_file          identifies the page
  primary_keyword                  the one keyword the page owns
  secondary_keywords               other keywords, separated by ; or ,
  rank_math_focus_keywords         comma list; first item is the primary (content-inventory.csv)
  url_path (optional), status (optional)
Rules (the page that owns a keyword is the only one allowed to use it as a PRIMARY):
  ERROR  two pages share the same primary keyword
  ERROR  one page's primary is another page's secondary
  WARN   two primaries have the same significant words (word order and plurals ignored)
  WARN   any keyword of one page has the same significant words as any keyword of another
  WARN   two primaries share the same pattern item (for example "bunny") unless a modifier differs
  REVIEW two pages share 2 or more significant words (possible same topic)
Rows in a map file whose status starts with 'published' are skipped (live pages come from content-inventory.csv).
Exit code 1 if there is any ERROR.
"""
import csv, re, sys, itertools

GENERIC = {"crochet","pattern","patterns","free","easy","how","to","a","the","and","of","for","pdf","amigurumi","tutorial","guide","simple","beginner","beginners","with","in","your","best","diy","make"}
KNOWN_ITEMS = ["bunny","rabbit","koala","sheep","lamb","elf","santa","snowman","teddy","bear","cat","dog","duck","frog","octopus","dragon","unicorn","penguin","owl","fox","turtle","whale","heart","rose","flower","pumpkin","snowflake","ornament","christmas","blanket","hat","beanie","scarf","bag","headband","cardigan","sweater","shawl","top","dress","skirt","washcloth","dishcloth","doll","van","camper","granny","square","stitch","border","chart","gauge","hook","yarn"]

# words that mean the same search: they must live on ONE page
SYN = {"rabbit":"bunny","bunnies":"bunny","jumper":"sweater","jersey":"sweater","kitten":"cat","puppy":"dog","purse":"bag","tote":"bag","dishcloth":"washcloth","lamb":"sheep","toque":"beanie","xmas":"christmas","camper":"van","caravan":"van","crocheted":"crochet","amigurumi":"amigurumi","circle":"ring","magic":"magic","mitt":"mittens","mitten":"mittens","teddy":"bear","dish":"washcloth","wash":"washcloth","cloth":"washcloth"}

def norm_word(w):
    w = w.lower()
    if w in SYN: return SYN[w]
    if len(w) > 3 and w.endswith("ies"): return w[:-3] + "y"
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"): return w[:-1]
    return w

def sig(k):
    return frozenset(norm_word(w) for w in re.findall(r"[a-z0-9]+", k.lower()) if w not in GENERIC)

def split(s):
    return [x.strip().lower() for x in re.split(r"[;,|]", s or "") if x.strip()]

def load(paths):
    pages = []
    for p in paths:
        with open(p, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                pid = r.get("id") or r.get("wp_id") or r.get("pdf_file") or r.get("url_path") or "?"
                status = (r.get("status") or "").lower()
                if status in ("trash",): continue
                if status.startswith("published") and "content-inventory" not in p: continue  # live pages come from content-inventory.csv
                if r.get("rank_math_focus_keywords") is not None:
                    kws = split(r["rank_math_focus_keywords"])
                    prim, sec = (kws[0] if kws else ""), kws[1:]
                else:
                    prim = (r.get("primary_keyword") or "").strip().lower()
                    sec = split(r.get("secondary_keywords"))
                if prim:
                    pages.append({"id": f"{pid}", "src": p.split('/')[-1], "primary": prim, "secondary": sec, "status": status, "path": r.get("url_path", "")})
    return pages

def main(paths):
    pages = load(paths)
    for p in pages:
        p["all"] = [p["primary"]] + p["secondary"]
        p["sigs"] = [sig(k) for k in p["all"]]
    errors, warns, reviews = [], [], []
    for a, b in itertools.combinations(pages, 2):
        label = f"[{a['src']}:{a['id']}] '{a['primary']}'  vs  [{b['src']}:{b['id']}] '{b['primary']}'"
        if a["primary"] == b["primary"]:
            errors.append("SAME PRIMARY  " + label); continue
        if a["primary"] in b["secondary"] or b["primary"] in a["secondary"]:
            errors.append("PRIMARY USED AS SECONDARY  " + label); continue
        sa, sb = a["sigs"][0], b["sigs"][0]
        if sa and sa == sb:
            warns.append("SAME WORDS IN PRIMARIES  " + label); continue
        # any keyword of A with the same significant words as any keyword of B
        hit = next(((x, y) for x, sx in zip(a["all"], a["sigs"]) for y, sy in zip(b["all"], b["sigs"]) if sx and sx == sy), None)
        if hit:
            warns.append(f"SAME WORDS ('{hit[0]}' / '{hit[1]}')  " + label); continue
        items_a = {w for w in sa if w in KNOWN_ITEMS}; items_b = {w for w in sb if w in KNOWN_ITEMS}
        if items_a and items_a == items_b and (sa - items_a) == (sb - items_b):
            warns.append("SAME ITEM, NO DIFFERENT MODIFIER  " + label); continue
        # same topic: two or more shared significant words between any two keywords
        best = max(((len(sx & sy), x, y) for x, sx in zip(a["all"], a["sigs"]) for y, sy in zip(b["all"], b["sigs"])), default=(0, "", ""))
        if best[0] >= 2:
            reviews.append(f"SHARED WORDS ('{best[1]}' / '{best[2]}'): check the two pages answer different questions  " + label)
    print(f"{len(pages)} pages checked: {len(errors)} errors, {len(warns)} warnings, {len(reviews)} to review")
    for e in errors: print("ERROR ", e)
    for w in warns: print("WARN  ", w)
    for r in reviews: print("REVIEW", r)
    return 1 if errors else 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1:]))

```


---

# FILE: handoff/scripts/scan-pdfs.py

```python
#!/usr/bin/env python3
"""Scan a folder of crochet pattern PDFs and write a first-draft keyword map.

Usage:  python3 scan-pdfs.py /path/to/pdf_folder pdf-keyword-map.csv
Needs poppler-utils (pdftotext, pdfinfo). Works on a laptop, no internet needed.

For every PDF it records: pages, size, the title guess, the pattern item guess, hook size, terms (US/UK),
language, and RIGHTS FLAGS (credits, copyright, no-sharing clauses, other people's handles, advert stamps).
It then proposes ONE primary keyword per file ("crochet <item> pattern"). When several files share the same item,
the proposal gets a numbered placeholder in the column `needs_modifier`: a human or AI must give each of those a
different modifier (size, style, skill, season, with-clothes...) or merge them into one page, so no two pages fight
for the same keyword. Then run check-keyword-conflicts.py on the finished map.
"""
import csv, os, re, subprocess, sys, collections

ITEMS = ["bunny","rabbit","koala","sheep","lamb","elf","santa","snowman","reindeer","teddy bear","bear","cat","kitten","dog","puppy","duck","frog","octopus","dragon","unicorn","penguin","owl","fox","turtle","whale","elephant","giraffe","lion","tiger","monkey","panda","mouse","pig","cow","horse","bee","butterfly","ladybug","strawberry","heart","rose","flower","sunflower","pumpkin","snowflake","ornament","christmas tree","wreath","stocking","blanket","baby blanket","hat","beanie","bonnet","scarf","cowl","mittens","gloves","socks","slippers","bag","purse","tote","headband","cardigan","sweater","jumper","shawl","poncho","top","dress","skirt","vest","washcloth","dishcloth","coaster","basket","rug","pillow","cushion","granny square","doll","mermaid","fairy","angel","van","camper","house","car","plant","cactus","mushroom","ghost","skeleton","bat","spider","cupcake","donut","keychain","bookmark","applique"]
RIGHTS = [r"all rights reserved", r"not for (re)?sale", r"(no|not) (sharing|resell|redistribut|reproduc)", r"prohibited", r"strictly", r"copyright", r"©", r"designed by", r"pattern by", r"design(er)?:", r"photos? by", r"@\w{3,}", r"instagram", r"ravelry", r"etsy", r"leaked", r"personal use only", r"for personal use"]

GROUP = {"rabbit":"bunny","kitten":"cat","puppy":"dog","lamb":"sheep","jumper":"sweater","purse":"bag","tote":"bag","dishcloth":"washcloth","teddy bear":"bear","baby blanket":"blanket","granny square":"granny square","christmas tree":"christmas tree"}

def run(cmd):
    try: return subprocess.run(cmd, capture_output=True, text=True, timeout=60).stdout
    except Exception: return ""

def text(pdf, first=None, last=None):
    c = ["pdftotext", "-layout"]
    if first: c += ["-f", str(first)]
    if last: c += ["-l", str(last)]
    return run(c + [pdf, "-"])

def scan(path):
    info = run(["pdfinfo", path]); m = re.search(r"Pages:\s+(\d+)", info); pages = int(m.group(1)) if m else 0
    head = text(path, 1, min(2, pages or 1)); tail = text(path, max(1, pages), pages) if pages > 2 else ""
    body = text(path, 1, min(pages, 6)) if pages else ""
    alltxt = (head + "\n" + tail).lower()
    lines = [l.strip() for l in head.splitlines() if len(l.strip()) > 3 and not re.search(r"crochetpatternsco|www\.|\.com|page \d", l.lower())]
    title = " ".join(lines[:2])[:90]
    low = (os.path.basename(path) + " " + body).lower().replace("_", " ").replace("-", " ")
    found = [(low.count(i), i) for i in ITEMS if re.search(r"\b" + re.escape(i) + r"s?\b", low)]
    fname = os.path.basename(path).lower().replace("_", " ").replace("-", " ")
    item = next((i for _, i in sorted(found, reverse=True) if re.search(r"\b" + re.escape(i) + r"s?\b", fname)), (sorted(found, reverse=True)[0][1] if found else ""))
    hook = re.search(r"(\d(?:[.,]\d)?)\s*mm", body.lower()); hook = hook.group(1).replace(",", ".") + " mm" if hook else ""
    terms = "UK" if re.search(r"\buk (crochet )?terms\b|treble|double crochet \(dc\).*uk", low) else ("US" if re.search(r"\bus (crochet )?terms\b|\bsc\b.*single crochet", low) else "")
    cyr = len(re.findall(r"[\u0400-\u04FF]", body)); lang = "ru?" if cyr > 20 else ("non-ascii" if len(re.findall(r"[^\x00-\x7F]", body)) > 80 else "en")
    flags = sorted({re.sub(r"\\.*", "", r) if False else r for r in RIGHTS if re.search(r, alltxt)})
    return {"pdf_file": os.path.basename(path), "pages": pages, "size_mb": round(os.path.getsize(path) / 1e6, 1), "title_guess": title, "item": item, "hook": hook, "terms": terms, "language": lang, "rights_flags": "; ".join(flags), "photos_in_pdf": "yes" if run(["pdfimages", "-list", path]).count("\n") > 3 else "no"}

def main(folder, out):
    rows = []
    for root, _, files in os.walk(folder):
        for f in sorted(files):
            if f.lower().endswith(".pdf"): rows.append(scan(os.path.join(root, f)))
    for r in rows: r["item_group"] = GROUP.get(r["item"], r["item"])
    by_item = collections.Counter(r["item_group"] for r in rows if r["item_group"])
    seen = collections.Counter()
    for r in rows:
        it = r["item_group"]
        r["primary_keyword"] = f"crochet {it} pattern" if it else ""
        if it: seen[it] += 1
        r["needs_modifier"] = f"{by_item[it]} files share item '{it}': give this one a different modifier or merge ({seen[it]}/{by_item[it]})" if it and by_item[it] > 1 else ""
        r["secondary_keywords"] = ""
        r["suggested_slug"] = re.sub(r"[^a-z0-9]+", "-", (r["primary_keyword"] or os.path.splitext(r["pdf_file"])[0]).lower()).strip("-")
        r["status"] = "needs review" if r["rights_flags"] or r["language"] != "en" or not it else "draft"
    cols = ["pdf_file","pages","size_mb","title_guess","item","item_group","hook","terms","language","photos_in_pdf","rights_flags","primary_keyword","secondary_keywords","needs_modifier","suggested_slug","status"]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    flagged = sum(1 for r in rows if r["rights_flags"])
    print(f"{len(rows)} PDFs scanned. {flagged} have rights flags (read them before publishing). {sum(1 for r in rows if r['needs_modifier'])} share an item with another file. Wrote {out}")

if __name__ == "__main__":
    if len(sys.argv) != 3: print(__doc__); sys.exit(2)
    main(sys.argv[1], sys.argv[2])

```
