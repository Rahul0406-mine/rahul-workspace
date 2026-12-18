# Interface test with workflow 2

Test `interface test: every workflow 2 Company field exists` in `test_records.py` checks that each record has domain, name, country, size band, sells to larger companies, certificate status, segment and date checked, the Company fields in `../02-customer-relationship-system-design.md`. Passed for all ten records (`test-results.txt`). Result: segment is empty (`unknown`) in all ten because fit and segment are assigned in slice 4; the interface holds, the value waits.
