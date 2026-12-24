# Defect log
Record only problems you actually find. After a fix, run `python -m pytest` again (regression check).

| # | Date | Steps to reproduce | Expected | Actual | Fix | Retest |
|---|---|---|---|---|---|---|
| 1 | 2026-12-24 | Send an array as JSON to PATCH /tickets/1 or PATCH /rules/High. | Return 400 for invalid request data. | The endpoint raised AttributeError and returned 500. | Validate parsed JSON as an object before reading fields. | `python -m pytest -q`: 16 passed |
| 2 | 2026-12-24 | POST /tickets with a null or non-string title and a valid priority. | Return 400; title must be a non-empty string. | Null or numeric titles could be accepted or coerced. | Require the title value to be a string and trim it. | `python -m pytest -q`: 16 passed |
| 3 | 2026-12-24 | Set resolved_at, then PATCH the ticket to Resolved more than once. | Preserve the original resolution timestamp. | Repeated resolutions could replace resolved_at with the new time. | Use COALESCE(resolved_at, CURRENT_TIMESTAMP) when resolving and clear resolved_at otherwise. | `python -m pytest -q`: 16 passed |
