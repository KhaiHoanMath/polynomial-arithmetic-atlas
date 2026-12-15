#!/usr/bin/env python3
"""Reproduce four focused web notes from the immutable Littlewood manuscript.

The full manuscript is rendered once with its compiled section/theorem/equation
numbers, then split at source section boundaries. Cross-chapter references are
resolved explicitly. Complete source Sections 2, 3 and 4 and the two selected
consequences are retained, including every displayed and inline expression.
"""
from __future__ import annotations
import argparse
import hashlib
import html
import importlib.util
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT / 'literature/manuscripts/2026-12-14-factorization'
OUTPUT = ROOT / 'content/named-updates/2026-12-14-littlewood'
SOURCE_FILE = 'littlewood-submitted.tex'
spec = importlib.util.spec_from_file_location(
    'littlewood_common_renderer', ROOT / 'scripts/galois_rounds34_20261213/render_sources.py')
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)
renderer.SOURCE = SOURCE
renderer.HERE = HERE

FACTOR = 'littlewood-factor-reversal'
INERTIA = 'random-inertia-transpositions'
PRIMITIVE = 'random-primitivity-and-symmetric-groups'
FAMILY = 'littlewood-full-symmetric-groups'


def digest(s):
    return hashlib.sha256(s.encode() if isinstance(s, str) else s).hexdigest()


def expressions(s):
    return re.findall(r'\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]', html.unescape(s))


def heading_start(body, key):
    m = re.search(r'<h[2-6]\b[^>]*\bid="' + re.escape(key) + r'"[^>]*>', body)
    if not m:
        raise ValueError('Missing source heading: ' + key)
    return m.start()


def section(body, first, after):
    return body[heading_start(body, first):heading_start(body, after)].strip()


def environment(body, key):
    m = re.search(r'<div\b[^>]*\bid="' + re.escape(key) + r'"[^>]*>[\s\S]*?</div>', body)
    if not m:
        raise ValueError('Missing source environment: ' + key)
    if m[0].count('<div') != 1:
        raise ValueError('Nested source environment needs an explicit parser: ' + key)
    return m[0]


def lead(slug, text):
    return ('<!-- Source-faithful chapter from littlewood-submitted.tex; original numbering retained. -->\n'
            '<aside class="named-scope-note"><p><strong>Exact scope.</strong> ' + text + '</p>'
            '<p><strong>Author.</strong> Khai-Hoan Nguyen-Dang. The full proof is retained below. '
            'Its cited inputs and quantifier ranges were independently checked on 14 December 2026. '
            'The proof does not assume a common zero-free half-plane for Dedekind zeta functions.</p></aside>\n'
            '<span id="' + slug + '-theorem"></span>\n')


def bibliography(body):
    tail = body[heading_start(body, 'references'):]
    match = re.search(r'<ol>([\s\S]*?)</ol>', tail)
    if not match:
        raise ValueError('Missing ordered bibliography')
    items = []
    for item in re.findall(r'<li>[\s\S]*?</li>', match[1]):
        key = re.search(r'\bid="(ref-[^"]+)"', item)
        if not key:
            raise ValueError('Missing bibliography anchor')
        items.append((key[1], item))
    return items


def refresh_numbering(source):
    # The cached TeX bundle lacks needspace.sty and one Latin Modern bold
    # metric. These two temporary typography substitutions do not affect any
    # mathematical token or counter. The web rendering always uses the original.
    temporary = source.replace(
        r'\usepackage{xcolor,needspace}',
        r'\usepackage{xcolor}' + '\n' + r'\newcommand{\Needspace}[1]{}')
    temporary = temporary.replace(
        r'\begin{document}',
        r'\renewcommand{\boldsymbol}[1]{#1}' + '\n' + r'\begin{document}')
    result = renderer.compile_numbering(temporary, 'littlewood-source-complete')
    numbers = {event['key']: event['number'] for event in result['events']}
    result['events'] = [dict(event, number=numbers[event['key']])
                        for event in renderer.numbered_events(source)]
    result['source_sha256'] = digest(source)
    result['counter_neutral_layout_adjustments'] = [
        'needspace package omitted and Needspace defined as a no-op in temporary numbering copy',
        'boldsymbol uses ordinary math font in temporary numbering copy because its bold metric is unavailable; all symbols and counters retained',
    ]
    return result


def edition(full):
    slices = {
        'counting': section(full, 'sec-counting', 'sec-ramification'),
        'inertia': section(full, 'sec-ramification', 'sec-primitive'),
        'primitivity': section(full, 'sec-primitive', 'sec-consequences'),
        'eisenstein': section(full, 'sec-eisenstein', 'sec-phase'),
        'phase': section(full, 'sec-phase', 'sec-rates'),
    }
    start = heading_start(full, 'general-coefficient-laws')
    stop = full.rfind('<div class="samepage">', start, full.index('id="thm-inertia-intro"'))
    if stop <= start:
        raise ValueError('Missing end of general-model context')
    general = full[start:stop].strip()
    if general.count('<div') != general.count('</div>'):
        raise ValueError('Unbalanced general-model context')
    main = environment(full, 'thm-main')
    inertia_main = environment(full, 'thm-inertia-intro')
    model_match = re.search(
        r'<span id="eq-model"></span>\\\[[\s\S]*?\\\]<span class="source-equation-number">[^<]+</span>', full)
    if not model_match:
        raise ValueError('Missing sign-model equation')
    sign_model = model_match[0]

    factor = lead(FACTOR, r'Independent fair signs, in every positive integer degree. The conclusion is '
                  r'\(\Pr(F_n\text{ reducible over }\mathbb Q)\le Cn^{-c}\). '
                  r'The degree is unrestricted, and the bound concerns probability over the coefficient signs.')
    factor += (r'<h2 id="littlewood-sign-model">The sign model</h2><p>Let '
               r'\(F_n(X)=X^n+\sum_{j=0}^{n-1}\varepsilon_jX^j\), where the '
               r'\(\varepsilon_j\) are independent fair signs. Write \(I_n\) for irreducibility over '
               r'\(\mathbb Q\). The <a href="' + FAMILY + r'.html">family theorem</a> combines '
               r'the proof below with the inertia and primitivity arguments to obtain '
               r'\(\Pr(\operatorname{Gal}(F_n/\mathbb Q)=S_n)\to1\).</p>' + '\n')
    factor += (r'<p>For a polynomial \(A\) of degree \(d\), write '
               r'\(A^*(X)=X^dA(X^{-1})\) for its reciprocal. When a formal degree is specified, '
               r'use that degree in the reversal. Put '
               r'\(\Sigma_n=1+X+\cdots+X^n\in\mathbb F_2[X]\). '
               r'Bars denote coefficientwise reduction modulo the indicated prime.</p>' + '\n')
    factor += slices['counting'] + '\n' + slices['phase'].replace('<h3 id="sec-phase">', '<h2 id="sec-phase">', 1).replace('5.2. Integer signals with the same Fourier magnitude</h3>', '5.2. Integer signals with the same Fourier magnitude</h2>', 1)

    inertia = lead(INERTIA, r'Independent integer coefficients with \(|\xi_j|\le H\), '
                   r'nonzero constant term, and maximum atom at most \(1-\eta\) for every interior coefficient. '
                   r'Here \(H\ge1\) and \(0<\eta\le1/2\) are fixed; the interior laws may vary with both '
                   r'the index and the degree. The theorem supplies a prime with discriminant valuation one '
                   r'and an inertia transposition.')
    inertia += '<h2 id="inertia-main-statement">The uniform statement</h2>\n' + inertia_main + '\n' + slices['inertia']

    primitive = lead(PRIMITIVE, r'Every fixed, nonconstant, finitely supported interior coefficient law '
                     r'on \(\mathbb Z\), with an independent nonzero constant coefficient bounded by the '
                     r'same fixed \(H\). Uniformly in the allowed constant-term law, '
                     r'\(\Pr(J_n\cap\{\Gamma_n\ne S_n\})=o(1)\), where \(J_n\) is irreducibility. '
                     r'The comparison itself does not assert asymptotic irreducibility for every such law.')
    primitive += (r'<p><strong>Galois-group convention.</strong> The group acts on the roots, and '
                  r'the event \(\Gamma_n=S_n\) includes separability with \(n\) distinct roots. '
                  r'Irreducibility is over \(\mathbb Q\).</p>' + '\n')
    primitive += general.replace('<h3 id="general-coefficient-laws">', '<h2 id="general-coefficient-laws">', 1).replace('1.1. General coefficient laws</h3>', '1.1. General coefficient laws</h2>', 1)
    primitive += (r'<p><strong>Binary source.</strong> Corollary 1.3 uses Theorem 1.1 of '
                  r'<a href="#ref-Kogler">Kogler’s 2026 preprint, version 2</a>, as an external '
                  r'irreducibility input. Its source version and hypotheses were checked; the present '
                  r'review does not supply a separate audit of that entire binary proof.</p>')
    primitive += '\n' + slices['primitivity'] + '\n' + slices['eisenstein'].replace('<h3 id="sec-eisenstein">', '<h2 id="sec-eisenstein">', 1).replace('5.1. A random Eisenstein family</h3>', '5.1. A random Eisenstein family</h2>', 1)
    primitive += (r'<h2 id="interval-law-corollary">Uniform laws on intervals</h2>'
                  r'<p>If the nonleading coefficients are uniform on a fixed interval of at least '
                  r'\(35\) consecutive integers, condition the constant coefficient to be nonzero. '
                  r'BSKK Theorem 1(a) gives irreducibility with probability tending to one. '
                  r'The comparison theorem therefore gives the full symmetric group with probability '
                  r'tending to one. This conclusion uses both results; see '
                  r'[<a href="#ref-BSKK">BSKK</a>, Theorem 1(a)] and '
                  r'<a href="#thm-general-reduction">Theorem 1.2</a>. '
                  r'<a href="#ref-BBK">Blachar–Breuillard–Kozma</a>, Corollary 1.2, already proves '
                  r'the full symmetric-group conclusion for fixed interval lengths greater than '
                  r'\(e^{12}\), with error \(O_\mu(1/\log n)\). The present deduction gives '
                  r'a qualitative full-group limit throughout the range of lengths at least \(35\). '
                  r'The fixed-endpoint binary corollary above uses Kogler’s separately proved binary '
                  r'irreducibility theorem, and the Eisenstein corollary has deterministic irreducibility.</p>')

    family = lead(FAMILY, r'Every positive integer degree in the independent fair-sign model over '
                  r'\(\mathbb Q\). Irreducibility has a polynomial error bound; the full symmetric-group '
                  r'limit is qualitative. Exceptional individual sign polynomials are not all irreducible.')
    family += (r'<h2 id="littlewood-family-statement">All-degree family theorem</h2>'
               r'<p>Take independent fair signs and put</p>' + '\n' + sign_model + '\n'
               r'<p>Write \(I_n\) for irreducibility over \(\mathbb Q\), and \(G_n\) for the '
               r'Galois group acting on the roots. The event \(G_n=S_n\) includes separability.</p>' + '\n' + main + '\n'
               r'<p>Multiplying a polynomial with \(n+1\) independent fair-sign coefficients by its '
               r'leading sign gives this monic model with the same roots and the same probability law '
               r'on the remaining signs.</p>'
               r'<h2 id="littlewood-family-proof">Complete deduction from the three proofs</h2>'
               r'<p>The <a href="' + FACTOR + r'.html#sec-counting">factor-reversal proof</a> shows that '
               r'every fixed balanced degree split occurs with exponentially small probability. '
               r'BSKK’s small-factor theorem excludes factors of degree at most \(\theta n\) with '
               r'probability \(1-O(n^{-c})\), for a fixed \(\theta>0\). Every reducible polynomial '
               r'either has such a small factor or has a balanced split. This proves '
               r'\(\Pr(I_n^c)\le Cn^{-c}\) through all degrees.</p>'
               r'<p>The <a href="' + INERTIA + r'.html#prop-transposition">inertia theorem</a>, with '
               r'\(H=1\) and \(\eta=1/2\), gives a transposition outside an event of probability '
               r'\(O(1/\log\log(n+3))\). The <a href="' + PRIMITIVE + r'.html#prop-primitive">'
               r'primitivity theorem</a> gives \(\Pr(I_n\text{ and }G_n\text{ imprimitive})=o(1)\).</p>'
               r'<p>A primitive permutation group containing a transposition is symmetric. To see this, '
               r'join the two points exchanged by each conjugate of that transposition. Connected components '
               r'form a block system. The graph has an edge, so primitivity makes it connected, and its '
               r'edge transpositions generate \(S_n\). Consequently</p>'
               r'\[\begin{aligned}\Pr(G_n\ne S_n)&\le\Pr(I_n^c)'
               r'+\Pr(I_n\text{ and }G_n\text{ imprimitive})\\'
               r'&\quad+\Pr(\text{no inertia transposition})=o(1).\end{aligned}\]'
               r'<p>This proves both parts of the family theorem. The shared '
               r'<a href="' + PRIMITIVE + r'.html#thm-general-reduction">comparison theorem</a> '
               r'assumes a fixed nonconstant law of finite support on the integers for the independent interior coefficients and an independent, uniformly bounded, nonzero constant term. For this larger class the comparison gives the full symmetric group with probability tending to one once '
               r'irreducibility is known to hold with probability tending to one.</p>'
               r'<h2 id="sec-rates">Rates, fields, and scope</h2>'
               r'<p>The proof gives a polynomial reducibility error, a '
               r'\(1/\log\log n\) inertia error, and a qualitative full-group limit. For each fixed '
               r'\(t\ge2\), the bounded-subfield argument has error '
               r'\(O(e^{-c_t\sqrt n/\log n})\). It keeps a possible exceptional zeta zero in '
               r'Chebotarev; no common zero-free half-plane is assumed.</p>'
               r'<p>Each root is an algebraic unit. On the full-group event, its root field has degree '
               r'\(n\), no proper intermediate field over \(\mathbb Q\), and normal closure of degree '
               r'\(n!\). These statements follow from the maximal point stabilizer '
               r'\(S_{n-1}<S_n\), with the degree-one case interpreted trivially.</p>'
               r'<p>The sharper parity-sensitive reducibility asymptotics in the '
               r'<a href="littlewood-all-degrees.html">cyclotomic refinement</a> retain their '
               r'explicit zero-free hypothesis. They are not needed for this unconditional family theorem. '
               r'The <a href="' + FACTOR + r'.html#sec-phase">integer phase-retrieval consequence</a> '
               r'has a separate exact statement and proof.</p>'
               r'<h2 id="littlewood-literature-context">Literature and review scope</h2>'
               r'<p>The sign factor-reversal argument is due to Khai-Hoan Nguyen-Dang in the supplied '
               r'manuscript. Its classical inputs and its relation to Kogler’s binary argument are credited '
               r'in the full proofs. <a href="#ref-BSKK">BSKK</a> supplies the small-factor and discrepancy/sieve theorems; '
               r'<a href="#ref-BV">Breuillard–Varjú</a> supplies an unconditional weighted root-count second moment; '
               r'<a href="#ref-PW">Pazuki–Widmer</a> supplies the integral-generator height bound; <a href="#ref-TZ">Thorner–Zaman</a> records '
               r'the unconditional effective Chebotarev and exceptional-zero estimates. '
               r'The earlier <a href="#ref-BSHKP">Bary-Soroker–Hokken–Kozma–Poonen</a> theorem remains the attributed '
               r'Newton-polygon result in special degrees.</p>'
               r'<p>The review checked the exact hypotheses, independent endpoint laws, repeated-factor '
               r'tails, all three block ranges, and the order of limits. Finite algebraic checks '
               r'supplement the proofs. This review is not a claim of a Lean formalization or external peer review.</p>')

    notes = {FACTOR: factor, INERTIA: inertia, PRIMITIVE: primitive, FAMILY: family}
    owners = {}
    for slug, body in notes.items():
        for key in re.findall(r'\bid="([^"]+)"', body):
            if key in owners:
                raise ValueError('Duplicate source ownership: ' + key)
            owners[key] = slug
    bib = bibliography(full)
    records = []
    for slug, body in notes.items():
        used = set(re.findall(r'href="#(ref-[^"]+)"', body))
        found = {key for key, _ in bib if key in used}
        if used != found:
            raise ValueError('Missing bibliography entries: ' + str(used - found))
        if used:
            body += '\n<h2 id="references">References cited in this chapter</h2>\n<ol>\n'
            body += '\n'.join(item for key, item in bib if key in used) + '\n</ol>\n'
        local = set(re.findall(r'\bid="([^"]+)"', body))
        def link(match):
            key = match[1]
            if key in local:
                return match[0]
            if key not in owners:
                raise ValueError(slug + ': no owner for source reference ' + key)
            return 'href="' + owners[key] + '.html#' + key + '"'
        body = re.sub(r'href="#([^"]+)"', link, body)
        # Source paragraph headings are siblings within a subsection.
        body = body.replace('<h5 ', '<h4 ').replace('</h5>', '</h4>')
        if any(ord(c) < 32 and c not in '\n\t\r' for c in body):
            raise ValueError('Control character in ' + slug)
        outside_math = re.sub(r'\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]', '', body)
        if r'\n' in outside_math:
            raise ValueError('Literal backslash-n outside mathematics in ' + slug)
        if re.search(r'\\(?:ref|eqref|label)\{', body):
            raise ValueError('Unresolved TeX reference in ' + slug)
        if len(re.findall(r'\bid="([^"]+)"', body)) != len(local):
            raise ValueError('Duplicate local anchor in ' + slug)
        notes[slug] = body + '\n'
        source_parts = {'counting': FACTOR, 'phase': FACTOR, 'inertia': INERTIA,
                        'primitivity': PRIMITIVE, 'eisenstein': PRIMITIVE}
        preserved = []
        for name, owner in source_parts.items():
            if owner != slug:
                continue
            original_math = expressions(slices[name])
            target_math = expressions(body)
            length = len(original_math)
            if not any(target_math[i:i + length] == original_math
                       for i in range(len(target_math) - length + 1)):
                raise ValueError('Ordered source mathematics not preserved: ' + name)
            preserved.append({'section': name, 'expressions': length,
                              'ordered_expression_sha256': digest(json.dumps(original_math, ensure_ascii=False))})
        records.append({'slug': slug, 'source': str((SOURCE / SOURCE_FILE).relative_to(ROOT)),
                        'html_sha256': digest(notes[slug]), 'expressions': len(expressions(body)),
                        'anchors': len(local), 'bibliography_entries': len(used),
                        'preserved_source_sections': preserved})
    return notes, records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--refresh-numbering', action='store_true')
    args = parser.parse_args()
    source = (SOURCE / SOURCE_FILE).read_text()
    cache_path = HERE / 'source-numbering.json'
    if args.refresh_numbering:
        cache_path.write_text(json.dumps(refresh_numbering(source), ensure_ascii=False, indent=2) + '\n')
    numbering = json.loads(cache_path.read_text())
    full, full_record = renderer.render(
        {'slug': 'littlewood-source-complete', 'source': SOURCE_FILE}, numbering)
    notes, records = edition(full)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    def write(path, content):
        if args.check:
            if not path.exists() or path.read_text() != content:
                raise ValueError('Source edition differs: ' + str(path.relative_to(ROOT)))
        else:
            path.write_text(content)
    for slug, body in notes.items():
        write(OUTPUT / (slug + '.html'), body)
        print(('Checked' if args.check else 'Rendered'), slug, len(expressions(body)), flush=True)
    record = {'source_sha256': digest(source), 'whole_source_render': full_record,
              'split_policy': 'Complete source Sections 2, 3, 4, 5.1 and 5.2 retained; global source numbering preserved; cross-note references resolved; family overview gives the complete deduction.',
              'notes': records}
    write(OUTPUT / 'source-map.json', json.dumps(record, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    main()
