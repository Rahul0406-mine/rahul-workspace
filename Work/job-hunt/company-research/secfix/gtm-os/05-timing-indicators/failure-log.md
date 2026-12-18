# Failure log, slice 5

| What failed or was weak | Effect | Handling |
| --- | --- | --- |
| First build left a stray leading space on the unknown interpretation text, and the validation rejected ten records | Caught by the test, not by eye | Fixed in the builder; shows the validation works |
| Fixture seven (cosmetic edit) was expected to carry one flag but is also irrelevant | Test expectation was wrong, not the data | Expectation corrected to two flags |
| First freshness rule treated Atira's stated hiring plan as a listed role, giving "fresh, age 0" | A stated plan looked as fresh as a live role list | Hiring rule now covers listed open roles only; a plan has no rule |
| A draft note described pretix as an older self funded company | An invented company fact | Removed; the note now says only that slice 3 found no funding source |
| Technology change and leadership change were not searched in this run | Two of five signal types have rules but no data; the rules are placeholders | Stated in the run report; no records invented; no "not found" claimed for them |
| Several quotes come from search or fetch summaries, not page text read directly (Atira funding and hiring plan, Klarent careers, Delta Labs, Valuemize, reebuild, Sipfront) | Quote accuracy is one step removed | Each record names its quote origin; confidence stays medium or low |
| Event dates for seven funding rounds are the article date, not verified | The event could be earlier than the article | Basis says "assumed equal to the article date, not verified" |
| Atira: 15 employees in September (Fortune, via search summary) against 29 on 2026-10-31 (aggregator, via search summary) | Headcount unreliable | Recorded as conflicting, low confidence |
| clarait funding and jobs conflict inside their own sources | No usable date or role count | Both recorded as conflicting; no rule applied for funding |
| Four external career pages (Atmen, reebuild, Valuemize) and the pretix careers page were not read | Hiring signal missing for 4 of 10 | Recorded as not checked, not as no roles |
| The pretix documentation page shows an unlabelled December 11, 2026 | Could be a build date | Recorded as unverified, no event date |
| Search tool is US only and returned unrelated press releases for Klarent certification | No independent check of any certificate claim | Recorded as a baseline claim only |
| Only one observation date exists | A page change cannot truly be detected; most security signals are baselines | Stated in the rules and in each record |
| Relevance labels (candidate or not) are a guess by the builder | A different reader could label differently | Marked as a guess; flagged, not deleted |
| The cohort was found through funding news | Funding recency is partly an artefact of how companies were found | Stated in the run report; funding recency is never a buying signal |
| The review of slices 4 to 6 found the word fresh overstates three different things: a role listed on the observation day, a round dated from an article, and a page update stamp | A reader could take all three as equally certain, and could take a fresh signal as buying evidence | Labels split into five named results with a freshness group and a date kind; hiring reads currently listed at observation; Kickscale's stamp is marked content change not verified with the recheck flag kept; relevance candidate renamed hypothesized relevance; interpretations add "It is potential timing context only." |
| The interpretation text ran the hypothesis into the next sentence with no full stop (found by the reviewer, not by the tests) | Text ran the hypothesis straight into "This is not evidence" in every record written with the interpretation helper | The builder now adds the full stop; a test checks every found record |
| Shell redirects inside the guarded build folder were blocked once by the write guard | Three files had to be written by the file tool | No effect on content |
