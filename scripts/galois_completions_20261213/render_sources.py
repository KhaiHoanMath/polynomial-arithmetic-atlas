#!/usr/bin/env python3
"""Reproduce four single-family notes without altering the supplied TeX originals."""
from __future__ import annotations
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'literature/manuscripts/2026-12-13-galois-completions'
OUTPUT = ROOT / 'content/named-updates/2026-12-13-galois-completions'
ARTICLES = {
    'chebyshev-even-residuals-all-powers': 'chebyshev_uniform_all_powers.tex',
    'chebyshev-odd-coefficients-all-powers': 'odd_coefficient_chebyshev_all_powers.tex',
    'meixner-2198-shapes-all-powers': 'meixner_complete_groups.tex',
    'yamamura-fixed-prime-groups': 'yamamura_fixed_primes.tex',
}
INTRO = {
    'chebyshev-even-residuals-all-powers': r'<p><strong>Exact scope.</strong> Over \(\mathbb Q\), every even index \(n\ge2\), both coefficient signs and every positive input power. Remove the factor \(Y-\varepsilon\) exactly when \(3\mid n\). The source includes the complete seed proof and the separate quadratic boundary.</p>',
    'chebyshev-odd-coefficients-all-powers': r'<p><strong>Read the all-degree theorem.</strong> <a href="#sec-all-three">Coefficient three in all degrees and powers</a> includes both signs and the separate linear and quadratic boundaries. The first theorem gives the wider coprime odd-coefficient range. In odd degree the arithmetic norm condition uses two quadratic conductors; the even-degree conductor-eight rule alone is insufficient.</p>',
    'meixner-2198-shapes-all-powers': r'<p><strong>Exact scope.</strong> The <a href="#sec-meixner-2198-shapes">2,198-shape theorem</a> covers every degree, every complex shift and both positive powers for each reduced \(a=A_0/B_0&gt;0\) with \(B_0(A_0+21B_0)\le1331\), including every integer shape from 1 through 1310. For arbitrary positive real shapes, the <a href="#sec-meixner-positive-completion">uniform theorem</a> states its shift, degree and parity conditions. The moving parameter is indeterminate. The reducible direct linear boundary is factored explicitly.</p>',
    'yamamura-fixed-prime-groups': r'<p><strong>Exact scope.</strong> These fixed-prime criteria prove \(S_n\) in unbounded degree classes. The unrestricted all-degree Galois question remains open. Finite harmonic trees are exhaustive proof inputs; finite discriminant examples have a separate diagnostic role.</p>',
}
UNTAGGED_EQUATIONS = {
    'eq:seed-ode': 'the parameter differential equation',
    'eq:seed-connection': 'the connection formula',
    'eq:seed-motion': 'the root-motion estimate',
    'eq:seed-trace': 'the trace identity',
    'eq:seed-concavity': 'the concavity bound',
    'eq:shift-forced': 'the forced-power identity',
}

def slugify(text):
    return re.sub(r'[^a-zA-Z0-9-]+', '-', text).strip('-')

def bibliography(text):
    match = re.search(r'\\begin\{thebibliography\}\{[^}]*\}([\s\S]*?)\\end\{thebibliography\}', text)
    if not match:
        return text
    items = re.split(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}', match[1])
    keys = set(items[1::2])
    converted = [r'\section*{References}', r'\begin{enumerate}']
    for key, body in zip(items[1::2], items[2::2]):
        converted.append(r'\item\hypertarget{ref-' + slugify(key) + r'}{} ' + body.strip())
    converted.append(r'\end{enumerate}')
    text = text[:match.start()] + '\n'.join(converted) + text[match.end():]
    def citation(m):
        cited = [key.strip() for key in m[2].split(',')]
        if any(key not in keys for key in cited):
            raise ValueError('Unknown citation: ' + m[0])
        links = [r'\hyperlink{ref-' + slugify(key) + '}{' + key + '}' for key in cited]
        return '[' + '; '.join(links) + (', ' + m[1] if m[1] else '') + ']'
    return re.sub(r'\\cite(?:\[([^\]]+)\])?\{([^}]+)\}', citation, text)

def source_numbering(text):
    """Retain the source's section/appendix and shared theorem counters.

    Pandoc reads theorem references but does not honor the section reset or
    LaTeX's appendix counter.  Number the headings and restore both labels
    and references from the source event order, rather than guessing from
    the rendered global counters.
    """
    if r'\newtheorem{theorem}{Theorem}[section]' not in text:
        return text, {}, []
    clean = re.sub(r'(?<!\\)%[^\n]*', lambda m: ' ' * len(m[0]), text)
    events = re.compile(r'\\(?P<appendix>appendix)\b|'
                        r'\\(?P<heading>section|subsection|subsubsection)(?P<star>\*)?\s*\{|'
                        r'\\begin\{(?P<theorem>theorem|lemma|corollary)\}|'
                        r'\\label\{(?P<label>[^}]+)\}')
    counters = [0, 0, 0]
    appendix = False
    theorem_counter = 0
    current = ''
    labels, theorem_numbers, insertions = {}, [], []
    for event in events.finditer(clean):
        if event['appendix']:
            appendix = True
            counters = [0, 0, 0]
        elif event['heading']:
            if event['star']:
                continue
            level = {'section': 0, 'subsection': 1, 'subsubsection': 2}[event['heading']]
            counters[level] += 1
            counters[level+1:] = [0] * (2-level)
            if level == 0:
                theorem_counter = 0
            base = chr(64+counters[0]) if appendix else str(counters[0])
            current = '.'.join([base] + [str(x) for x in counters[1:level+1]])
            prefix = ('Appendix ' if appendix and level == 0 else '') + current + '. '
            insertions.append((event.end(), prefix))
        elif event['theorem']:
            theorem_counter += 1
            base = chr(64+counters[0]) if appendix else str(counters[0])
            current = base + '.' + str(theorem_counter)
            theorem_numbers.append((event['theorem'].title(), current))
        else:
            labels[event['label']] = current
    for position, prefix in reversed(insertions):
        text = text[:position] + prefix + text[position:]
    return text, labels, theorem_numbers

def render(original, slug):
    source = bibliography(original)
    source, reference_names, theorem_numbers = source_numbering(source)
    source = re.sub(r'(\\\[\s*)(?=\[)', r'\1{}', source)
    result = subprocess.run(['pandoc', '-f', 'latex', '-t', 'html5', '--mathjax', '--wrap=none'],
                            input=source, text=True, check=True, capture_output=True)
    if result.stderr.strip():
        raise ValueError(slug + ': ' + result.stderr.strip())
    body = re.sub(r'<(/?)h([1-6])\b', lambda m: '<' + m[1] + 'h' + str(min(6, int(m[2])+1)), result.stdout)
    theorem_iterator = iter(theorem_numbers)
    def theorem_caption(m):
        expected, number = next(theorem_iterator)
        if expected != m[1]:
            raise ValueError('Theorem-order mismatch in ' + slug)
        return '<strong>' + expected + ' ' + number + '</strong>'
    if theorem_numbers:
        body, count = re.subn(r'<strong>(Theorem|Lemma|Corollary) \d+</strong>', theorem_caption, body)
        if count != len(theorem_numbers):
            raise ValueError('Missing theorem caption in ' + slug)
    equation_names, expressions = {}, []
    def math_span(m):
        tex = html.unescape(m[2])
        labels = re.findall(r'\\label\{([^}]+)\}', tex)
        tag = re.search(r'\\tag\{([^}]+)\}', tex)
        for key in labels:
            equation_names[key] = tag[1] if tag else 'equation ' + str(len(equation_names)+1)
        tex = re.sub(r'\\label\{[^}]+\}', '', tex)
        tex = re.sub(r'^(\\\[\s*)\{\}(?=\[)', r'\1', tex)
        tex = re.sub(r'\\text\{([^{}]*?)\\\((.*?)\\\)([^{}]*?)\}',
                     lambda x: r'\text{' + x[1] + '}' + x[2] + r'\text{' + x[3] + '}', tex)
        expressions.append({'display': m[1]=='display', 'tex': tex})
        anchors = ''.join('<span id="' + slugify(key) + '"></span>' for key in labels)
        return anchors + html.escape(tex, quote=False)
    body = re.sub(r'<span class="math (display|inline)">([\s\S]*?)</span>', math_span, body)
    def reference(m):
        key, label = html.unescape(m[2]), m[3]
        if key in equation_names:
            label = (UNTAGGED_EQUATIONS[key] if key in UNTAGGED_EQUATIONS
                     else '(' + html.escape(equation_names[key]) + ')')
        elif key in reference_names:
            label = reference_names[key]
        elif label.startswith('['):
            raise ValueError('Unresolved cross-reference ' + key + ' in ' + slug)
        return '<a href="#' + slugify(key) + '">' + label + '</a>'
    body = re.sub(r'<a href="#[^"]+" data-reference-type="([^"]+)" data-reference="([^"]+)">([\s\S]*?)</a>', reference, body)
    body = re.sub(r'(?:the ordinary differential equation|equation)\s*(<a href="#eq-[^"]+">the [^<]+</a>)', r'\1', body)
    body = re.sub(r'\b(id|href)="(#?)([^"\s]+)"',
                  lambda m: m[1]+'="'+m[2]+(slugify(m[3]) if m[1]=='id' or m[2] else m[3])+'"', body)
    body = re.sub(r' label="[^"]*"', '', body)
    if slug == 'chebyshev-even-residuals-all-powers':
        # The source uses paragraph headings directly below its sections.
        # Preserve their anchors and text while keeping the web outline nested.
        body = re.sub(r'<(/?)h5\b', r'<\1h3', body)
        source_url = ('https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/'
                      'blob/d0451a76d08672ade120fcb4f8977d7051752f11/'
                      'scripts/galois_iii/edited-proofs/odd_prime_norm_kummer.md')
        body = body.replace('href="' + source_url + '"',
                            'href="odd-prime-norm-radical-actions.html"')
        body = body.replace('>' + source_url + '</a>', '>Published proof note</a>')
    if slug == 'yamamura-fixed-prime-groups':
        for url in ('https://math.colgate.edu/~integers/z39/z39.pdf', 'https://emis.de/ft/52006'):
            body = body.replace(url, '<a href="' + url + '">' + url + '</a>')
    if re.search(r'\\(?:eqref|ref|label)\{', body) or 'data-reference=' in body or 'data-cites=' in body:
        raise ValueError('Unresolved TeX link in ' + slug)
    antecedent = ''
    if slug == 'chebyshev-odd-coefficients-all-powers':
        antecedent = ('<p><strong>Classical discriminant input.</strong> The discriminant identity (1.3) agrees with '
                      'Sawa–Uchida, <a href="https://doi.org/10.2969/jmsj/79877987">Corollary 3.4, equation (3.4)</a>, '
                      'after the monic change of variables. The additional arithmetic power classification is proved below.</p>')
    body = ('<!-- Reproducible source edition: citations and equation labels resolved. -->\n'
            '<aside class="named-scope-note">' + INTRO[slug] + antecedent + '</aside>\n<span id="' + slug + '-theorem"></span>\n' + body)
    anchors = re.findall(r'\bid="([^"]+)"', body)
    if len(set(anchors)) != len(anchors):
        raise ValueError('Duplicate anchor in ' + slug)
    for key in re.findall(r'href="#([^"]+)"', body):
        if key not in anchors:
            raise ValueError('Missing local anchor ' + key + ' in ' + slug)
    info = {'slug':slug, 'source':ARTICLES[slug],
            'source_sha256':hashlib.sha256(original.encode()).hexdigest(),
            'html_sha256':hashlib.sha256(body.encode()).hexdigest(),
            'expressions':len(expressions), 'display_expressions':sum(x['display'] for x in expressions),
            'expression_sha256':hashlib.sha256(json.dumps(expressions,ensure_ascii=False).encode()).hexdigest(),
            'anchors':len(anchors)}
    return body, info

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    OUTPUT.mkdir(parents=True,exist_ok=True)
    index=[]
    def output(path,text):
        if args.check:
            if not path.exists() or path.read_text()!=text:
                raise SystemExit('Rendered source differs: '+str(path.relative_to(ROOT)))
        else:
            path.write_text(text)
    for slug,filename in ARTICLES.items():
        body,info=render((SOURCE/filename).read_text(),slug)
        output(OUTPUT/(slug+'.html'),body)
        index.append(info)
    output(OUTPUT/'single-family-source-map.json',json.dumps(index,ensure_ascii=False,indent=2)+'\n')
    print(('Checked' if args.check else 'Rendered')+f' {len(index)} single-family notes; '+str(sum(x['expressions'] for x in index))+' mathematical expressions.')

if __name__=='__main__':
    main()
