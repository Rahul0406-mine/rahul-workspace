# Handoff 00: judge the visual style library by eye

## 1. Header
- Task: look at the pictures in Rahul's visual style library and judge them. Round 0, 2026-12-23.
- Written by a Claude cloud session that made the picture sheets. A different session on Rahul's computer built the library, so this handoff relies on its README, HANDOFF.md and entry files. Previous handoff: none.
- Version under review: commit `dccca6a2c820e952c3126c6a52939a8143b72a40` on branch `content/style-library-sheets-2026-12-23`. Only this handoff was added after it.
- Audit type: full context. The auditor is ChatGPT. It reads and reports; it never edits or pushes. Method: `.claude/skills/handoff-audit/SKILL.md` and `Work/meta/chatgpt/auditor-guide.md`.

**Read this first**
1. This is a job for your eyes. Look at the 10 picture sheets: attached to this chat, or by the links in section 8.
2. Never judge a picture you did not see. Write "I could not see this". Do not judge from its name, its file name or the text in `index.md`.
3. Section 4 says what to return. Return that first, then what section 2 asks for.
4. The end of section 16 holds draft directions from Claude. Form your own shortlist before you read them, and do not open the library's own `HANDOFF.md` before that either, because it holds the same draft.

## 2. FIXED: audit protocol

Identical in every handoff. No agent changes it; only the owner does.

1. First fix every bug with status open in section 13, including bugs the worker logged in round 0, and show proof for each fix. For each bug marked disputed, weigh both sides and either confirm the fix or reopen the bug, with the reason; if it turns on something only the owner can decide, mark it awaiting owner and add it to section 16.
2. Check section 14 to make sure no rule in section 3 and no decision agreed in earlier rounds was dropped.
3. Then audit the current version for new bugs.
4. Try to fix every new bug you find.
5. Write the next handoff using this template. Copy sections 2 and 3 unchanged, except for changes the owner stated during this round, recorded as section 3 describes.

Don’t report bugs already in section 13, whatever their status; add new evidence to the existing entry instead. If you think an earlier fix is wrong, mark it disputed, give the reason, and don’t quietly undo it. If you think a fixed rule causes a problem, raise it in section 16 and keep following the rule.

Approved by the owner on Dec 20.

Owner note, Dec 22: where the auditor cannot edit files, "fix" means exact before and after text, applied by the session that ran the audit.

## 3. FIXED: owner rules for this task
| ID | Rule | Reason | Source and where recorded | Date |
|---|---|---|---|---|
| R1 | "I want you to curate all the art styles, all the photograph styles, all different kind of faous luts that people use, all kinds of design varialtiosn etc and then create a library with atleast 1 or 2 examples each. we are doing this because we will iterate them and then finalize our brand design and how we move forward" | In the rule | Rahul's words, library README | Dec 22 |
| R2 | The look is for my videos and articles on LinkedIn and X, where I want my name known in the GTM space. | In the rule | Library README, may not be his exact words | Dec 22 |
| R3 | "Don't choose the brand design." The choice is Rahul's | He decides | Library HANDOFF.md, may not be his exact words | Dec 22 |
| R4 | "Store images only when their license allows it (public domain, Creative Commons, free stock), with credit. For anything else, link to it. The repo is public." | The repo is public | Library HANDOFF.md, may not be his exact words | Dec 22 |
| R5 | "i think you need to put the real art stules also, like from painters like picaso and other painters who have their own style, using different tools, like oil paintig, pencil draing, drawing only things, drawing stcik figre peoepl etc like you have eliminated the real art from real artists [...] why havent you added japanese art called kintsugi" | The library leaned on digital art | Rahul's words, chat, shortened where marked | Dec 23 |
| R6 | "i also want chatgpt to judge the art library we have created. i also want it to be able to see things. so can you upload them in git so we can ask gpt to access and judge them." | In the rule | Rahul's words, chat | Dec 23 |
| R7 | The repo stays public: "keep it public, only that way chatgpt can view it" | ChatGPT must read it | Rahul's words, chat | Dec 22 |

## 4. Goal, done, and stopping rule
**Goal.** Rahul wants to become known in GTM (go-to-market: finding, reaching and winning customers) for work he has done. He posts videos and articles on LinkedIn and X, alone and often. This library is the set of looks he will choose his brand design from.

**Return these, in this order:**
1. **What you could see.** One line per sheet: seen, partly seen or not seen; opened from the chat or from a link; and one small visual detail from it that is not written in this handoff or in `index.md`. If you saw no sheet, stop here and ask Rahul to attach them.
2. **Judgment per sheet.** Which pictures show their style badly or wrongly, by number (such as 042a), what you see that is wrong, and what a right example would show. If a sheet has none, say so.
3. **Near duplicates.** Styles a viewer could not tell apart in a feed. For each pair or group: numbers, which one to keep, and why.
4. **Missing styles.** Only those that could matter for this goal. Leave out the sets already on their way (section 5, W3) and anything under "Left out" in the README unless you disagree with leaving it out.
5. **What fits one GTM person who posts often.** Judge four things from the pictures: readable at phone size, recognizable as one person's work after ten posts, quick to make again and again, and different from a normal GTM feed (section 6). Tie every reason to picture numbers.
6. **Shortlist of 5 to 8 to try first**, best first. A look may combine numbers, such as a layout, a palette, a photo treatment and a video style. For each: numbers, why, the biggest risk, and what to make first as a test. Then what to drop, with numbers. This is advice; the choice stays Rahul's (R3).
7. **Then your check of the open bugs in section 13, and any new ones**, as section 2 says.

**Done:** every one of the 181 styles was either looked at or named as not seen, and points 1 to 7 are answered.

**Stopping rule (skill default):** stop after one audit with no critical or major defect; minor fixes get one targeted recheck. Taste is not a defect: put it under points 2 to 6, not in the bug log.

## 5. Work items and live state
| ID | Name | Round | Version | Status | Waits on |
|---|---|---|---|---|---|
| W1 | The library: 181 styles, 287 pictures | 0 | commit in section 1 | first version done | this audit |
| W2 | The 10 picture sheets and `index.md` | 0 | commit in section 1 | done | this audit |
| W3 | Three more sets: artists with their own style, tools and materials (oil, pencil, stick figures), and Japanese and world traditions such as kintsugi | none | none | being made in another session, on its own branch | not part of this audit |

## 6. Background and terms
- **Found:** a real work or photo, public domain or Creative Commons. 119 of the 287.
- **Made by us:** built for this library with web page code. 106 of the 287, all in art, design and video. Most carry the same sample text, "Find the buying signal before you write the email", so that styles can be compared.
- **Our color look:** a color grade applied to the same two photos. 62 of the 287. The sheets show both photos before any look.
- **LUT:** a file that changes the colors of a video or photo in one step.
- **Numbers:** 001 to 181, one per style, given for the sheets. `a` and `b` are the first and second picture. A number never changes when sets are added.
- **What a GTM feed looks like today:** of 234 saved GTM post images, 54 are plain photos or selfies, 49 are dense infographics on white, and most of the rest are screenshots, dark software cards and text cards. Three are flat bold color cards and two are retro. Claude sorted them from small previews, so treat these as rough. Source: `feed-count/README.md`.

## 7. How the work was done
1. The library session listed styles, wrote an entry for each (how to recognize it, how it could look in a GTM post, effort from 1 to 5, an image prompt, a recipe with free tools), and found or made one or two pictures.
2. This session gave each style a number, sorted each group by family, and drew the sheets with `tools/sheets.py`. No picture is cropped. Sheets are close to square because chat apps shrink large pictures.
3. This session looked at every sheet for cut labels, empty places and pictures that do not match their name.

## 8. Where the work lives
Repository `Rahul0406-mine/rahul-workspace` (public), branch `content/style-library-sheets-2026-12-23`, fixed commit `dccca6a2c820e952c3126c6a52939a8143b72a40`.

**The sheets.** The direct link opens the picture alone. The GitHub page shows it inside GitHub.

| Sheet | Group | Styles | Pictures | Direct | GitHub |
|---|---|---|---|---|---|
| 1 | Art and illustration, part 1 of 2 | 001 to 030 | 38 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/01-art-1.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/01-art-1.jpg) |
| 2 | Art and illustration, part 2 of 2 | 031 to 044 | 28 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/02-art-2.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/02-art-2.jpg) |
| 3 | Photography, part 1 of 2 | 045 to 062 | 33 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/03-photo-1.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/03-photo-1.jpg) |
| 4 | Photography, part 2 of 2 | 063 to 080 | 35 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/04-photo-2.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/04-photo-2.jpg) |
| 5 | Film looks and color grades, part 1 of 2 | 081 to 095 | 30 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/05-color-1.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/05-color-1.jpg) |
| 6 | Film looks and color grades, part 2 of 2 | 096 to 111 | 32 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/06-color-2.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/06-color-2.jpg) |
| 7 | Graphic design, part 1 of 3 | 112 to 128 | 23 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/07-design-1.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/07-design-1.jpg) |
| 8 | Graphic design, part 2 of 3 | 129 to 146 | 26 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/08-design-2.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/08-design-2.jpg) |
| 9 | Graphic design, part 3 of 3 | 147 to 163 | 24 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/09-design-3.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/09-design-3.jpg) |
| 10 | Video and motion | 164 to 181 | 18 | [direct image](https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/10-video.jpg) | [GitHub page](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/10-video.jpg) |

**Attachments:** the same 10 JPG files. Rahul may attach them to the chat instead. Use the attached ones when they are there. If neither the attachments nor the links open as pictures, say so and stop.

**To look closer at one picture:** [index.md](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/index.md) has a direct link to each single picture, by number.

**Not available to you:** the video clips. They are kept out of git, so sheet 10 has one still from each.

**ChatGPT project Sources:** not compared with the repo before this audit. Use the repo files, not uploaded copies.

**Side effects:** none outside the library folder and this folder. The other session's branch was not touched.

## 9. The work under review
| File | What it is |
|---|---|
| [sheets/](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/sheets/) | The 10 sheets, `index.md`, and the numbers |
| [entries/](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/entries/) | All 181 styles as data, with license and source per picture |
| [images/](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/images/) | The single pictures |
| [README.md](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/README.md) | What the library holds, and what was left out |
| [feed-count/README.md](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/feed-count/README.md) | What GTM posts look like today |
| [tools/sheets.py](https://github.com/Rahul0406-mine/rahul-workspace/blob/dccca6a2c820e952c3126c6a52939a8143b72a40/Work/content-creation/style-library/tools/sheets.py) | Makes the sheets. Runs again for new sets |

## 10. Changes this round
None, original work.

## 11. Decisions and assumptions
- One group per sheet, families side by side, so near duplicates are easy to see (Claude).
- 10 sheets, 18 to 38 pictures each: fewer files to attach, against larger pictures (Claude).
- Images that are not free are linked in the entries and not shown, so some famous names are missing on purpose (R4).
- Claude has not written down its own view on near duplicates or wrong examples beyond B8, so that yours stays independent.
- Assumption: free tools and little time per post matter to Rahul. The effort scores come from Claude.

## 12. Verification and known limits
- By script: 181 styles and 287 pictures, each drawn once, no number used twice. Every direct link answers with a picture (297 checked: 10 sheets, 287 pictures).
- By eye, by the session that made them: all 10 sheets. No cut labels, no empty cells, no picture under a wrong name seen. No independent check was done.
- Not known: whether ChatGPT can open the pictures from GitHub.
- On a sheet a picture is roughly 240 to 550 pixels high, less after a chat app shrinks it. Use the single picture links for fine detail.
- Roll back: delete `sheets/`, `tools/sheets.py` and the README row.

Pre-audit check output, run against the library commit `3b3d141e`:

```
== pre-audit check 2026-12-22 for Work/content-creation/runs/style-library/handoffs/handoff-00.md ==
bug rows: 10
RESULT: pass
```

## 13. Bug log
| ID | Item | What is wrong | Kind | Severity | Found | Status | Fix or note | Checked by |
|---|---|---|---|---|---|---|---|---|
| B1 | W1 | 75 styles have only one picture: 31 design, 22 art, 18 video, 4 photo | work defect | minor | round 0, library session | open | Allowed by R1 ("atleast 1 or 2"), but weak where the one picture is made by us | none |
| B2 | W1 | 112b, the 1959 Basel poster by Armin Hofmann, is marked public domain on Wikimedia Commons, but he died in 2020 | work defect | major | round 0, library session | suspected | If in doubt, replace the picture with a link (R4) | none |
| B3 | W1 | 25 found pictures have leftover machine text or a cut-off end in their date, such as "1912 date QS:P571,+1912" (22 in art, 3 in design). Seen in surrealism, expressionism and cubism among others. Both pencil and charcoal pictures have no date | work defect | minor | round 0, both sessions | open | Data only, not visible on the sheets | none |
| B4 | W1 | The "used well by" facts and named examples come mostly from memory | work defect | minor | round 0, library session | open | Not checked online | none |
| B5 | W1 | The image prompts were never run in an image generator | work defect | minor | round 0, library session | open | Test the prompts of the shortlist first | none |
| B6 | W1 | 168 of 287 pictures are made by us and not real work: 65 design, 62 color, 23 art, 18 video. They show Claude's reading of the style | work defect | major | round 0, library session | open | Known limit. Point 2 in section 4 is meant to catch the ones that got it wrong | none |
| B7 | W1 | Real artists, drawing tools and traditions such as kintsugi were missing (R5) | work defect | major | round 0, Rahul | open | W3 is making them | none |
| B8 | W1 | Known weak examples: 042 has no free surrealist painting; 025b is a five dollar note; 054 is stage light, not studio; 066 is not extra wide; 055 shows no face; 074 is on black twice; color looks 081 to 111 are our approximations | work defect | minor | round 0, library session | open | Better examples wanted | none |
| B9 | W2 | Video styles are judged from one still. 172, 174 and 175 were caught mid-movement, so words are cut at the edge | work defect | minor | round 0, sheet session | open | The clips do not cut them. Movement cannot be judged here | none |
| B10 | W1 | The 18 clips are not in git, so the library's own `check.py` reports 18 missing files in a fresh copy although HANDOFF.md says all good | environment | minor | round 0, sheet session | open | Videos stay out of git on purpose; the check should accept the still | none |

## 14. Dropped-rules check
| Rule | Where it shows |
|---|---|
| R1 | 181 styles, one or two pictures each. Real artists and world traditions still missing, B7 |
| R2 | Section 4, point 5 |
| R3 | Section 4, point 6; no look is chosen anywhere |
| R4 | License and source per picture in `entries/`. Doubt on one, B2 |
| R5 | W3 and B7, not done yet |
| R6 | The sheets, section 8 |
| R7 | The repo is public; checked by opening the links without signing in |

## 15. Round result and next step
- Round 0 made the sheets and this handoff. Nothing was audited yet.
- Next step for the auditor: section 4, in order.
- Next step for whoever continues the work: check each finding against the picture, fix the wrong examples, then make the first test posts from the looks Rahul picks. Make sheets for W3 with `python3 tools/sheets.py --name real-art "FILE.json"`.

## 16. For the owner
- **Choice of looks:** Rahul's, after this audit. Not for the auditor to decide.
- **B2:** keep the 1959 poster, or replace it with a link?
- **Merge:** the branch has no pull request and is not merged. Rahul paused this work on Dec 23 while ChatGPT judges the library.

**Stop here until your own shortlist is written.**

Draft directions from Claude, not Rahul's choice. After your own shortlist, say in one line each where you agree or disagree:
1. Editorial magazine (136)
2. Newspaper front page (139)
3. Stipple portrait (009) with warm paper and ink (148)
4. Whiteboard doodle (007) or handwritten notebook (138)
5. Swiss International Style (112) with black, white and one signal color (147)
6. Neo-brutalism (116)
7. Risograph (020) or halftone (158)
8. Paper collage explainer (167) for video, with photomontage (019) for stills
