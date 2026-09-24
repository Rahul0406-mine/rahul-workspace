# BENCH — Analytics & Pixels Setup Checklist

**Source: repo `gtm-foundations` Task 10.** No Notion AI Prompt exists for this task (not listed in the repo's own "Go Deeper" links) — repo-only, same pattern as Industry Landscape and GTM Power Hour. **Verifying what BENCH already has live is `[INSIDER-REQUIRED]`** — needs the actual site/account access this research doesn't have. What follows is the checklist to run once inside, not a claim about BENCH's current state.

## Must-Have (Week 1 of the role)

1. **Google Analytics 4** — `[INSIDER-REQUIRED to verify/set up]`. Track beyond pageviews: waitlist/capture-form submissions (`15`), any "run a scan" CTA clicks, scroll depth on the problem-space-driven landing copy.
2. **Google Search Console** — `[INSIDER-REQUIRED]`. Baseline SEO, especially relevant since BENCH's site has zero public docs/pricing pages yet (`01-swot-analysis.md`) — once those get published, SEO baseline matters.
3. **Meta Pixel** — only if paid social is ever planned. Given the founder-led/DACH-network channel finding (`12-gtm-power-hour.md`), likely lower priority than the LinkedIn Insight Tag below.

## Should-Have (within 30 days)

4. **LinkedIn Insight Tag** — high priority given this is a B2B product and the identified channel is founder-led LinkedIn presence. `[INSIDER-REQUIRED]`.
5. **Hotjar or Microsoft Clarity** (free) — see what visitors actually do on a 4-day-old site with no docs/pricing; useful for deciding whether the security-policy gap (SWOT) is actually causing drop-off.
6. **UTM Parameter Convention** — define now, before any outbound (`16`'s Week 12) starts, so DMs/LinkedIn posts/community-launch links are trackable from day one. Suggested convention: `utm_source={channel}&utm_medium={dm|post|community}&utm_campaign=beachhead-dach-v1`.

## Nice-to-Have (when ready)

7. **Google Tag Manager** — central tag management, recommend once someone technical (likely already on a 2-10 person team) has bandwidth.
8. **Conversion tracking** — map "scan completed," "design partner call booked," "converted to paid" as tracked conversions once the pricing/onboarding flow (Sprint 1, `16`) is decided.

## Why this order

Items 1-3 are worthless without item 6 (UTM convention) in place before outbound starts — retroactively tagging traffic doesn't work. This checklist is sequenced to be run in the plan's Week 2 (`16-90-day-gtm-plan.md`), before Week 3's real customer interviews and well before Week 12's first outbound push.
