# Overfit check of the slice 4 fit labels (slice 6, rule version 2)

Status: hypothetical. This is a check, not a fix. It replaces the first version, which suggested adding more companies; that suggestion is removed because it conflicts with the plan (the cohort stays ten).

## Short answer
The slice 4 labels are at risk of overfitting the ten, and the ten cannot show whether they are right. The expected good (Delta Labs, Valuemize) and expected bad (pretix, Atira) companies came from the same research the rules were written beside, so passing tests confirm that the rules reproduce what the author already believed. They are not independent validation.

## Evidence
1. Same data, same author. The fit rules were drafted after the cohort and its records existed, and the dry run used the same ten. Rules were changed after a seen case twice: Atmen now follows Atira, and Klarent was moved from no fit to an unverified certificate claim after review. A rule adjusted to seen cases is the usual way a small cohort gets fitted.
2. Only two criteria do any work. The check leaves one criterion out at a time (forced to unknown, then the slice 4 class rule applied; run `python3 build_priority.py --ablation`):

| Criterion left out | Companies whose class changes | What happens |
| --- | --- | --- |
| Certificate | Atmen and Atira (no fit to no known objection), pretix (to partial), Kickscale (to cannot assess), Klarent (unverified certificate claim to no known objection) | All four no fit classes and the unverified claim depend on this one criterion |
| Region | Sipfront, Delta Labs, Valuemize, clarait (to cannot assess) | Region is a fit result for all ten, and weak evidence for all ten; it matters only because the class rule says unknown region means cannot assess |
| Sells to larger buyers | the same four (to cannot assess) | Same reason: the class rule needs it |
| Size | none | Known for 2 of 10, one only a lower bound |
| Segment | none | Unknown for all ten |

So the class rule is effectively "certificate stated, else larger buyer evidence". Size and segment never changed any class here, so their thresholds (50 and 500 people) have not been tested at all.
3. The cohort is biased. Companies came from funding news, and five of ten state a certificate. The class counts (3 no known objection, 1 partial, 1 cannot assess, 1 unverified certificate claim, 4 no fit) reflect that discovery path and mean nothing as a distribution.

## Remedy design (not run)
Add no companies. Instead, test the labels in two ways that use no new cohort data.
1. Independent blind classification of the ten. A second person, or a second model run that has not seen the fit rules, fit records or this report, receives only the draft profile text and the ten records (company facts as saved in slice 3) and assigns each company one of the five classes with a written reason. Their labels are compared with `fit.jsonl`; every disagreement is listed with both reasons and goes to Rahul. This is design only: it has not been run, and until it is run no claim of independent agreement is made. The classifier must not see the expected good and bad lists.
2. Synthetic edge cases on invented companies, labelled synthetic and never counted with the ten: a company with a certificate held but expired; one with a certificate in progress; two frameworks where only the second is held; a held claim with the page unreadable (must land in unverified, never no fit); a company with every criterion unknown (must be cannot assess); a size just at each threshold (49, 50, 500, 501 people); a country on the region border. Each case has its expected class written before the rules run.

Other steps: fill size and segment for the ten, which needs non public or paid data; and have a person outside the build review the labels (review status is pending everywhere).

## Limitation that stays
Even after both steps, ten companies chosen through funding news cannot show how the rules behave on a real market. The blind classification tests consistency with the profile, not that the profile is right, and synthetic cases test the rules' logic, not their business value.
