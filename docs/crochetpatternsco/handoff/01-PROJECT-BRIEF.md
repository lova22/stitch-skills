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
