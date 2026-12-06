# Source-access and deployment follow-up

**6 December 2026**

All **617 distinct source URLs** in the published named-polynomial edition received a direct HTTP check. The [complete log](source-endpoints.json) preserves each URL, method, response and checking time. This checks endpoint responses, not the truth of a theorem or access to every paper's full text.

| Final observed response | URLs |
|:--|--:|
| HTTP 200 | 465 |
| Other HTTP 2xx | 14 |
| HTTP 403 | 106 |
| HTTP 502 or 503 | 22 |
| Timeout or no HTTP response | 10 |
| **Total** | **617** |

The initial scan used HEAD, with a GET fallback for the recorded unsupported or refused responses. One additional follow-up was necessary: the [Lübeck Conway-polynomial source](https://www.math.rwth-aachen.de/~Frank.Luebeck/data/ConwayPol/index.html?LANG=en) returned 404 to HEAD, but a direct GET returned HTTP 200 and the complete 14,227-byte page. The original HEAD outcome and successful follow-up are both retained. Its source URL was therefore retained.

The 138 refused, unavailable or timed-out direct requests are not classified as dead references. Earlier registry identifications and the primary-source comparisons in the mathematical audits retain their own scope. An HTTP 200 can be a landing page; an HTTP 202, 203 or 204 does not establish full-text access. The source directory therefore does not use endpoint status as a mathematical confidence score.

## Published edition

The [publication commit](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/commit/f0f92e490c510264f8835177570e5ecba85c9e6b) contains the catalogue, proof notes, contribution register and frozen verification archive. All 565 changed or added files were compared with their local Git hashes before the branch was updated.

The [Pages workflow](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/actions/runs/47672432805) passed its build, mathematical-example checks, catalogue interaction checks and live verification. The deployment check compared all **145 HTML pages**, **20 diagram SVGs**, CSS, JavaScript and **six authorized downloads** byte for byte. A second execution from the review workspace also passed. The [machine-readable deployment record](deployment-verification.json) gives the job identifiers and exact scope.

The live browser review checked the catalogue's independent status filters, URL state, source and authorship display, contribution navigation and the Heun proof anchor. The public catalogue was retained as the review page.

The additional [Chapter 40 structural audit](neighboring-moduli-audit.md) records a critical reading of the neighboring elliptic, Drinfeld, dynamical, Weber and Hessian arguments. It proposes no new status upgrade or historical-priority claim. These follow-up records supplement the frozen mathematical verification archive; they do not change its proofs, certificates or release hashes.
