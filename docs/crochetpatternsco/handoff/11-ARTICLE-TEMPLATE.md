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
