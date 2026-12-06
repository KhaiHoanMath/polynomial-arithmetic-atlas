# Independent review of 6 December 2026

Start with `../../REVIEW-2026-12-06.md`. The canonical final mathematical text is in `../../proofs`; working audit reports below record the independent checks and source-access limits. `new-entries.md` lists all eighteen additions. `deliverable-validation.json` records the final counts and reader-file checksums. `previous-edition-checks.json` is historical and describes the original 461-entry edition.

## Replaying the new certificates

Run Python with assertions enabled. The Apéry and exceptional Coxeter–Narayana certificate replays use only the Python standard library:

```sh
python coverage/check_coxeter_narayana.py
python coverage/check_apery_certificates.py
```

The symbolic checks use SymPy; the Riley reductions and multinacci audit additionally use python-flint. The archived environment used python-flint 0.9.0. Run these in a working copy: some scripts regenerate their accompanying JSON certificate summaries.

```sh
python coverage/check_minus_one_identities.py
python coverage/check_dual_minus_one_hahn.py
python riley/verify_multiple_orthogonal.py
python riley/verify_goncarov_and_trace.py
python riley/verify_additional_families.py
python riley/verify_local_reductions.py 300 1000
python arithmetic/verify_arithmetic_audit.py
python arithmetic/verify_heun_eulerian_audit.py
python arithmetic/verify_elliptic_legendre_audit.py
python arithmetic/verify_multinacci_mignotte_audit.py
```

The prior bounded Fekete, logarithmic and sextic-binomial replays retain their scripts in the original `review/source-checks` and `review/watch` directories. Their scopes are stated in the final chapters and main review. `root` contains the additional replay logs. The proof of an infinite assertion is the written argument; checking finitely many symbolic identities or specializations does not replace that argument.

## Site revision

`pending-site-update.patch` is the prepared four-file editorial change. It has not been pushed. The repository was still public at the last metadata check; the user requested continuing the private document review after GitHub verification failed.
