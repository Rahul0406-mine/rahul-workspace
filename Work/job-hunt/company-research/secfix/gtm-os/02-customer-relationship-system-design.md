# Workflow 2: customer relationship system design for Secfix (first small schema)

Status: hypothetical diagnostic, design only, nothing built. Reads workflow 1 (small companies, German speaking first). Secfix reportedly may already use a customer relationship tool and Clay (unconfirmed, research section 8), so this is a design for a sandbox, not a replacement of anything.

## Purpose

Give every later workflow (account research, signals, scoring, outreach drafts, intake) one place to write. Smallest set that supports the first end-to-end test.

## Objects

| Object | What it is | Key fields |
| --- | --- | --- |
| Company | A target firm | domain (identity), name, country, size band, sells to larger companies (yes/no/unknown), certificate status, segment, source, date checked |
| Person | A named contact at a company | company, role, source, consent status. Left empty in the first build: no personal data, no contact finding |
| Signal | One dated piece of buying evidence | company, type (funding, enterprise hiring, security hire, tender, news), source link, observed date, strength |
| Score | A ranking result with reasons | company, value, reasons, version of the rule, date |
| Draft | An outreach draft, never sent | company, signal used, text, status (draft only) |
| Interaction | An inbound reply or meeting, synthetic only | company, type, text, date |

## Lifecycle stages for a company

Listed, Researched, Signal seen, Scored, Draft ready, Reviewed by a human, Contacted (human action, outside the system), Replied, Meeting, Closed (won or lost, with reason), Disqualified (with reason).

## Rules

- Identity is the web domain. Subsidiaries stay separate unless a human merges them (matches the Secfix demonstration).
- Every signal needs a source link and a date; stale signals (older than a set age, to be chosen) do not raise a score.
- Every score stores its reasons and the rule version, so a result can be explained and replayed.
- Nothing moves to Contacted from inside the system.
- Free sandbox only: a local SQLite file or a spreadsheet. Candidate free customer relationship tools are not checked yet.

## Open choices for Rahul

1. Sandbox: SQLite (matches the existing demonstration code) or a spreadsheet to start?
2. Staleness limit for signals (suggest 6 months, a guess).
3. Is the Person object left empty in the first build, as drafted?

## What this does not prove

It is a design from the profile and the posting's wording; it was not tested against Secfix's real setup.
