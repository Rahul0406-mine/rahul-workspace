# 2026-09-29: Job-hunt tools setup (JobSpy, StaffSpy)

## Where it got to

Evaluated two repos Rahul pointed at (`speedyapply/JobSpy`, `cullenwatson/StaffSpy`) for company/posting research. Both verdicts: keep.

- **JobSpy**: scrapes job postings across LinkedIn, Indeed, Glassdoor, Google, ZipRecruiter in one call. No login, no account risk. Active (4,363 stars, last commit 2026-02-18). This is the primary tool for finding open GTM Engineer postings.
- **StaffSpy**: logs into a real LinkedIn account to scrape a company's staff (names, titles, guessed emails). Less active (339 stars, last commit 2025-06-17). Real account-ban risk, acknowledged in its own README. Rahul's call: keep it, but go slow, one account, not run back to back across companies.
- Both installed in an isolated venv (`.venv-jobtools/`, gitignored), not the machine's global Python.
- Documented in `.claude/TOOLS-REGISTRY.md` with the pacing rule written in as a standing note, not left in chat only.

## What I tried and ruled out

- First install went to the machine's global Python 3.10 and downgraded `numpy` to 1.26.3, breaking compatibility with `tensorflow-cpu` and `opencv-python` already installed there for unrelated work. Caught it, uninstalled both packages globally, restored `numpy>=2`, and reinstalled cleanly inside a dedicated venv instead.
- Did not clone either repo into `repos/`: they're tools to run, not GTM methodology to study, same reasoning as skipping n8n/firecrawl earlier.
- Did not run StaffSpy against any real target. It needs a specific ask from Rahul first, even though it sits in the autonomous zone, because the risk is to his actual LinkedIn account.

## What is still open

- No script has actually been run yet, only installed. First real use (a JobSpy pull for open GTM Engineer postings) is still ahead.
- Whether StaffSpy runs on Rahul's primary LinkedIn account or a secondary one was raised but not settled; he only confirmed "go slow," not which account.
- `.gitignore` updated to exclude `.venv-jobtools/` and `*.pkl` (StaffSpy's session-cookie file), not yet committed, git actions are Rahul's per `.claude/docs/git.md`.

**Goal-contribution:** built working tooling for the job-hunt engine's step 1 (find postings) and the hiring-side two-seat research (find who to write the playbook for). No posting pulled or playbook started yet.
