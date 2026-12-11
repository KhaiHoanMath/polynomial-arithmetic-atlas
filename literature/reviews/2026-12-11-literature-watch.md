# Literature collection failure: diagnosis and targeted repair

Reviewed 11 December 2026. This operational review concerns the scheduled
literature collector, not the mathematical certificate jobs or the Pages build.

## Observed failure

[Run 48643395053](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/actions/runs/48643395053)
used commit `9a5ce068034fc02d11ca88ac07dc107479cc2aa0`. It started on
10 December 2026 at 20:44:27 UTC (11 December, 04:44:27 China Standard Time).
The GitHub job records and decoded logs were read directly.

The collection job succeeded, including all 62 existing offline tests,
checkpoint restoration, collection, validation, and artifact upload. The scan
reported 86 requests, 1,302 saved candidate records, and 29 source/query coverage
entries. It marked coverage incomplete. The persistence job successfully saved
the results to the isolated `literature-state` branch at 20:49:06 UTC, then
deliberately failed its final **Report incomplete source coverage** step. The
workflow's incomplete-coverage alarm operated as designed; candidate data were
not lost.

The persisted [coverage digest](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/blob/literature-state/digest.md)
had the matching scan time `2026-12-10T20:44:41Z` and recorded three problems:

| Observation | Diagnosis |
| --- | --- |
| Two Crossref DOI lookups returned HTTP 404 for `10.4230/LIPIcs.MFCS.2016.47` and `10.4230/LIPIcs.CCC.2026.20`; 48 of the 50 DOI checks completed. | These are valid Dagstuhl DOIs registered with DataCite. Sending them to the Crossref works lookup is a provider-classification error. |
| Crossref correction checks completed 9 records before HTTP 429 on the `10.2748/tmj/1178228289` correction query. Subsequent Crossref requests were skipped by the host cooldown. | The collector's 0.6-second minimum interval permits requests faster than the current public filter/query limit of one per second. This is a concrete pacing defect consistent with the observed 429; the logs do not establish whether shared runner traffic also contributed. |
| Two HAL queries recorded `URLError`; the third was skipped after repeated host failures. | Network/retrieval failures remain visible. The digest has no underlying reason text, so it does not establish a HAL outage or a malformed query. |

## Primary-source verification

Dagstuhl's [DOI metadata FAQ](https://submission.dagstuhl.de/documentation/faq/46)
and the same FAQ on its [LIPIcs series page](https://drops.dagstuhl.de/entities/series/LIPIcs)
state that its DOI metadata are registered with DataCite rather than Crossref.
The DOI Foundation's registration-agency endpoint was also checked directly for
each of the three `10.4230/` DOIs currently in the bibliography. All returned HTTP
200 with `RA: DataCite`:

- <https://doi.org/ra/10.4230/LIPIcs.MFCS.2016.47>
- <https://doi.org/ra/10.4230/LIPIcs.CCC.2026.20>
- <https://doi.org/ra/10.4230/LIPIcs.ISAAC.2026.59>

Crossref's [current access documentation](https://www.crossref.org/documentation/retrieve-metadata/rest-api/access-and-authentication/)
distinguishes public single-record lookups (five per second) from public
filter/query requests (one per second). Its [21 July 2026 announcement](https://community.crossref.org/t/refining-rest-api-limits-for-improved-stability-and-reliability/16137)
confirms that distinction. The collector supplies a descriptive User-Agent but
no contact email, so its requests use the public pool. A valid contact address
was not invented or added.

## Repair

`scripts/literature_watch.py` now includes `10.4230/` in its established
non-Crossref prefix list. Such identifiers are excluded from both Crossref DOI
lookups and Crossref correction queries and remain explicitly listed as
**not-covered** in the digest. This does not claim automatic DataCite update
coverage. It preserves the existing editorial follow-up requirement, and any
separately registered arXiv identifier continues to use the arXiv checks.

All requests to `api.crossref.org` now use a conservative 1.1-second minimum
interval. Sharing that interval between DOI lookups, correction filters, and
discovery queries is simpler and less error-prone than separate pacing buckets
for this small daily workload. The change adds at most 90 seconds of configured
spacing across the existing 180-request budget and remains within the
collector's existing fifteen-minute time budget.

The immediate host cooldown on HTTP 429, bounded retries, retained checkpoints,
separate state persistence, and final incomplete-coverage failure are unchanged.
The HAL errors are not suppressed. No workflow was manually rerun or dispatched
as part of this repair.

## Verification

`python scripts/test_literature_watch.py` passes all **64 tests**. Two new
regressions cover the observed defects:

- A mixed fixture includes the three real Dagstuhl identifiers and a Crossref
  fixture. It verifies that both valid Crossref checks still run, the Dagstuhl
  identifiers remain visibly outside coverage, and no successful-check timestamp
  is manufactured for them.
- A mocked clock with instantaneous responses verifies that successive Crossref
  lookup, correction-filter, and journal-query requests are separated by more
  than one second. Existing tests continue to verify immediate host cooldown
  after HTTP 429 and checkpoint preservation on partial failures.

This verifies the local repair. A later live scan can still report genuine
provider failures or backlog, and its result must be assessed from its own
coverage digest.

## First live run after the repair

[Run 48727439128](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/actions/runs/48727439128),
automatically triggered by commit `aa9258c2881533d9ee98ccea78928cf7ae0b041e`,
completed successfully on 11 December 2026 at 06:23:24 UTC (14:23:24 China
Standard Time). Both the collection and persistence jobs succeeded. The live
job passed all 64 tests and reported `complete: true`, **132 requests**,
**1,353 saved candidate records**, and 29 source/query coverage entries.

The matching [digest at state commit `f2ab3601679594d585fdc9fef57c2fbd5e28704a`](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/blob/f2ab3601679594d585fdc9fef57c2fbd5e28704a/digest.md)
has scan time `2026-12-11T06:20:08Z`. All 28 actively checked source/query entries
were `ok`, including Crossref discovery and journal searches, DOI metadata and
correction checks, and all three HAL queries. No failed or truncated source was
reported. The earlier HAL retrieval problem recovered without changes to its
queries or error handling, and the incomplete-coverage alarm was correctly
skipped for this completed scan.

The reference checks retain their rotating scope: this run checked **100 of
183** registered arXiv identifiers, **50 of 340** Crossref DOI metadata records,
and **50 of 340** Crossref correction lookups. It did not check every registered
reference in one run. The remaining coverage entry explicitly reports **21
non-Crossref DOIs as not-covered**, including the three Dagstuhl DataCite
identifiers; no automatic DataCite update coverage is claimed. Candidate
collection also remains separate from editorial verification of mathematical
claims. The successful live result verifies this run, without suppressing
alarms for any future provider failures.
