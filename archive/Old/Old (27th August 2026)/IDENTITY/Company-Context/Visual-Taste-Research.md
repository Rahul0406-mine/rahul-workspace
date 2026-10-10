# Visual Taste Research

*Method: not customer interviews (no clients/leads to interview yet). Competitor/inspiration audit instead — study the visual system of the 7 most relevant named competitors from `Competitor-Research.md`, extract real patterns (colors, type, corner-radius, proof devices), then pick what to copy + do 1% better. Per standing rule: never invent from thin air, get inspiration from who's already succeeded. Data pulled live via browser JS (`getComputedStyle`) on 2026-07-23, not guessed.*

---

## Sites audited

Picked across the three sub-tiers already ranked in `Competitor-Research.md` for content/proof maturity, not randomly:

| Site | Category | Why picked |
|---|---|---|
| agenticconsulting.ai (Nick Tabbal) | Direct — fractional CAIO | Closest positioning match to Automations Pal, found repeatedly across all prior research |
| mitori.ai | Direct — fractional CAIO | Strong proof device (embedded fake product dashboard) |
| stackconsultingai.com | Direct — fractional CAIO | Most content-active (biweekly newsletter), strongest local proof |
| hatchworks.com | Direct — fractional CAIO | Most mature content operation of all 17 competitors found |
| peppereffect.com | Direct — fractional CAIO | Strongest hard-metric proof (named case studies, 37% close-rate lift) |
| ayautomate.com | Direct — fractional CAIO | Named client logos (8 companies) |
| prommer.net | Solo / personal-brand | Highest price point in category ($15K-$250K), premium positioning test |

## Raw findings

| Site | Background | Text/Accent | Headline font | Body font | Button radius |
|---|---|---|---|---|---|
| agenticconsulting.ai | Cream `#F5F1E8` | Navy `#14213A` | Fraunces (serif) | Inter Tight | 2px (sharp) |
| mitori.ai | White | Ink `#1A1A18` / Rust `#C0392B` accent | Georgia (serif) | Inter | 9999px (full pill) |
| stackconsultingai.com | White | Navy-black `#00122E` | Space Grotesk (bold, 96px) | Inter | 6px |
| hatchworks.com | White | Grey `#363943` | (generic, no distinct h1 styling) | Open Sans | 3px |
| peppereffect.com | Dark navy `#111923` | White | Noto Sans (600wt) | Mulish | 5px |
| ayautomate.com | Off-white/pink `#F8F5F6` | Charcoal `#201D25` | Lexend (bold, 72px) | Lexend | 0px (sharp) |
| prommer.net | Dark navy `#0F1A3D` | White | Dosis (condensed) | Encode Sans Condensed | 8px |
| **Automations Pal (current site)** | White / paper-soft `#F8F8F8` | Ink `#202020` / Navy `#102A6E` / Blue `#0A3EFF` | Source Serif 4 | Switzer | 2px (sharp) |

## Patterns

**Navy is the category's trust color, not a Rahul-specific choice.** 4 of 7 competitors (Tabbal, Stack, PepperEffect, Prommer) center on navy or navy-black as the dominant/accent color, regardless of light or dark background. Automations Pal's own navy `#102A6E` + blue `#0A3EFF` sits inside this pattern already — validated, don't deviate.

**Serif headline + sans body + light background is the "premium advisory" signal; bold sans-only + white is the "generic SaaS" signal.** Tabbal (Fraunces) and Mitori (Georgia) both reach for serif display type to read as authority/editorial rather than tech-startup. Stack, HatchWorks, and AY Automate all use bold grotesque sans headlines (Space Grotesk, Open Sans, Lexend) and read closer to a templated SaaS marketing site — flatter, more interchangeable, less expensive-feeling. Automations Pal already uses this exact serif+sans split (Source Serif 4 + Switzer) — matches the stronger of the two signals found.

**Sharp corners (0-8px) dominate; only Mitori uses a full pill.** 6 of 7 competitors use near-sharp radii. Automations Pal's 2px matches the category norm.

**Light/warm backgrounds outnumber dark 5-to-2.** Dark mode (PepperEffect, Prommer) reads more "dev tool," light/cream reads more "consulting authority" — and the ICP (CMO/business owner, not developer) skews toward the latter reading. Automations Pal's white/paper-soft base fits.

**Nobody in the category uses a genuinely paid/bespoke typeface — all pull from Google Fonts.** Fraunces, Space Grotesk, Lexend, Dosis, Inter Tight are all free. Automations Pal's Switzer (paid, geometric-but-warm sans) is a real point of difference already in play, not something to add.

**The one standout "proof" device: Mitori embeds a fake product screenshot** (`app.mitori.ai/audit/meridian-financial` — a mocked dashboard showing "$2.4M savings," "94% similarity," etc.) directly on the marketing page. It borrows software credibility for what is actually a service engagement — makes an intangible audit feel like a real, running system. This is the single most copy-worthy visual device found across all 7 sites; nothing else in the set has an equivalent.

**Generic corporate-agency look persists even where content strategy is strongest.** HatchWorks has the most mature content operation (blog, podcast, newsletter, reports) of the entire 17-competitor set, but its visual system (Open Sans, no distinct headline treatment, standard white SaaS template) is the least differentiated of the seven audited. Confirms: content maturity and visual maturity are not correlated in this category — visual quality is a genuinely open lane, not something competitors have already claimed.

## Verdict for Automations Pal

The current site (`Claude Outputs/Website/styles.css`) is already directionally correct, not something to rebuild from scratch:

- **Keep:** navy + blue accent on white/paper base, serif (Source Serif 4) + sans (Switzer) + mono (Chivo Mono) type stack, sharp 2px corners. All match the strongest signals found in-category.
- **Steal + improve:** a Mitori-style embedded "proof" screenshot — a mocked audit-output dashboard on the Automations Pal site/deck showing a real-looking finding (e.g. "workflow gap found," a dollar figure, a before/after) would be the single highest-leverage visual addition, and no other competitor besides Mitori has done it.
- **Differentiator already in hand:** Switzer is a paid typeface; every competitor audited runs on free Google Fonts. Worth stating explicitly in any future brand doc as a deliberate premium signal, not a stylistic accident.

## Open questions for Rahul

1. Want the Mitori-style "proof dashboard" mockup built for the site/deck? (Needs one fabricated-but-realistic audit finding to display.)
2. Any of these 7 sites you personally reacted well/badly to on sight? (Would sharpen taste calibration beyond pattern-matching alone — flagged as a follow-up research mode not run this session, see `AskUserQuestion` options offered: "Taste calibration with you" and "ICP-facing preference research" were not chosen this round.)
