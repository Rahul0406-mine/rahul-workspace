# Validation report: <scope>

Date: <date from records.ps1 now>. Phase: <phase>. Plan: <plan path>.
Method: read only inventory of the live files, plus the checks named under each item. Nothing was changed during the inspection.

## How to read this report

- Every finding carries a class, a severity, its evidence (a path, a command and its output, or a log row) and a recommended correction.
- Classes: **confirmed defect** (checked and wrong today), **missing requirement** (something the rules need that does not exist), **design concern** (works, but the design will cause trouble), **unverified behavior** (could not be checked from files or a safe test), **improvement opportunity** (works, could be better).
- Severity: **high** (a rule Rahul relies on can fail silently, or work can be lost), **medium** (wrong or misleading, with a workaround), **low** (tidiness, wording).
- A check counts as passed only when it was actually run. Reading the instructions for a check is not a pass.

## Summary

<five to eight lines: the state in plain words, the count of findings per class and severity, the three findings that matter most>

## The ten baseline items

### 1. Inventory of relevant files
Evidence file: <path>. <what was counted, how many, anything surprising>

### 2. Purpose of each component
Evidence file: <path>. <components with no clear purpose, or two components with one purpose>

### 3. Entry points and dependencies
Evidence file: <path>. <what calls what; orphans; components that nothing calls>

### 4. Hook registrations and matchers
Evidence file: <path>. <every event, matcher, script and timeout; which can block>

### 5. Validators, tests and results
Evidence file: <path>. <each validator or test suite, whether it ran, its result>

### 6. Missing files and broken references
Evidence file: <path>. <count, the real ones, the false alarms and why>

### 7. Conflicting or outdated documents
Evidence file: <path>. <each pair that disagrees and which one matches what runs>

### 8. Rules documented but not enforced
Evidence file: <path>. <count by strength; the rules a hook could hold>

### 9. Controls enforced but not tested
Evidence file: <path>. <each control with no test>

### 10. Unknowns that static inspection cannot settle
<each unknown, why it cannot be settled, what test would settle it>

## Findings

| Number | Class | Severity | Finding | Evidence | Recommended correction |
| --- | --- | --- | --- | --- | --- |
| 1 | <class> | <severity> | <one line> | <path or command> | <one line> |

## Earlier observations checked

<each observation from the brief that was not yet confirmed, and what the check found: confirmed, not confirmed, or still unverified>

## Open decisions for Rahul

<each decision, the options, and the recommendation; one line each>

## Input for the next phase

<what the next phase should take from this report, in a short list>
