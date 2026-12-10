# Continuation-family certificates

Exact finite proof inputs for Khai-Hoan Nguyen-Dang's 10 December 2026
continuation chapters. The verifier programs and three JSON certificate files
are copied unchanged from the supplied continuation package. They complement
the proofs and their cited literature; they do not replace the proofs of the
infinite parameter ranges or rerun the published prime-gap computation through
`4 × 10^18`.

Use Python 3.12 with the pinned exact-arithmetic dependency:

```bash
python -m pip install -r scripts/continuation_families/requirements.txt
python -B scripts/continuation_families/run_certificates.py
```

Run from the repository root, without Python's `-O` option. Assertions are
required, and the verifiers reject optimization mode. The runner checks these
nine required programs in order and stops on the first failure:

| Program | Finite proof inputs checked |
| --- | --- |
| `binomial/third_certificates.py` | Exact modular factors and group certificates for `6 ≤ n ≤ 150`, excluding `n = 10` |
| `binomial/exception10.py` | The exceptional sextic's integer resolvent and degree-six `PGL₂(5)` action |
| `binomial/smooth_pairs.py` | Complete smooth-pair lists from the Pell certificates |
| `binomial/two_blocks_certificate.py` | Rational analytic bounds and the finite even-index cases for the two-block obstruction |
| `gh/gh_verification.py` | Recursive endpoint primality certificates, explicit numerical inequalities, a discriminant obstruction, and exact coefficient checks |
| `gh/ternary_verify.py` | Modular, prime-chain, local, and exceptional-field certificates for the unshifted cubic-step family |
| `gh/ternary_shifted_verify.py` | Corresponding certificates for the shifted cubic-step family |
| `binomial/gh_prime_cubics_verify.py` | All 135 small order/residue pairs used in the folded-cubic proof |
| `gh/gh_prime_quartics_verify.py` | All 77 small order/residue pairs used in the folded-quartic proof |

The legacy cubic and quartic filenames contain `prime`; their theorems cover
every integer order `d ≥ 2`, not just prime orders. The JSON inputs are read
relative to the verifier files and need no downloads.

The optional diagnostic program `root/check_prime_sections.py` checks 700
prime-step and 200 dyadic discriminants by exact arithmetic. These 900 examples
support the displayed all-index formulas and are not finite proof substitutes.
Both continuous-integration workflows run them alongside the nine certificates:

```bash
python -B scripts/continuation_families/run_certificates.py --diagnostics
```

`render_manuscript.py` and `chapter_introductions.json` are the separate website
rendering inputs. This directory is retained in the repository only; its
programs, certificate JSON, manuscript sources, and paper downloads are not
copied into the published `dist` tree.

The [full replay output](verification-output.txt) and [run record](verification-results.json) retain the exact execution result and SHA-256 of each supplied verifier or certificate input.
