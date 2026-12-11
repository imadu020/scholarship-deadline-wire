# Scholarship Deadline Wire — Review 11 Dec 2026

Live: https://scholarship-deadline-wire.pages.dev · 13 posts checked (4–5 Dec 2026), 21 indexable pages.

## Top fixes
- STALE DEADLINES (release-blocking truth fix): Commonwealth Shared + Gates December round closed 8 Dec 2026, but posts/homepage still said 'four days left / still apply / nearest closings'. Added dated 11 Dec update banners to 5 posts, closed-tense excerpts + FAQ + pillar/CGPA sentences, dateModified 2026-12-11 on those 5 only.
- Homepage ticker showed the three closed 8 Dec deadlines as 'Nearest closings' — now filters to future deadlines at build time (Politecnico 15 Dec, CSC 5 Jan x2). Post cards now read 'Closed …' for past deadlines; calendar already badged Closed via JS.
- ADS KEY DEFECT: Native key 075359a3… was reused for 728x90 and 300x250 banners. Wired per-placement keys from 9 Dec harvest (728 c8e393f5…, 300 c55b44a4…, Native unchanged).

## Standard applied
Phase 1 deep review (inventory, stranger test PC+mobile static audit — no headless browser in this lane, truth/halal/link audit) then Phase 2 six-axis build. Halal screen: PASS, zero haram-topic posts/features found, nothing removed. No invented stats/testimonials found. Internal links: 0 broken. Sitemap exact vs indexable pages. Article schema present on every post with honest published dates (modified bumped only where content changed 11 Dec). Ads: settled slots kept (728 top / 300 in-content / 300+Native bottom), NO Popunder/Social added, footer Smartlink REMOVED (blogs have no genuine download). Mobile: viewport everywhere, tables scroll-wrapped, inputs 16px/1rem, reduced-motion present.
SEO: every title now ≤60 chars and every description 140–160 chars (manual short titles in build.py SEO_TITLES_11DEC + description guard), verified 0 out-of-range pages after rebuild.
External links checked 11 Dec across the five blogs (167 URLs): all 200 except WAF/bot responses on official government portals (Australia ETA 403, Israel ETA-IL 403, Campus China 412, Canada eTA timeout) — kept, as they are the official destinations; owner-browser spot-check owed for those four.
Competitor note (ideas only): dated/source-box format already beats undated listicle competitors; remaining gap is post count (freshness cadence), not features — new posts are an editorial decision, not built here.
Deferrals: rendered-device screenshot pass owed (no browser in this lane); Adsterra fill can only be confirmed in Imad's Chrome; new-post cadence owed.
Awaiting Imad's rendered-eye verdict.
