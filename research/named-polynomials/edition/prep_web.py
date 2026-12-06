"""Convert the companion chapters to semantic HTML while retaining exact TeX for typesetting."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json, subprocess, re
base=Path(__file__).resolve().parent
out=base/'typeset'
def convert(text):
    result=subprocess.run(['pandoc','-f','markdown+tex_math_single_backslash','-t','html5','--mathjax','--wrap=none'],capture_output=True,text=True,input=text,check=True)
    return result.stdout
chapters=json.loads((out/'chapters.json').read_text())
def one(x):
    key,chapter=x
    # Keep plain hyperlinks copyable while preserving all proof explanations.
    rendered=convert(chapter['markdown'])
    # Pandoc heading IDs are local to a chapter. Prefix all such IDs and fragment links.
    rendered=re.sub(r'\b(id|href)="(#?)([^":/ ]+)"',lambda m:f'{m[1]}="{m[2]}proof-{key}--{m[3]}"' if (m[1]=='id' or m[2]) and not m[3].startswith('proof-') else m[0],rendered)
    return key,dict(title=chapter['title'],body=rendered,sections=chapter['sections'])
with ThreadPoolExecutor(max_workers=5) as p:
    fragments=dict(p.map(one,chapters.items()))
extra={k:convert((out/(k+'.md')).read_text()) for k in ['intro','attachments','status-summary']}
(out/'web-parts.json').write_text(json.dumps(dict(chapters=fragments,extra=extra),ensure_ascii=False))
