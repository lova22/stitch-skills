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
