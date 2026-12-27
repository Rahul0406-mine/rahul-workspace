# Video list, pulled 2026-12-22

Every long video on the 67 channels, from their Videos and Live tabs. The rows are in `video-list.csv`, the counts per channel in `video-list-summary.csv`, the script in `scripts/list_videos.py`.

## FIXED: Rahul's rules (only Rahul changes this section)
- "tell vicky to pull the data and then push it to git" (Dec 22)
- "dont pull any yt videos yet" (still holds for captions, scripts and video files)

## Totals
| What | Count |
|---|---|
| Channels listed | 67 of 67, none failed |
| Long videos (over 3 minutes) in the past year | 2,841 |
| Of those, 3 to 8 minutes | 318 |
| Of those, from the Live tab | 179 |
| Channels with at least 5 long videos in the past year | 62 |
| Channels with fewer than 2 | @focalvc (0), @nathanlippi (1) |
| Rows in the list | 6,101 |

## How to read it
- **Dates are approximate, all of them.** YouTube shows "3 weeks ago" or "11 months ago" in a list. A date can be off by up to a week within a month, up to a month within the year, and up to a year beyond that. Videos marked "1 year ago" are all dated 2025-12-22, whatever their real date.
- **Past year** means YouTube calls it 11 months old or newer. That should match the 365-day line, but it is not checked against exact dates.
- **Views** are rounded by YouTube (2.3K is written as 2300). 174 rows have no views, left empty.
- **Kept:** everything YouTube puts under 2 years old, plus older videos where a channel has fewer than 20 long ones. That is wider than 14 months, because YouTube gives no finer date between 1 and 2 years. Videos of 3 minutes or less from the Videos tab are in the list too, but not in the counts.
- One row is an announced live stream with no date, length or views yet.

## Not done
- **Exact dates near the one-year line.** About 100 videos sit next to it. YouTube refused the first single-video page ("confirm you're not a bot"), so none was read. No login or workaround was used.
- **Five random rows opened and compared.** Blocked for the same reason.

## Biggest misses against the estimates
Difference of 20 or more. The estimates were the last 30 days times 12 and could include Shorts. 15 channels had no number to compare.

| Channel | Estimate | Found |
|---|---|---|
| @exitfivemedia | 300 | 143 |
| @JoshDueckBiz | 96 | 45 |
| @TheSignal-club | 106 | 61 |
| @shivamguptab2b | 60 | 28 |
| @DavidWalkerDobson | 43 | 14 |
| @leadgenjay | 84 | 55 |
| @sabonagy | 84 | 55 |
| @30MPC | 84 | 64 |
| @heyreach | 48 | 28 |
| @JordanPlatten | 24 | 45 |
| @TaylorAHaren | 12 | 33 |
| @atishay-jain-hyperke | 36 | 59 |
| @GTM_now | 24 | 58 |
| @revopscoop | 48 | 95 |
| @deepline-gtm | 12 | 61 |
| @InstantlyAI | 96 | 181 |
