from pathlib import Path
import subprocess,sys,unicodedata,shutil
base=Path(__file__).resolve().parent
out=base/'typeset'
stem=sys.argv[1]
target={'catalog':'Named polynomial families','proofs':'Proofs and computations'}[stem]
subtitle={'catalog':'Irreducibility and Galois groups','proofs':'Companion to the named polynomial index'}[stem]
with (out/(stem+'-pandoc.log')).open('w') as log:
 subprocess.run(['pandoc',str(out/(stem+'.md')),'--from=markdown+tex_math_single_backslash','--standalone','--to=latex','--wrap=none','--table-of-contents','--toc-depth=1','--metadata','title='+target,'--metadata','subtitle='+subtitle,'--metadata','date=6 December 2026','--metadata','author=Khai-Hoan Nguyen-Dang','--variable','geometry:margin=24mm,headheight=15pt','--variable','papersize:a4','--variable','fontsize:10pt','--variable','mainfont:Latin Modern Roman','--variable','mathfont:Latin Modern Math','--variable','sansfont:Latin Modern Sans','--variable','monofont:Latin Modern Mono','--include-in-header',str(out/'header.tex'),'-o',str(out/(stem+'.tex'))],stderr=log,check=True)
# These glyphs have different coverage in Latin Modern's text and math faces.
tex_path=out/(stem+'.tex')
tex=tex_path.read_text().replace(r'\setminus',r'\mathbin{\backslash}')
for literal,code in {'σ':r'\texorpdfstring{\ensuremath{\sigma}}{sigma}','φ':r'\texorpdfstring{\ensuremath{\varphi}}{phi}','θ':r'\texorpdfstring{\ensuremath{\theta}}{theta}','₀':r'\textsubscript{0}','↦':r'\texorpdfstring{\ensuremath{\mapsto}}{maps to}','ⁿ':r'\textsuperscript{n}','⁶':r'\textsuperscript{6}','≤':r'\ensuremath{\leq}','⋯':r'\ensuremath{\cdots}','∎':r'\ensuremath{\blacksquare}','₈':r'\textsubscript{8}','₂':r'\textsubscript{2}','𝜖':r'\ensuremath{\varepsilon}'}.items():
 tex=tex.replace(literal,code)
for glyphs,command in [('⁰¹²³⁴⁵⁶⁷⁸⁹','textsuperscript'),('₀₁₂₃₄₅₆₇₈₉','textsubscript')]:
 for digit,glyph in enumerate(glyphs):
  tex=tex.replace(glyph,'\\texorpdfstring{\\'+command+'{'+str(digit)+'}}{'+str(digit)+'}')
tex=tex.replace(r'\epsilon',r'\varepsilon')
# Text headings and notes may contain Greek letters outside math delimiters.
for literal,command,name in [('ζ',r'\zeta','zeta'),('γ',r'\gamma','gamma')]:
 tex=tex.replace(literal,r'\texorpdfstring{\ensuremath{'+command+'}}{'+name+'}')
# Allow a line break between elements of unusually long tabular index lists.
import re
tex=re.sub(r'\\\(([0-9]+(?:,[0-9]+){8,})\\\)',lambda m: r'\(' + m.group(1).replace(',', r',\allowbreak ') +r'\)', tex)
# Reserve space before a heading, outside titlesec's formatting box.
tex=re.sub(r'(?m)^(\\(?:sub)?section(?:\*)?\{)',lambda m:r'\Needspace{8\baselineskip}'+'\n'+m.group(1),tex)
tex_path.write_text(unicodedata.normalize("NFC",tex))
engine=shutil.which('xelatex')
if not engine:raise SystemExit('Install a local XeLaTeX engine to build the public PDFs.')
with (out/(stem+'-engine.log')).open('w') as log:
 for attempt in range(3):
  r=subprocess.run([engine,'-no-shell-escape','-interaction=nonstopmode','-halt-on-error',stem+'.tex'],cwd=out,stdout=log,stderr=subprocess.STDOUT)
  if r.returncode:sys.exit(r.returncode)
print(stem,(out/(stem+'.pdf')).stat().st_size)

if stem=='proofs':
 import json
 labels={}
 aux=(out/'proofs.aux').read_text()
 for key,page in re.findall(r'\\newlabel\{(proof-[^}]+)\}\{\{[^}]*\}\{(\d+)\}',aux):
  labels[key]=int(page)
 chapters=json.loads((out/'chapters.json').read_text())
 for name,chapter in chapters.items():
  if 'proof-'+name not in labels:raise ValueError('Missing proof chapter in PDF: '+name)
  for part in chapter['sections'].values():
   if part['anchor'] not in labels:raise ValueError('Missing proof section in PDF: '+part['anchor'])
 (out/'chapter-pages.json').write_text(json.dumps(labels,indent=2))
