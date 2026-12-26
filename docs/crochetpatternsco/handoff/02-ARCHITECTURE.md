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
