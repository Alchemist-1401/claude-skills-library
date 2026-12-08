---
name: seo
description: >-
  One command for search visibility, in classic search and in AI answers. Site and page audits,
  traffic drops, technical SEO and Core Web Vitals, content quality and E-E-A-T, Schema.org markup,
  sitemaps, hreflang, image SEO, AI crawler access, llms.txt, citability and brand mentions for
  ChatGPT, Perplexity, Gemini and AI Overviews, content hubs and programmatic pages. Use whenever
  the user asks about rankings, search traffic, or being found or cited by search or AI.
---

# SEO and AI search

{{common}}

## 1. Route

| Question | Lead | Add when needed |
|---|---|---|
| "Audit my site" | `seo-audit` | `seo` for scoring method and business type |
| "Review this page" | `seo-page` | |
| "Why did traffic drop / why not ranking" | `seo-audit-diagnosis` | `seo-technical` |
| Crawl, index, speed, rendering | `seo-technical` | `geo-technical` for AI crawler checks |
| Content quality, E-E-A-T | `seo-content` | `geo-content` |
| Structured data | `seo-schema` | `geo-schema` |
| Sitemaps / international / images | `seo-sitemap`, `seo-hreflang`, `seo-images` | |
| Being cited by AI answers | `seo-geo` | `ai-seo`, `geo-citability`, `geo-platform-optimizer`, `geo-brand-mentions` |
| Which AI bots can read the site | `geo-crawlers` | |
| llms.txt | `geo-llmstxt` | only when asked |
| Combined SEO and AI-readiness report | `geo-audit` (map of the pieces: `geo`) | |
| Content hub plan | `pillar-content-architecture` | |
| Many pages from templates and data | `programmatic-seo` | |

For a general audit do not run both whole suites. One lead, then single checks from the other where it covers something the lead does not.

## 2. Evidence

The original helper programs (`claude-seo`, the GEO scripts and report templates) are **not included**. Where a guide calls them, do the check with your own tools: fetch the page, read the HTML, headers, robots.txt and sitemap, and run Lighthouse if it is installed.

Label every finding **measured** (you saw it), **estimated** or **not checked**. Lab results are not real-user Core Web Vitals. Seeing a page does not prove it is indexed. Ask for Search Console data when the question depends on it.

## 3. Settled where the parts differ

- **llms.txt:** report whether it exists; do not score it or promise anything. Google ignores it. Write one only on request.
- **FAQ and HowTo:** never promise rich results; those were retired for most sites. Do not recommend HowTo markup. FAQ markup only for real questions and answers visible on the page, labelled as unproven for AI visibility.
- A 40 to 60 word direct answer opening a self-contained block of about 130 to 170 words is a useful writing heuristic, not a rule engines publish.
- Every score here is a heuristic. Never present one as a ranking factor or a chance of being cited.
- Market statistics quoted inside the guides need their own source before reaching a client.
- Never recommend doorway pages, hidden text, bought links or fake reviews.

## 4. Deliver

Findings ranked by likely effect and effort: what was seen, why it matters, the exact fix, how to verify it. Then the short list to do first. Changing the site, submitting URLs or connecting an account needs the user's yes.

Page copy and conversion belong to `/marketing`.
