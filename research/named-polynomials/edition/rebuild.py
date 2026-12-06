"""Rebuild the authored HTML and PDF volumes from an extracted verification archive."""
import argparse
import json
import os
from pathlib import Path
import re
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory

edition=Path(__file__).resolve().parent
archive=edition.parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('format',choices=['html','pdf','all'])
parser.add_argument('--output',type=Path,default=archive/'rebuilt')
args=parser.parse_args()
destination=args.output.resolve()
destination.mkdir(parents=True,exist_ok=True)


def run(program,*other,**kwargs):
    subprocess.run([program,*map(str,other)],check=True,**kwargs)


def typeset(work, book, logs, stem):
    """Keep local compiler diagnostics even when typesetting fails."""
    try:
        run(sys.executable, work/'pdf_build.py', stem)
    finally:
        for suffix in ['-pandoc.log', '-engine.log', '.log', '.tex']:
            source = book/(stem+suffix)
            if source.exists():
                copyfile(source, logs/(stem+suffix))


run(sys.executable,edition/'refresh_catalogue.py')
logs=destination/'build-logs'
logs.mkdir(exist_ok=True)
with TemporaryDirectory(dir=destination) as temp:
    work=Path(temp)/'inputs'
    book=work/'typeset';book.mkdir(parents=True)
    for name in ['atlas-index.css','atlas-index.js','pdf_build.py','prep_web.py']:
        copyfile(edition/name,work/name)
    for source,target in [('families.json',work/'named-polynomial-data.json'),('sources.json',book/'source-directory.json'),('proof-navigation.json',book/'proof-navigation.json')]:
        copyfile(archive/'catalogue'/source,target)
    for src,dst in [('reading-the-index.md','intro.md'),('supplied-manuscripts.md','attachments.md')]:
        copyfile(archive/'proofs'/src,book/dst)
    for name in ['header.tex','status-summary.md']:
        copyfile(edition/name,book/name)
    chapters=json.loads((edition/'chapter-index.json').read_text())
    for key,chapter in chapters.items():
        manuscript=(archive/'proofs'/chapter.pop('file')).read_text()
        prefix='# '+chapter['title']+'\n\n'
        assert manuscript.startswith(prefix) and manuscript.endswith('\n')
        chapter['markdown']=manuscript[len(prefix):-1]
    (book/'chapters.json').write_text(json.dumps(chapters,ensure_ascii=False))
    if args.format in {'html','all'}:
        run(sys.executable,work/'prep_web.py')
        run('node',edition/'web.mjs',env={**os.environ,'POLYNOMIAL_ATLAS_BUILD_DIR':str(work)})
        copyfile(work.parent/'named-polynomial-index.html',destination/'named-polynomial-index.html')
        for name in ['web-stats.json','web-math-errors.json']:
            copyfile(book/name,logs/name)
        assert not json.loads((book/'web-math-errors.json').read_text()), 'Unrendered HTML mathematics'
    if args.format in {'pdf','all'}:
        intro=(edition/'proof-intro.md').read_text()
        (book/'proofs.md').write_text(intro+'\n\n'.join('# '+ch['title']+' {#proof-'+key+'}\n\n'+ch['markdown'] for key,ch in chapters.items()))
        typeset(work, book, logs, 'proofs')
        # PDF pagination depends on the installed engine and fonts.
        pages=json.loads((book/'chapter-pages.json').read_text())
        copyfile(book/'chapter-pages.json',archive/'catalogue'/'proof-pages.json')
        navigation=json.loads((book/'proof-navigation.json').read_text())
        lines=(edition/'catalogue.md').read_text().splitlines()
        ident=None
        for i,line in enumerate(lines):
            item=re.search(r'\{#item-([^}]+)\}$',line)
            if item:ident=item.group(1)
            if line.strip()=='**Proof companion**':
                links=navigation[ident]
                lines[i+1]=' · '.join('*'+q['title']+'*, p. '+str(pages[q['anchor']]) for q in links)+'.'
        (book/'catalog.md').write_text('\n'.join(lines)+'\n')
        typeset(work, book, logs, 'catalog')
        for src,label in [('proofs','proofs'),('catalog','catalogue')]:
            copyfile(book/(src+'.pdf'),destination/('named-polynomial-'+label+'.pdf'))
            for suffix in ['-pandoc.log','-engine.log','.log','.tex']:
                if (book/(src+suffix)).exists():
                    copyfile(book/(src+suffix),logs/(src+suffix))
        run(sys.executable,edition/'refresh_catalogue.py')
