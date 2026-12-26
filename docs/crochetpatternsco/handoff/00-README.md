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
