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
