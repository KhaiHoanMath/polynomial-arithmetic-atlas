#!/usr/bin/env python3
"""Render the retained TeX with references taken from an actual LaTeX compilation.

Originals are immutable. --refresh-numbering compiles instrumented temporary
copies whose extra labels do not change any counter. CI uses the resulting
source-hashed numbering record and re-renders with the pinned Pandoc version.
"""
from __future__ import annotations
import argparse
import hashlib
import html
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT/'literature/manuscripts/2026-12-13-rounds34'
OUTPUT = ROOT/'content/named-updates/2026-12-13-rounds34'
spec = importlib.util.spec_from_file_location('prior_source_renderer', ROOT/'scripts/galois_completions_20261213/render_sources.py')
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)

def digest(value):
    return hashlib.sha256(value.encode() if isinstance(value,str) else value).hexdigest()

def balanced(text, start):
    assert text[start]=='{'
    depth=1; i=start+1
    while depth:
        if text[i]=='\\': i+=2; continue
        if text[i]=='{': depth+=1
        elif text[i]=='}': depth-=1
        i+=1
    return text[start+1:i-1],i

def source_text(article):
    path=SOURCE/article['source']
    text=path.read_text()
    def include(m):
        relative=m[1] if m[1].endswith('.tex') else m[1]+'.tex'
        p=(path.parent/relative).resolve()
        if not p.is_relative_to(SOURCE.resolve()): raise ValueError('Nonlocal TeX input')
        return p.read_text()
    return re.sub(r'\\input\{([^}]+)\}',include,text)

def numbered_events(source):
    clean=re.sub(r'(?<!\\)%[^\n]*',lambda m:' '*len(m[0]),source)
    environments={m[1]:m[2] for m in re.finditer(r'\\newtheorem\{([^}]+)\}(?:\[[^\]]+\])?\{([^}]+)\}',clean)}
    events=[]; body=clean.find(r'\begin{document}')
    pattern=r'\\(section|subsection|subsubsection)(\*)?\s*\{|\\begin\{('+('|'.join(map(re.escape,environments)) or 'NEVER')+r')\}(?:\[[^\]]*\])?'
    for match in re.finditer(pattern,clean[max(body,0):]):
        start=max(body,0)+match.start(); end=max(body,0)+match.end()
        if match[1]:
            if match[2]:continue
            _,after=balanced(source,end-1)
            events.append({'kind':'heading','key':'atlas-heading-'+str(len(events)), 'insert':after,'title_start':end,'level':match[1]})
        else:
            events.append({'kind':'theorem','key':'atlas-theorem-'+str(len(events)), 'insert':end,'name':environments[match[3]],'environment':match[3]})
    return events

def compile_numbering(source, slug):
    events=numbered_events(source); instrumented=source
    for event in reversed(events):
        p=event['insert']; instrumented=instrumented[:p]+r'\label{'+event['key']+'}'+instrumented[p:]
    with tempfile.TemporaryDirectory(prefix='atlas-tex-numbering-') as directory:
        tmp=Path(directory); (tmp/'source.tex').write_text(instrumented)
        result=subprocess.run(['tectonic','--only-cached','--untrusted','--keep-intermediates','--keep-logs','--pass','tex','--reruns','0','source.tex'],cwd=tmp,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(slug+': LaTeX numbering failed\n'+result.stdout[-5000:])
        aux=(tmp/'source.aux').read_text()
    labels={}
    for match in re.finditer(r'\\newlabel\{([^}]+)\}\{',aux):
        value,_=balanced(aux,match.end()-1)
        if value.startswith('{'):
            number,_=balanced(value,0);labels[match[1]]=number
    for event in events:
        if event['key'] not in labels:raise ValueError('Missing compiled label '+event['key'])
        event['number']=labels[event['key']]
    return {'source_sha256':digest(source),'method':'Tectonic with extra counter-neutral labels; cached dependencies and untrusted-input mode', 'events':events,'labels':{k:v for k,v in labels.items() if not k.startswith('atlas-')}}

def plain_number(number):
    # hyperref may protect the tag of an explicitly tagged equation.
    return re.sub(r'\\(?:relax|protect)\b','',number).strip()

def render(article, numbering):
    original=source_text(article);slug=article['slug']
    if digest(original)!=numbering['source_sha256']:raise ValueError('Stale numbering: '+slug)
    numbered=original
    for event in reversed(numbering['events']):
        if event['kind']=='heading':
            p=event['title_start']; number=plain_number(event['number'])
            prefix=('Appendix ' if event['level']=='section' and re.fullmatch('[A-Z]',number) else '')+number+'. '
            numbered=numbered[:p]+prefix+numbered[p:]
    numbered=prior.bibliography(numbered)
    numbered=re.sub(r'(\\\[\s*)(?=\[)',r'\1{}',numbered)
    converted=subprocess.run(['pandoc','-f','latex','-t','html5','--mathjax','--wrap=none'],input=numbered,text=True,capture_output=True,check=True)
    if converted.stderr.strip():raise ValueError(slug+': '+converted.stderr.strip())
    body=re.sub(r'<(/?)h([1-6])\b',lambda m:'<'+m[1]+'h'+str(min(6,int(m[2])+1)),converted.stdout)
    theorem_events=[e for e in numbering['events'] if e['kind']=='theorem']
    iterator=iter(theorem_events)
    names=sorted({e['name'] for e in theorem_events},key=len,reverse=True)
    if names:
        def caption(m):
            event=next(iterator)
            if event['name']!=m[2]:raise ValueError('Theorem caption order: '+slug+' '+m[2]+' '+event['name'])
            return '<'+m[1]+'>'+m[2]+' '+html.escape(plain_number(event['number']))+'</'+m[1]+'>'
        body,count=re.subn(r'<(strong|em)>('+ '|'.join(map(re.escape,names))+r')\s+[0-9.]+</\1>',caption,body)
        if count!=len(theorem_events):raise ValueError(f'{slug}: {count}/{len(theorem_events)} theorem captions')
    labels=numbering['labels']; expressions=[]
    def expression(m):
        tex=html.unescape(m[2]);keys=re.findall(r'\\label\{([^}]+)\}',tex)
        tex=re.sub(r'\\label\{[^}]+\}','',tex)
        tex=re.sub(r'^(\\\[\s*)\{\}(?=\[)',r'\1',tex)
        tex=re.sub(r'\\(eqref|ref)\{([^}]+)\}',lambda r: '('+plain_number(labels[r[2]])+')' if r[1]=='eqref' else plain_number(labels[r[2]]),tex)
        tex=re.sub(r'\\text\{([^{}]*?)\\\((.*?)\\\)([^{}]*?)\}',lambda x:r'\text{'+x[1]+'}'+x[2]+r'\text{'+x[3]+'}',tex)
        # KaTeX permits one outer tag, whereas TeX align permits one per row.
        # Preserve each authored number visibly on its own row.
        if tex.count(r'\tag{') > 1:
            tex=re.sub(r'\\tag\{([^}]+)\}',lambda x:r'\qquad\text{('+x[1]+')}',tex)
        expressions.append({'display':m[1]=='display','tex':tex})
        anchors=''.join('<span id="'+prior.slugify(k)+'"></span>' for k in keys)
        visible=[]
        if m[1]=='display' and r'\tag' not in tex:
            visible=list(dict.fromkeys(plain_number(labels[k]) for k in keys if k in labels and labels[k]))
        note='<span class="source-equation-number">('+', '.join(map(html.escape,visible))+')</span>' if visible else ''
        return anchors+html.escape(tex,quote=False)+note
    body=re.sub(r'<span class="math (display|inline)">([\s\S]*?)</span>',expression,body)
    def reference(m):
        key=html.unescape(m[2]);shown=m[3]
        if key in labels:
            shown=html.escape(plain_number(labels[key]))
            if m[1]=='eqref':shown='('+shown+')'
        elif shown.startswith('['):raise ValueError('Unresolved reference '+slug+': '+key)
        return '<a href="#'+prior.slugify(key)+'">'+shown+'</a>'
    body=re.sub(r'<a href="#[^"]+" data-reference-type="([^"]+)" data-reference="([^"]+)">([\s\S]*?)</a>',reference,body)
    body=re.sub(r'\b(id|href)="(#?)([^"\s]+)"',lambda m:m[1]+'="'+m[2]+(prior.slugify(m[3]) if m[1]=='id' or m[2] else m[3])+'"',body)
    body=re.sub(r' label="[^"]*"','',body)
    # The article's LaTeX label "main" must not duplicate the page landmark.
    body=body.replace('id="main"','id="source-main"').replace('href="#main"','href="#source-main"')
    publication_links=json.loads((HERE/'publication-links.json').read_text())
    used_links=[]
    for original_url,published_url in publication_links.items():
        if original_url in body:
            body=body.replace(original_url,published_url)
            used_links.append({'source':original_url,'published':published_url})

    # Correct documented prose defects in the public edition while preserving
    # the uploaded manuscript and every ordered source formula. Each correction
    # is exact, unique, and included in the source correspondence below.
    used_corrections=[]
    math_pattern=r'\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]'
    for correction in article.get('proseCorrections',[]):
        before,after=correction['before'],correction['after']
        if not correction.get('id') or not correction.get('reason'):
            raise ValueError('Undocumented prose correction: '+slug)
        if before==after or body.count(before)!=1:
            raise ValueError('Prose correction must match once: '+slug+' '+correction['id'])
        if re.findall(math_pattern,before)!=re.findall(math_pattern,after):
            raise ValueError('Prose correction changes source formulas: '+correction['id'])
        body=body.replace(before,after,1)
        used_corrections.append(correction)

    # Paragraph-level source headings become the next web level, without jumps.
    last=[1]
    def heading(match):
        level=min(int(match[1]),last[0]+1);last[0]=level
        return '<h'+str(level)+match[2]+'>'+match[3]+'</h'+str(level)+'>'
    body=re.sub(r'<h([2-6])([^>]*)>([\s\S]*?)</h\1>',heading,body)
    if re.search(r'\\(?:eqref|ref|label)\{',body) or 'data-reference=' in body or 'data-cites=' in body:
        raise ValueError('Unresolved TeX metadata in '+slug)
    body='<!-- Retained source edition; numbering from a source-hashed LaTeX compilation. -->\n'+article.get('introHtml','')+'\n<span id="'+slug+'-theorem"></span>\n'+body
    if article.get('appendFiles'):
        body+='\n<!-- editorial-supplements-begin -->\n'+'\n'.join((ROOT/path).read_text() for path in article['appendFiles'])
    ids=re.findall(r'\bid="([^"]+)"',body)
    if len(ids)!=len(set(ids)):raise ValueError('Duplicate anchors in '+slug)
    for anchor in re.findall(r'href="#([^"]+)"',body):
        if anchor not in ids:raise ValueError('Missing local target '+slug+': '+anchor)
    record={'slug':slug,'source':article['source'],'source_sha256':digest(original),'html_sha256':digest(body),'expressions':len(expressions),'expression_sha256':digest(json.dumps(expressions,ensure_ascii=False)),'anchors':len(ids),'compiled_labels':len(labels),'theorem_captions':len(theorem_events),'publication_links':used_links,'reserved_label_mapping':{'main':'source-main'} if 'main' in labels else {}}
    if used_corrections:record['prose_corrections']=used_corrections
    return body,record

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh-numbering',action='store_true')
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--slug')
    args=parser.parse_args()
    articles=json.loads((HERE/'source-edition.json').read_text())['articles']
    if args.slug:articles=[a for a in articles if a['slug']==args.slug]
    cache_path=HERE/'source-numbering.json'
    cache=json.loads(cache_path.read_text()) if cache_path.exists() else {}
    if args.refresh_numbering:
        for article in articles:
            slug=article['slug'];source=source_text(article)
            if cache.get(slug,{}).get('source_sha256')!=digest(source):
                cache[slug]=compile_numbering(source,slug)
                cache_path.write_text(json.dumps(cache,ensure_ascii=False,indent=2)+'\n')
                print('Compiled numbering '+slug,flush=True)
    OUTPUT.mkdir(parents=True,exist_ok=True);results=[]
    for article in articles:
        body,record=render(article,cache[article['slug']]);target=OUTPUT/(article['slug']+'.html')
        if args.check:
            if not target.exists() or target.read_text()!=body:raise ValueError('Rendered source differs: '+str(target))
        else:target.write_text(body)
        results.append(record);print('Checked' if args.check else 'Rendered',article['slug'],record['expressions'],flush=True)
    if not args.slug:
        text=json.dumps(results,ensure_ascii=False,indent=2)+'\n';target=OUTPUT/'source-map.json'
        if args.check:
            if target.read_text()!=text:raise ValueError('Source-map mismatch')
        else:target.write_text(text)

if __name__=='__main__':main()
