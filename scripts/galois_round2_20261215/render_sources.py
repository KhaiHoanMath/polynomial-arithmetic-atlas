#!/usr/bin/env python3
"""Render separate family articles from the immutable factored-family dossier.

The common renderer preserves compiled source numbering and records ordered
mathematical expressions. This edition additionally resolves recursive local
inputs, refusing paths outside the retained source tree and input cycles.
"""
from pathlib import Path
import importlib.util
import re

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT / 'literature/manuscripts/2026-12-15-galois-round2'
spec = importlib.util.spec_from_file_location(
    'galois_round2_source_renderer', ROOT / 'scripts/galois_rounds34_20261213/render_sources.py')
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


def source_text(article):
    def expand(path, ancestors=()):
        path = path.resolve()
        if not path.is_relative_to(SOURCE.resolve()):
            raise ValueError('Nonlocal TeX input: ' + str(path))
        if path in ancestors:
            raise ValueError('Cyclic TeX input: ' + str(path))
        text = path.read_text()
        def include(match):
            relative = match[1] if match[1].endswith('.tex') else match[1] + '.tex'
            return expand(path.parent / relative, ancestors + (path,))
        return re.sub(r'\\input\{([^}]+)\}', include, text)
    return expand(SOURCE / article['source'])


renderer.HERE = HERE
renderer.SOURCE = SOURCE
renderer.OUTPUT = ROOT / 'content/named-updates/2026-12-15-galois-round2'
renderer.source_text = source_text
original_render = renderer.render


def render(article, numbering):
    body, record = original_render(article, numbering)
    normalizations = article.get('notationNormalizations', [])
    for correction in normalizations:
        before, after = correction['before'], correction['after']
        # This edition permits only this equivalent bracing of the field accent.
        if before not in (r'\bar\mathbb Q', r'\overline\mathbb Q') or after != r'\overline{\mathbb Q}':
            raise ValueError('Unsupported notation normalization')
        count = correction.get('occurrences', 1)
        if count < 1 or body.count(before) != count or not correction.get('reason'):
            raise ValueError('Notation normalization has an unexpected occurrence count')
        body = body.replace(before, after)
    if normalizations:
        record['notation_normalizations'] = normalizations
    body = re.sub(r'[ \t]+\n', '\n', body)
    record['html_sha256'] = renderer.digest(body)
    return body, record


renderer.render = render

if __name__ == '__main__':
    renderer.main()
