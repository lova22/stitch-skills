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
