# X pull test (free methods only, 2026-12-22)

No login, no cookies, no paid tools. Tested mainly on @itsalexvacca, @smartlead_ai and @clay.

## What worked

1. Profile and follower count (FxTwitter, a free third-party endpoint):
   `curl -A "<browser user agent>" https://api.fxtwitter.com/clay`
2. Recent posts with likes, replies, reposts, bookmarks, views and dates (same service):
   `curl -A "<browser user agent>" "https://api.fxtwitter.com/2/profile/smartlead_ai/statuses?count=40"`
   About 19 posts per page. Add `&cursor=<cursor.bottom from the last reply>` for older pages. Some calls took 45 seconds or more.
3. Full X article (same service):
   `curl -A "<browser user agent>" https://api.fxtwitter.com/itsalexvacca/status/2107109623346139403`
   The `tweet.article` field gave the title, 288 text blocks (31,266 characters) and 8 media items.
4. X's own embed timeline:
   `curl -A "<browser user agent>" https://syndication.twitter.com/srv/timeline-profile/screen-name/clay`
   Posts are inside the `__NEXT_DATA__` script tag. The limit header says 30 requests per window.
   Warning: it is not reliably the latest. For @itsalexvacca it stopped at 2026-11-25 while FxTwitter showed 2026-12-22.
5. X's official embed text for one post:
   `curl -L "https://publish.twitter.com/oembed?url=https://x.com/itsalexvacca/status/2107109623346139403"`
   Returns a short quote block only, not the article.

## What blocked

| Method | Result |
|---|---|
| `cdn.syndication.twimg.com/tweet-result?id=...` | 403 Forbidden |
| api.vxtwitter.com | 403, Cloudflare check page (not bypassed) |
| nitter.net RSS | 410 Gone |
| yt-dlp on an article post | "Unsupported URL" |
| x.com with curl | 200 but empty shell, no data |
| x.com in a logged-out browser | Profile page showed no text |

## Limits to plan for

- FxTwitter is run by a third party. It can time out, return errors now and then, or stop working. Save what you pull.
- How far back the profile endpoint goes was not tested.
- Video posts were not tested.

## Suggested way to deep pull (not run)

Page through the FxTwitter profile endpoint per account, then call the single status endpoint for each post that has an article. Go slowly (a few calls at once at most).

## FIXED: Rahul's rules (only Rahul changes this section)

None yet.
