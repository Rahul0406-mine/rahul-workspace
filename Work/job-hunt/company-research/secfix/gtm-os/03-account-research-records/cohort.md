# Cohort and records, slice 3 (hypothetical test cohort)

Status: hypothetical diagnostic. These ten companies are not Secfix customers, prospects or competitors. They were chosen from public funding news (12 December 2026) because they are small European software companies with enterprise style buyers. Records are in `records.jsonl`; each field carries source, source date, data origin, evidence status and confidence. Review status is pending for all ten. Nothing was sent; no personal data kept.

| Id | Company | Country, city | Certificate status found | Sells to larger buyers | Size known | Why it matches or not |
| --- | --- | --- | --- | --- | --- | --- |
| C-001 | Atira | Germany, Munich | held (company claim) | yes | no | Disqualifier by its own statement; funding suggests past the small profile |
| C-002 | Atmen | Germany, Munich | held (company claim; trust page unreadable, not independently verified) | yes | about 11 people | Matches except the certificate claim: provisional disqualifier, same rule as Atira |
| C-003 | clarait | Germany, Leipzig | unknown | partial | no | German speaking, no public security statement: open candidate; funding and jobs page conflict |
| C-004 | Kickscale | Austria, Vienna | held (trust center) | not stated | no | Disqualifier; funding news is 19 months old |
| C-005 | Sipfront | Austria, Vienna | unknown | yes | no | Open candidate: telecom buyers, only GDPR and EU hosting stated |
| C-006 | reebuild | Austria, Vienna | unknown | not stated | no | Open candidate, weak: customers are construction firms |
| C-007 | Klarent | Switzerland, Zurich | held (company statement) | yes | no | Disqualifier |
| C-008 | Delta Labs | Switzerland, Zurich | unknown (built on the standard, status on request) | yes | no | Closest to the trigger situation; never recorded as uncertified |
| C-009 | Valuemize | Switzerland, Zurich | unknown (only its data centres are certified) | yes | 10 or more | Strong open candidate |
| C-010 | pretix | Germany | held (certificate offered; PDF not opened) | partial | no | Known disqualifier case used for the test set |

Reading the table: five records show a certificate stated by the company, five show no public statement. That split is what the public pages said, not a target. Size is known for only two companies: headcount is rarely published.

## What this does not prove
It does not show these are real buyers, that a stated certificate is valid (no certificate document was opened), or that "no public statement found" means no certificate. Headcount and region limits are guesses where sources are silent.
