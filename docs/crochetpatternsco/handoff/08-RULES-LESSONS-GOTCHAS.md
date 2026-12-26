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
