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
