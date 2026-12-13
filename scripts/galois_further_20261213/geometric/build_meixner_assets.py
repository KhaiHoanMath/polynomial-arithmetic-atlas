"""Build the two family-separated, explicitly scoped Atlas fragments."""
from pathlib import Path
from html.parser import HTMLParser
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent


def render(markdown):
    html = subprocess.run(
        ["pandoc", "--from=markdown+tex_math_single_backslash", "--to=html5", "--mathjax"],
        input=markdown, text=True, capture_output=True, check=True).stdout
    return re.sub(r'<span\s+class="math (?:inline|display)">([\s\S]*?)</span>', r'\1', html)


class Identifiers(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])


sources = [
    {"label": "Atlas, Meixner: 2,198 rational shapes and both parameter conventions",
     "url": "https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/meixner-2198-shapes-all-powers.html",
     "scope": "Concurrent upstream theorem already covers the geometric Meixner scopes. The retained note gives a parallel proof and explicit rational arithmetic evaluation; the Pollaczek statement is a credited corollary."},
    {"label": "NIST DLMF, Meixner and Meixner–Pollaczek definitions",
     "url": "https://dlmf.nist.gov/18.20",
     "scope": "Equations 18.20.7 and 18.20.10 give the finite hypergeometric normalizations and their exact transformation."},
    {"label": "NIST DLMF, Hahn-class orthogonality",
     "url": "https://dlmf.nist.gov/18.19",
     "scope": "The positive Meixner–Pollaczek measure proves simplicity at the fiber p=1/2."},
    {"label": "Jonathan Sondow, Ramanujan Primes and Bertrand's Postulate",
     "url": "https://arxiv.org/abs/0907.5232",
     "scope": "The author paper records R3=17 with the exact half-interval convention. The rational-shape completion is derived in the proof."},
    {"label": "Brian Conrad, Quadratic characters associated to quadratic fields",
     "url": "https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf",
     "scope": "Exact quadratic conductors and cyclotomic characters used to evaluate all rational radical constants."},
]

scope = (r"\(n\le20\), or \(\gcd(n,d,2)=1\), or \(a\in\mathcal A_{182}\), "
         r"where \(\mathcal A_{182}=\{u/v>0:(u,v)=1,\ u+20v\le110\}\). "
         r"Also included is \(a=u/v>0\) with \(n\ge21\), \(v\le n/2\), "
         r"and \(4(u+(n-1)v)<n^2\).")

meixner = {
    "id": "meixner-distinguished-powers",
    "title": "Meixner: parallel proof and explicit arithmetic constants",
    "definition": (r"\(Q_{n,a}(AX^d+B,p(t))\), with "
                   r"\(Q_{n,a}(Y,p)=\sum_{j=0}^n\binom njY^{\underline j}(a+j)_{n-j}p^{n-j}\), "
                   r"\(a>0\), \(AD\ne0\), \(B\in\{0,-a\}\), \(n\ge2,d,b\ge1\), "
                   r"and either \(p=Dt^b\) or \(p=Dt^b/(Dt^b-1)\). Require at least one of " + scope),
    "field": r"\(\mathbb C(t)\); \(\mathbb Q(t)\) for rational \(a,A,D\).",
    "topic": "Orthogonal polynomials",
    "insertBefore": "meixner-fixed-shape-coordinate-powers",
    "outcome": "Irreducible in stated scope",
    "irreducibility": r"Irreducible of degree \(nd\) for every displayed choice. The linked proof also completely factors the separate linear-index binomial boundary.",
    "galois": (r"Exact geometric group \(\{(v,\sigma)\in C_d^n\rtimes S_n:\sum v_i=0\pmod J\}\). "
               r"Here \(J=\gcd(d,n)\), except at the direct origin \(B=0,p=Dt^b\), where \(J=\gcd(d,bn)\). "
               r"The exact rational constant field is \(\mathbb Q(\zeta_d,\kappa^{1/J})\), with the explicit norm constant in the proof. "
               r"A complete rational-radical degree table and Kronecker character give every arithmetic root permutation and its exact order."),
    "note": ("The Wronskian obstruction excludes every odd perfect-power fiber. Eight exact symbolic square-fiber certificates complete degrees 6 through 20; "
             "a rational upper-half-prime lemma completes all degrees for 182 rational shapes, including every integer shape 1 through 90. "
             "The broader fixed-complex-shape record remains partial."),
    "sections": [
        {"id": "meixner-distinguished-shift-odd-powers-theorem", "title": "Exact scope and groups"},
        {"id": "meixner-odd-fiber-wronskian", "title": "Every odd perfect-power obstruction"},
        {"id": "meixner-square-certificates", "title": "Exact square-fiber certificates"},
        {"id": "meixner-rational-shape-completion", "title": "Every degree for 182 rational shapes"},
        {"id": "meixner-rational-constants", "title": "Fully evaluated arithmetic constants"},
    ],
}

pollaczek = {
    "id": "meixner-pollaczek-distinguished-powers",
    "title": "Meixner–Pollaczek distinguished shifts: exact norm-index groups",
    "definition": (r"\(P_n^{(\lambda)}(i(AX^d\pm\lambda);T^b)\), with "
                   r"\(T=e^{i\varphi}\) the indeterminate angular coordinate, \(\lambda>0\), \(A\ne0\), "
                   r"\(n,d,b\ge1\). Apply the following union of scope conditions with \(a=2\lambda\): " + scope),
    "field": r"\(\mathbb C(T)\); \(\mathbb Q(T)\) for rational \(\lambda,A\).",
    "topic": "Orthogonal polynomials",
    "insertBefore": "meixner-pollaczek-fixed-shape-coordinate-powers",
    "outcome": "Irreducible in stated scope",
    "irreducibility": r"Irreducible of degree \(nd\), including the linear index, for both displayed signs and every positive angular power.",
    "galois": (r"With \(J=\gcd(n,d)\), the geometric group is "
               r"\(\{(v,\sigma)\in C_d^n\rtimes S_n:\sum v_i=0\pmod J\}\), of order \(n!d^n/J\). "
               r"For rational data the exact constants are \(\mathbb Q(\zeta_d,\kappa^{1/J})\), "
               r"where \(\kappa=(-1)^n(2\lambda)_n/A^n\) for the plus sign and \((2\lambda)_n/A^n\) for the minus sign. "
               r"The explicit rational-radical table determines the entire arithmetic action and order."),
    "note": ("The exact terminating identity turns the two distinguished Pollaczek shifts into the two Meixner norm origins, "
             "with native parameter power 2b. The displayed imaginary-axis normalization has rational coefficients for rational data; "
             "no unnecessary constant i is adjoined. Other shifts retain the earlier theorem's scope."),
    "sections": [{"id": "meixner-pollaczek-distinguished-powers-theorem", "title": "Complete group and constant-field statement"}],
}


pollaczek_parent = {'id': 'meixner-pollaczek-fixed-shape-coordinate-powers', 'title': 'Meixner–Pollaczek at fixed shape under coordinate powers', 'galoisStatus': 'Partial', 'galois': 'For positive real shape, the linked theorem gives exact norm-index groups at the two distinguished shifts \\(\\pm i\\lambda\\) throughout its explicit parity and rational-shape scopes, with every input and angular power. For \\(J=\\gcd(n,d)\\), the geometric rotation condition is \\(\\sum v_i=0\\pmod J\\); the rational constant field and every arithmetic congruence are explicitly evaluated. This is a credited Meixner corollary. The encompassing arbitrary-complex-shape family remains outside a complete group classification.', 'sections': [{'id': 'meixner-pollaczek-distinguished-powers-theorem', 'title': 'Exact positive-shape distinguished-shift corollary'}], 'summary': 'The explicit positive-shape distinguished-shift scope is complete; arbitrary complex fixed shapes remain partial.', 'attribution': 'The existing family definition, irreducibility statement and original attribution are retained. The linked proof determines the explicitly stated proper subfamily; no historical-priority claim is made.', 'review': 'The complete proper-subscope proof was independently audited. The encompassing family retains partial Galois status, and its original definition and irreducibility conclusion are unchanged.', 'replaceReferences': False}

def build():
    main = (HERE / "meixner_odd_power_completion.md").read_text().split("\n", 1)[1].lstrip()
    # The full source retains the transfer for the combined research report;
    # the public Meixner chapter delegates that separate family to its own note.
    start = main.index("The exact terminating identity in the angular coordinate")
    end = main.index("## 8. Two explicit consequences")
    main = main[:start] + ("The separate [Meixner–Pollaczek note](meixner-pollaczek-distinguished-powers.html) "
                           "proves the exact transfer at both distinguished shifts.\n\n") + main[end:]
    main = main.replace("## 7. The linear boundary and the Pollaczek transfer", "## 7. The linear boundary")
    other = (HERE / "meixner_pollaczek_distinguished_powers.md").read_text().split("\n", 1)[1].lstrip()
    for entry, markdown in ((meixner, main), (pollaczek, other)):
        slug = entry["id"]
        html = render(markdown)
        (HERE / (slug + ".html")).write_text(html)
        entry.update(
            catalogueTitle=entry["title"], catalogueDefinition=entry["definition"],
            irreducibilityStatus="Proved", galoisStatus="Proved",
            summary=entry["galois"], archiveEarlierLinks=False,
            attribution="Credited application of the upstream 2,198-shape Meixner theorem and classical finite-series identity. The companion geometric proof overlaps concurrent upstream work; its rational arithmetic evaluation is retained explicitly. No historical-priority claim is made.",
            review="Independent proof audit passed for the Wronskian, saturated Kummer lattice, parameter transfer and arithmetic action. Every finite certificate was reconstructed exactly; diagnostics do not replace the uniform proof.")
        payload = {"proofFiles": [slug + ".html"], "summary": entry["galois"], "entries": [] if slug == "meixner-distinguished-powers" else [entry], "sources": sources}
        if slug == "meixner-distinguished-powers":
            payload["summary"] = "Parallel proof and explicit rational constant-field evaluation supporting the existing 2,198-shape and positive-shape Meixner classifications; no duplicate catalogue scope is added."
        if slug == "meixner-pollaczek-distinguished-powers":
            payload["entries"].append(pollaczek_parent)
        (HERE / (slug + ".json")).write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
        ids = Identifiers()
        ids.feed(html)
        assert all(section["id"] in ids.ids for section in entry["sections"])
        assert not re.search(r'class="math (?:inline|display)"', html)
    print("Built two family-separated proof fragments, one credited Pollaczek scope, and a Meixner proof/arithmetic supplement.")


if __name__ == "__main__":
    build()
