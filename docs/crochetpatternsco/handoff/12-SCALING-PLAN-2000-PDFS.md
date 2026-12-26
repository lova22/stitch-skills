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
