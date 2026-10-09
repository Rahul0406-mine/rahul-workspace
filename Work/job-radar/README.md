# Job radar: daily runbook

Finds GTM Engineer roles posted in the last 24h and startups that just raised money, then writes one digest per day to `digests/YYYY-MM-DD.md`. Built 2026-10-06.

## Run it (once a day, between 09:00 and 22:00)

```
cd "E:\Rahul Workspace\Work\job-radar"
python gates.py                  # 1. check today's caps and lockouts
python -I radar.py               # 2. full run: Exa + ATS + gated browser sweep
python -I radar.py --no-browser  #    or: Exa + RSS + ATS + watchlist, no browser at all
python -I watchlist.py           # optional, any time (every 2h is fine): poll watched companies, free
python -I watchlist.py --list    # what is being watched
```

Before a full run: Chrome open, OpenCLI Browser Bridge extension connected (`opencli doctor`), logged in to X. LinkedIn is searched by hand (decision 2026-10-06), not by the radar.

## Read the digest in this order

0. **Watchlist**: a new GTM role at a company we were already watching. Freshest signal there is.
1. **Hot**: just raised money AND a GTM role is open. Act on these first.
2. **Verified on the ATS**: GTM roles whose publish date comes from the company's own Ashby/Greenhouse/Lever board. Ground truth.
3. **Exa-dated**, **3b. Browser sweep**, **3c. GTM Pulse**: leads, not verified. Check the real posting before acting.
4. **Funded, no GTM role yet**: early targets for a playbook before the role exists.
5. **Funded, no ATS found**: research by hand if the company fits.

Remote is tagged, not filtered (decision 2026-10-06). Tags come from Ashby `workplaceType`, not `isRemote`: Ashby marks hybrid roles `isRemote=true` (Vocca's GTM Engineer is hybrid Paris, 3 to 4 office days). The target is fully remote (`.claude/docs/job-hunt.md`); a Paris or SF onsite role stays visible but is not a target.

## What each source costs and does

| Source | Tool | Cost | Why it is here |
|---|---|---|---|
| Funding news, RSS | TechCrunch Venture, Crunchbase News, Tech.eu, Sifted | free | Plain feeds, verified 2026-10-06 |
| Funding news, blocked sites | EU-Startups, FinSMEs, YC Launches via opencli, `web` gate | free | These 403 plain requests; read once a day in the browser |
| Funding news, backstop | Exa, 1 call | ~$0.04 | Catches rounds the feeds miss |
| Watchlist | `watchlist.json`, public ATS APIs | free | Funded companies and GTM Pulse companies, re-polled each run for 120 days. About 2 min for 70 companies |
| ATS job pages, LinkedIn posts, Clay community | Exa, 4 calls | ~$0.04 | Finds boards by meaning. ATS pages have no Exa date, so these run undated |
| Real publish date, remote flag | Ashby / Greenhouse / Lever public APIs | free | Ground truth, checked for every board found |
| LinkedIn jobs | by hand | free | Rahul searches it himself. `_linkedin()` in `sweep.py` is kept but not called |
| X hiring posts | opencli, gated | free | Live test 2026-10-06: 10 posts, about 3 real hiring signals (Atlan CEO, a Lead GTM Engineer in NYC, a Berlin role), rest noise |
| Google, ATS sites only | opencli, gated | free | Live test 2026-10-06 failed: "Navigation rejected". Cause unknown, see gaps |
| Reddit | opencli, gated | free | Live test 2026-10-06: 3 posts, all discussion, no job posts. Low value |
| GTM Pulse | open Base44 data feed, no key | free | About 3 days behind. Its companies with GTM roles on Ashby/Greenhouse/Lever seed the watchlist (65 added 2026-10-06) |

Total Exa spend: about $0.10 per run (5 calls, measured 2026-10-06).

## Hard gates (enforced in `gates.py`, not by habit)

Change a number only with Rahul's say-so.

| Rule | Setting |
|---|---|
| Commands allowed | Read-only whitelist: `linkedin search`, `linkedin job-detail`, `twitter search`, `google search`, `google news`, `reddit search`, and opening only the 3 whitelisted news pages in `WEB_PAGES`. Anything else (connect, message, like, follow, post) raises before opencli is called. |
| Parallelism | One radar process at a time (`.radar.lock`). Sites run one after another. One call at a time. Tab released after every call (`--keep-tab false`). |
| Active hours | 09:00 to 22:00 local only |
| Block signal | Captcha, 429, rate limit, login wall, "restricted", "unusual traffic", or a timeout: that site locks for 24h. No retry. Check the account by hand. |
| Any other failure | That site stops for the day, logged in `ledger.json` |

| Site | Runs/day | Calls/day | Max items per call | Random wait between calls | Public guidance, for comparison |
|---|---|---|---|---|---|
| LinkedIn | 1 | 6 (2 search, 4 job-detail) | 50 | 25 to 60s | 30 to 50 searches/day on free accounts |
| X | 1 | 5 | 30 | 15 to 40s | about 50 searches per 15 min |
| Google | 2 | 5 | 20 | 60 to 120s | 3 to 5 per hour at the safe end |
| Reddit | 1 | 2 | 25 | 20 to 40s | n/a |
| Web (public news pages) | 1 | 6 | 3 whitelisted pages | 10 to 20s, plus 6 to 12s reading time | no account involved |

Scrolling: opencli's search commands take a `--limit` and return structured results; they expose no scroll control, so caps and waits are the protection. Not verified how each adapter loads results internally.

**Risk that the gates do not remove:** LinkedIn's user agreement prohibits extensions that scrape or automate the site, and X treats logged-in scraping as a gray area. Gates lower the odds of a flag; they do not make it compliant. The account at risk is Rahul's own. Zero-risk alternative for LinkedIn: a native daily job alert for "GTM Engineer, remote", read from Gmail.

Sources for the public numbers: PhantomBuster and Valley (LinkedIn limits), vayne.io and connectsafely (LinkedIn ToS, behaviour detection), unfollr and scrapfly (X), socialcrawl (Reddit block), Wikipedia "Search engine scraping" (Google), OpenCLI issue #2470 (its own pacing exists only for Xiaohongshu and Weibo). Most LinkedIn/X sources are vendors who sell automation: treat their numbers as optimistic.

## Files

- `radar.py`: the daily run. `sweep.py`: gated LinkedIn/X/Google/Reddit. `newsfeed.py`: funding RSS + gated news pages. `watchlist.py`: the poller. `gates.py`: the limits.
- `watchlist.json`: watched companies and the job ids already seen. `watch-ignore.json`: board keys confirmed as the wrong company (e.g. `ashby/atomic` is a Miami venture studio, not the funded supply-chain startup). Never re-added.
- `gtmpulse.py`: GTM Pulse feed.
- `ledger.json`: per-day usage and lockouts. `seen.json`: URLs already reported, so `new` means new. Both local state, not for git.
- `digests/`: one file per day.

## Known gaps

- Google search through opencli fails with "Navigation rejected" (2026-10-06). Not yet diagnosed; Google is skipped until it is.
- Board matching is by name guess. Wrong matches go into `watch-ignore.json` by hand.
- EU-Startups returned 0 rounds on its first gated read; check the next run's digest line "Funding sources".
- VC portfolio boards (Sequoia, GTMfund on Consider) reject plain API calls (CSRF), so they need the browser. a16z ignores the search parameter in its URL. Not wired in.
- Chrome extension is v1.0.21; v1.0.24 is out. Updating it is a manual step in Chrome. opencli CLI itself is on 1.8.8.
- No schedule and no alert yet: run by hand, read the digest by hand.
