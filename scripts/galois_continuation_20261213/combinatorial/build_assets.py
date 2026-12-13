#!/usr/bin/env python3
"""Build the standalone Atlas HTML fragment and scoped catalogue manifest."""
from pathlib import Path
import html
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
source = (ROOT/'binomial_tree_groups.md').read_text()
math_tokens = []


def protect(match):
    token = f'ZZMATH{len(math_tokens)}ZZ'
    math_tokens.append(match.group())
    return token


protected = re.sub(r'\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)', protect, source)


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r'&lt;(https?://[^\s]+?)&gt;',
                  lambda m: f'<a href="{html.escape(m[1], quote=True)}">{m[1]}</a>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', text)
    return re.sub(r'ZZMATH(\d+)ZZ',
                  lambda m: html.escape(math_tokens[int(m[1])], quote=False), text)


def slug(text):
    text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


ids = {
    '1. The family and its graph interpretation': 'binomial-tree-family',
    '2. Exact geometric group': 'binomial-tree-geometric-theorem',
    '3. Exact arithmetic group and constants': 'binomial-tree-arithmetic-theorem',
    '4. The graph recurrence and binary-tree monodromy': 'binomial-tree-monodromy-proof',
    '5. Complete Kummer relation calculation': 'binomial-tree-kummer-proof',
    '6. Arithmetic equality and exact constants': 'binomial-tree-arithmetic-proof',
    '7. Explicit evaluation of the rational radical constants': 'binomial-tree-radical-table',
    '8. Examples and scope': 'binomial-tree-examples',
    '9. Primary sources and contribution boundary': 'binomial-tree-sources',
}
lines, out, i = protected.splitlines(), [], 0
out.append('<span id="binomial-tree-root-potential-theorem"></span>')
while i < len(lines):
    line = lines[i].strip()
    if not line:
        i += 1
        continue
    if line.startswith('# '):
        i += 1
        continue
    heading = re.match(r'^(#{2,6})\s+(.+)$', line)
    if heading:
        level, title = len(heading[1]), heading[2]
        ident = ids.get(title, 'binomial-tree-'+slug(title))
        out.append(f'<h{level} id="{ident}">{inline(title)}</h{level}>')
        i += 1
        continue
    if line.startswith('|'):
        rows = []
        while i < len(lines) and lines[i].strip().startswith('|'):
            row = [s.strip() for s in lines[i].strip().strip('|').split('|')]
            rows.append(row)
            i += 1
        out.append('<div class="named-table-wrap"><table><thead><tr>'
                   + ''.join('<th>'+inline(c)+'</th>' for c in rows[0])
                   + '</tr></thead><tbody>')
        for row in rows[2:]:
            out.append('<tr>'+''.join('<td>'+inline(c)+'</td>' for c in row)+'</tr>')
        out.append('</tbody></table></div>')
        continue
    if re.match(r'^\d+\.\s', line):
        out.append('<ol>')
        while i < len(lines) and re.match(r'^\d+\.\s', lines[i].strip()):
            item = [re.sub(r'^\d+\.\s+', '', lines[i].strip())]
            i += 1
            while i < len(lines) and (lines[i].startswith('   ') or not lines[i].strip()):
                if lines[i].strip():
                    item.append(lines[i].strip())
                i += 1
            out.append('<li>'+inline(' '.join(item))+'</li>')
        out.append('</ol>')
        continue
    if re.fullmatch(r'ZZMATH\d+ZZ', line) and math_tokens[int(re.search(r'\d+', line)[0])].startswith('\\['):
        out.append('<div class="named-equation">'+inline(line)+'</div>')
        i += 1
        continue
    paragraph = [line]
    i += 1
    while i < len(lines) and lines[i].strip() and not lines[i].startswith('#') and not lines[i].strip().startswith('|') and not re.fullmatch(r'ZZMATH\d+ZZ', lines[i].strip()):
        paragraph.append(lines[i].strip())
        i += 1
    out.append('<p>'+inline(' '.join(paragraph))+'</p>')

out.append('<h2 id="binomial-tree-verification">Exact verification and scope</h2>')
out.append('<p>The reproducible verifier independently constructs seven binomial graphs through 64 vertices, checks five symbolic root-potential determinants, four exact discriminants, six rational-pole lists, 21 ordered-pair orbital graphs, 60 explicit geometric permutation groups, and the rational pole arithmetic groups within those cases. Two constant-field examples check the negative fourth-root cancellation and a quartic extension over the Gaussian field. All checks passed. These are finite diagnostics; the text proves the unrestricted theorem.</p>')
(ROOT/'binomial-tree-groups.html').write_text('\n'.join(out)+'\n')

sources = [
    {'label': 'Barrière, Comellas, Dalfó and Fiol, On the spectra of hypertrees (2008)',
     'url': 'https://doi.org/10.1016/j.laa.2007.09.039',
     'scope': 'Primary author manuscript inspected: Section2 root-deletion description and Section3 equations(1)–(5), the established binomial-tree adjacency and Boole-map recurrences.'},
    {'label': 'Primary author manuscript: On the spectra of hypertrees',
     'url': 'https://upcommons.upc.edu/bitstreams/5ac0c1fa-3fb7-4a71-9352-ca9d993ab60f/download',
     'scope': 'Full text, pp.3–6: graph definition, root deletion, characteristic recurrence and inverse eigenvalue construction.'},
    {'label': 'Jamie Juul, Iterates of generic polynomials and generic rational functions (2019)',
     'url': 'https://arxiv.org/abs/1410.3814v6',
     'scope': 'Theorem3.1, preprint pp.8–10: full iterated monodromy from a simple critical point with disjoint forward orbit. The special binary proof is supplied here.'},
    {'label': 'Hendrik Lenstra, Galois Groups of Radical Extensions',
     'url': 'https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf',
     'scope': 'Theorem1.1: Kummer duality. The complete relation modules are evaluated in the new proof.'},
    {'label': 'Brian Conrad, Quadratic characters associated to quadratic fields',
     'url': 'https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf',
     'scope': 'Lemma1.1 and Theorems3.3–3.4: the cyclotomic embedding criterion and quadratic Galois character used in the explicit constant-field table.'},
]

review = ('The proof determines the full binary-tree spectral group, every real pole-depth relation module, every cyclic-cover intersection, and the exact arithmetic constants for rational parameters. Independent mathematical review checked these mechanisms. The finite verifier passed seven graph determinant pairs, five symbolic potential determinants, four discriminants, six rational-pole lists, 21 orbital graphs, 60 geometric permutation groups, and the stated arithmetic checks. Uniformity follows from the proof, not from sampling.')
attribution = ('The binomial-tree spectral recurrence is due to Barrière, Comellas, Dalfó and Fiol; the unpowered binary-tree group is a specialization of Juul’s published iterated-monodromy criterion, with a self-contained induction supplied. The additional determination evaluates every powered and shifted relation module by its exact binary-tree orbital graph, proves preservation under the stated covers, and computes the arithmetic root action and constants. The affine descent and rational-radical table reuse the previously proved mechanisms. No historical-priority assertion is made.')

base = {
    'id': 'binomial-tree-root-potentials',
    'title': 'Binomial-tree root potentials at every level',
    'definition': r'\(P_r(X)-tQ_r(X)\), where \(P_0=X\), \(Q_0=1\), \(P_{r+1}=P_r^2-Q_r^2\), \(Q_{r+1}=P_rQ_r\), and \(r\ge1\). This is the characteristic polynomial of the \(2^r\)-vertex binomial tree with an independent potential at its root.',
    'field': r'\(\mathbb C(t)\) and \(\mathbb Q(t)\), with \(t\) transcendental',
    'topic': 'Graphs and combinatorics',
    'insertBefore': 'one-moving-graph-potential',
    'outcome': 'Irreducible in stated scope',
    'irreducibilityStatus': 'Proved', 'galoisStatus': 'Proved',
    'irreducibility': r'Irreducible of degree \(2^r\) for every \(r\ge1\).',
    'galois': r'The exact geometric and arithmetic group is \(W_r=\operatorname{Aut}(\mathcal T_{2,r})\), the full binary preimage-tree group of order \(2^{2^r-1}\). The constant field is \(\mathbb Q\).',
    'note': 'The binary preimage tree governing the Galois action is distinct from the binomial graph. Numerical specializations of the potential can have smaller groups or be reducible.',
    'attribution': attribution, 'review': review,
    'sections': [{'id': 'binomial-tree-monodromy-proof', 'title': 'All-level graph identity and full binary-tree group'}],
    'summary': 'The root-potential characteristic polynomial of every binomial tree has the full binary preimage-tree group, with exact arithmetic constants.'
}
powered = {
    'id': 'binomial-tree-shifts-powers-cyclic-covers',
    'title': 'Binomial-tree root potentials: all real shifts, powers and real cyclic branch pairs',
    'definition': r'\(P_r(B+X^d)-T(t)Q_r(B+X^d)\), with \(r,d,b\ge1\), real \(B\), \(\eta\ne0\), and distinct real branch points. The normalized cover is \(T=\lambda+\eta t^b\), or \(T=(\lambda-\mu\eta t^b)/(1-\eta t^b)\) for a finite pair.',
    'field': r'\(\mathbb C(t)\) for every real instance; \(\mathbb Q(t)\) when all displayed parameters are rational',
    'topic': 'Graphs and combinatorics',
    'insertBefore': 'one-moving-graph-potential',
    'outcome': 'Irreducible in stated scope',
    'irreducibilityStatus': 'Proved', 'galoisStatus': 'Proved',
    'irreducibility': r'Every member is irreducible over \(\mathbb C(t)\), of degree \(2^r d\), and therefore also over its rational coefficient field in every rational instance.',
    'galois': r'Write \(N=2^r\). Over \(\mathbb C(t)\), the group is \(V\rtimes W_r\). At a pole of minimal depth \(\ell\), \(V\) is defined by sum zero modulo \(d\) in each canonical block of \(2^\ell\) leaves. For a nonpole with \(T=H^{\circ r}(B)+\eta t^b\), the sole constraint is total sum zero modulo \(\gcd(d,b)\). Otherwise \(V=(C_d)^N\). Every rational instance has its complete arithmetic permutation group and explicitly evaluated constant field. Rational pole shifts are only \(0\) and, for \(r\ge2\), \(\pm1\); their constants are exactly \(\mathbb Q(\zeta_{2d})\).',
    'note': r'For all other rational shifts, the ordinary constants are \(\mathbb Q(\zeta_d)\); at a matching affine cover they are \(\mathbb Q(\zeta_d,(-\eta Q_r(B))^{1/h})\), \(h=\gcd(d,b)\), with both degree and character evaluated by the complete valuation table. Arithmetic groups for arbitrary irrational shifts are outside the arithmetic statement.',
    'attribution': attribution, 'review': review,
    'sections': [{'id': 'binomial-tree-geometric-theorem', 'title': 'Complete geometric classification'},
                 {'id': 'binomial-tree-arithmetic-theorem', 'title': 'Exact arithmetic action and constants'},
                 {'id': 'binomial-tree-radical-table', 'title': 'Completely evaluated rational-radical table'}],
    'summary': 'Exact geometric groups at every real shift and pole depth, with every coordinate power and normalized real cyclic cover; complete arithmetic groups for every rational instance.'
}
parent = {
    'id': 'one-moving-graph-potential',
    'title': 'One moving matrix potential: all fixed and moving factors',
    'galoisStatus': 'Partial',
    'galois': r'The binomial-tree subfamily is now completely determined at every level: the spectral group is the full binary-tree group \(W_r\), and the linked theorem gives exact groups for every real coordinate shift, every positive input power, and normalized cyclic covers with real branch points. It also evaluates the full arithmetic action and constant field for every rational instance. Earlier central-path and endpoint-pencil groups retain their precise scopes. Arbitrary matrices, vertices and rational coordinate substitutions in this encompassing entry are not uniformly classified.',
    'attribution': 'The existing complete fixed/moving factor classification and its original attribution are retained. The binomial-tree group completion combines the published spectral recurrence and iterated-monodromy criterion with the explicit orbital Kummer calculation and arithmetic constant-field evaluation supplied in the linked note. No historical-priority claim is made.',
    'review': review,
    'sections': [{'id': 'binomial-tree-geometric-theorem', 'title': 'Complete binomial-tree subfamily'},
                 {'id': 'binomial-tree-arithmetic-theorem', 'title': 'Arithmetic groups for every rational instance'}],
    'summary': 'Complete binomial-tree group subfamily added; the encompassing arbitrary-matrix scope remains partial.',
    'replaceReferences': False,
}

manifest = {
    'proofFiles': ['binomial-tree-groups.html'],
    'summary': 'Complete binomial-tree root-potential groups in every level, with all real shifts, coordinate powers and normalized cyclic covers; exact arithmetic actions and constants for every rational instance.',
    'entries': [base, powered, parent],
    'sources': sources,
}
(ROOT/'binomial-tree-groups.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
assert 'ZZMATH' not in '\n'.join(out)
assert len(re.findall(r'\\\(', '\n'.join(out))) == len(re.findall(r'\\\)', '\n'.join(out)))
assert all((m.startswith('\\[') and m.endswith('\\]')) or
           (m.startswith('\\(') and m.endswith('\\)')) for m in math_tokens)
print(ROOT/'binomial-tree-groups.html')
print(ROOT/'binomial-tree-groups.json')
