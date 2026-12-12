#!/usr/bin/env python3
"""Render the Galois articles from both volumes. No external TeX engine required at build time.

The section and equation references were extracted from a two-pass Tectonic
build. Keep the original source intact, then apply the inspected errata. A
line interval has exactly one owner. An @ target is an earlier identical
classification for which the website already carries the full proof.
"""
from pathlib import Path
from collections import defaultdict
import argparse
import hashlib
import html
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ('2026-12-12-galois-actions', '2026-12-12-galois-ii')
THEOREMS = {'thm':'Theorem','theorem':'Theorem','lemma':'Lemma','lem':'Lemma',
            'prop':'Proposition','proposition':'Proposition','cor':'Corollary',
            'corollary':'Corollary'}
LABEL = re.compile(r'\\label\{([^}]+)\}')
MATH = re.compile(r'\\begin\{(equation|align\*?)\}(.*?)\\end\{\1\}|'
                  r'(?<!\\)\\\[(.*?)\\\]|(?<!\\)\$(.*?)(?<!\\)\$',re.S)
def escape(s):
    return html.escape(s,quote=False)

def identifier(s):
    return re.sub('[^a-zA-Z0-9-]+','-',s).strip('-')

def address(slug,fragment=''):
    return slug.lstrip('@')+'.html'+(('#'+fragment) if fragment and not slug.startswith('@') else '')

def published_link(match):
    """Cite the reader-facing chapter for an earlier editorial input."""
    path=match[1]
    if '/content/named-updates/' in path and path.endswith('.html'):
        slug=path.rsplit('/',1)[1]
        return 'href="'+{
            'laguerre-integral-complete-band.html':'laguerre-laguerre-integral-complete-band.html',
            'necklace-level-compositions.html':'necklace-necklace-level-compositions.html',
        }.get(slug,slug)+'"'
    if path.endswith('/content/family-highlights.json'):
        return 'href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/'+path.split('/')[1]+'"'
    if path.startswith('blob/main/scripts/galois_actions/'):
        return 'href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/galois_actions"'
    if path=='tree/main/publication/named-polynomials/notes/hermite':
        return 'href="hermite.html"'
    return match[0]

def anchor(key):
    return f'<span class="proof-anchor" id="ref-{identifier(key)}"></span>'

def load(directory,name):
    return json.loads((directory/name).read_text())

class Paper:
    def __init__(self,name,config,directory):
        self.directory=directory
        self.name=name
        raw=(directory/(name+'.tex')).read_bytes()
        # The control space on line 631 is terminated by an empty group
        # in Git so that editors cannot drop the space at end of line.
        archived=raw.replace(b'\\ {}\n',b'\\ \n') if name in ('Integral_Laguerre','Power_towers') else raw
        if name=='Stern_words':
            lines=raw.splitlines(keepends=True)
            if lines[290]!=b'\n': raise ValueError('Original line 291 changed')
            lines[290]=b' \n'
            archived=b''.join(lines)
        # Three manuscripts ended with a blank line after the document.
        if name in ('Adjacent_Chebyshev','Gould_Hopper','Half_integral'):
            archived+=b'\n'
        if hashlib.sha256(archived).hexdigest()!=config['sha256']:
            raise ValueError('Unexpected source digest for '+name)
        tex=raw.decode('utf-8')
        self.macros=dict(re.findall(r'^\\newcommand\{\\(\w+)\}\{(.*)\}$',tex,re.M))
        self.labels=config['labels']
        self.bib=config['citations']
        self.parts=config['parts']
        self.primary=self.parts[0][1]
        lines=tex.splitlines(True)
        self.chunks=[]
        self.owners={}
        self.eqcount=0
        self.hcount=0
        self.nested='\\newtheorem{thm}{Theorem}[section]' in tex
        self.section=self.subsection=self.serial=0
        self.appendix=False
        self.saved=[]
        for n,(start,slug) in enumerate(self.parts):
            stop=self.parts[n+1][0]-1 if n+1<len(self.parts) else len(lines)
            block=''.join(lines[start-1:stop])
            for key in LABEL.findall(block):
                if key in self.owners: raise ValueError('Duplicate label '+key)
                self.owners[key]=slug
            self.chunks.append((slug,block))
        if set(self.owners)!=set(self.labels):
            raise ValueError('Incomplete TeX reference map '+name)

    def preserve(self,value):
        self.saved.append(value)
        return f'⟦{len(self.saved)-1}⟧'

    def expand(self,s):
        def replace(m):
            if m[1] not in self.macros: return m[0]
            return '{'+self.macros[m[1]]+'}'
        for _ in range(3):
            s=re.sub(r'\\([A-Za-z]+)',replace,s)
        s=re.sub(r'\\leg\{([^{}]*)\}\{([^{}]*)\}',r'\\left(\\frac{\1}{\2}\\right)',s)
        s=re.sub(r'\\(eqref|ref)\{([^}]+)\}',lambda m:('('+self.labels[m[2]]+')' if m[1]=='eqref' else self.labels[m[2]]),s)
        # Do not let an optional row gap resemble the start of a math span.
        s=re.sub(r'\\\\\[[\d.]+(?:pt|em|ex)\]',lambda _:r'\\ ',s)
        s=re.sub(r'\\\\(?=[()\[\]])',lambda _:r'\\ ',s)
        s=re.sub(r'\\fall\{([^{}]+)\}\{([^{}]+)\}',r'{\1}^{\\underline{\2}}',s)
        return s.strip()

    def formula(self,m):
        self.eqcount+=1
        env=m[1]
        content=m[2] or m[3] or m[4]
        keys=LABEL.findall(content)
        ids=''.join(map(anchor,keys))
        if env=='align':
            content=LABEL.sub(lambda r:r'\qquad \text{('+self.labels[r[1]]+')}',content)
            content=content.replace(r'\notag','')
        else:
            content=LABEL.sub('',content)
        if env and env.startswith('align'):
            content=r'\begin{aligned}'+content+r'\end{aligned}'
        if env=='equation' and keys and r'\tag' not in content:
            content+=r'\tag{'+self.labels[keys[0]]+'}'
        content=escape(self.expand(content))
        if m[4] is not None:
            return self.preserve(ids+r'\('+content+r'\)')
        return '\n\n'+self.preserve(ids+r'\['+content+r'\]')+'\n\n'

    def reference(self,m):
        key=m[2]
        num=self.labels[key]
        addr=address(self.owners[key],'ref-'+identifier(key))
        if m[1]=='eqref': num='('+num+')'
        return f'<a href="{addr}">{num}</a>'

    def citation(self,m):
        result=[]
        for key in m[2].split(','):
            key=key.strip()
            number=self.bib[key]
            result.append(f'<a href="{self.primary}.html#source-{number}">{number}</a>')
        return '['+', '.join(result)+((', '+m[1]) if m[1] else '')+']'
    def inline(self,s):
        s=escape(s.strip())
        s=re.sub(r"\\([Huv'`\"^~=])\s*\{?([a-zA-Z])\}?",lambda m:unicodedata.normalize('NFC',m[2]+{
          'H':'\u030b','u':'\u0306','v':'\u030c',"'":'\u0301','`':'\u0300','"':'\u0308',
          '^':'\u0302','~':'\u0303','=':'\u0304'}[m[1]]),s)
        s=s.replace(r'\S','\u00a7').replace(r'\,',' ').replace(r'\ ',' ').replace(r'\_','_').replace(r'\&amp;','&amp;')
        s=s.replace(r'\%','%')
        # A tilde in a URL is literal. Only apply TeX punctuation in prose.
        s=re.sub(r'(\\href\{)([^}]+)(\})',lambda m:
                 m[1]+m[2].replace('~','%7E').replace('--','%2D%2D')+m[3],s)
        s=s.replace('~','\u00a0').replace('---','—').replace('--','–').replace("``",'“').replace("''",'”')
        s=re.sub(r'\\texorpdfstring\{([^{}]*)\}\{[^{}]*\}',r'\1',s)
        s=LABEL.sub(lambda m:anchor(m[1]),s)
        s=re.sub(r'\\(eqref|ref)\{([^}]+)\}',self.reference,s)
        s=re.sub(r'\\cite(?:\[([^]]*)\])?\{([^}]+)\}',self.citation,s)
        for name,tag in [('emph','em'),('texttt','code'),('textbf','strong')]:
            s=re.sub(r'\\'+name+r'\{([^{}]*)\}',rf'<{tag}>\1</{tag}>',s)
        s=re.sub(r'\\atlas\{([^}]+)\}\{([^}]+)\}',r'<a href="\1.html">\2</a>',s)
        s=re.sub(r'\\href\{([^}]+)\}\{([^}]+)\}',r'<a href="\1">\2</a>',s)
        s=s.replace('href="half-integral-complete.html"', 'href="taylor-half-integral-classification.html"')
        s=s.replace('https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/','')
        s=s.replace('https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/families/','../families/')
        s=re.sub(r'\s*\n\s*',' ',s)
        if '\\' in s or '$' in s or re.search('[{}]',s):
            raise ValueError(f'{self.name}: unparsed prose {s[:1050]}')
        return re.sub(r'⟦(\d+)⟧',lambda m:self.saved[int(m[1])],s)
    def table(self,match):
        rows=[]
        for row in re.split(r'\\\\',match[1]):
            row=re.sub(r'\\(?:toprule|midrule|bottomrule|hline)\b','',row).strip()
            if not row: continue
            tag='th' if not rows or (self.name=='Wronskian_Hermite' and len(rows)==1) else 'td'
            cells=[]
            for field in row.split('&'):
                field=field.strip()
                wide=re.fullmatch(r'\\multicolumn\{(\d+)\}\{c\}\{(.*)\}',field)
                width=f' colspan="{wide[1]}"' if wide else ''
                cells.append(f'<{tag}{width}>'+self.inline(wide[2] if wide else field)+f'</{tag}>')
            rows.append('<tr>'+''.join(cells)+'</tr>')
        return '\n\n'+self.preserve('<div class="table-wrap"><table>'+'\n'.join(rows)+'</table></div>')+'\n\n'

    def heading(self,m):
        kind,title=m[1],self.inline(m[2])
        if kind=='paragraph' and title=='The exception in degree sixteen.':
            return '\n\n'+self.preserve('<h3 id="exception-11-5">'+title[:-1]+'</h3>')+'\n\n'
        if kind=='paragraph' or kind=='caption':
            if kind=='caption': title='Table 1. '+title
            return '\n\n'+self.preserve('<strong>'+title+'</strong>')+' '
        if kind=='section':
            self.section+=1
            self.subsection=0
        else:
            self.subsection+=1
        number=('A' if self.appendix else str(self.section))+('.'+str(self.subsection) if self.subsection else '')
        tag='h2' if kind=='section' else 'h3'
        fragment='section-'+number.replace('.','-')
        return '\n\n'+self.preserve(f'<{tag} id="{fragment}">{number}. {title}</{tag}>')+'\n\n'
    def theorem(self,m):
        kind=m[1]
        if kind=='proof':
            title=self.inline(m[2]) if m[2] else 'Proof'
            result=f'<em>{title}.</em>'
        else:
            self.serial+=1
            number=(str(self.section)+'.' if self.nested else '')+str(self.serial)
            title=THEOREMS[kind]+' '+number
            if m[2]:title+=' ('+self.inline(m[2])+')'
            result=f'<strong class="proof-theorem">{title}.</strong>'
        return '\n\n'+self.preserve(result)+' '

    def structure(self,m):
        if m[1]:
            if m[1]=='appendix':
                self.appendix=True
                return '\n\n'
            if self.nested and m[1]=='section': self.serial=0
            return self.heading(m)
        return self.theorem([None,m[3],m[4]])

    def render_chunk(self,s):
        s=re.sub(r'\\setlength\{\\(?:itemsep|parskip)\}\{\d+pt\}|\\(?:begingroup|endgroup)\b','',s)
        s=re.sub(r'(?<!\\)\\\((.*?)\\\)',lambda m:'$'+m[1]+'$',s,flags=re.S)
        if self.name=='Half_integral':
            s=re.sub(r'^\\newcommand\{\\(?:atlas|chapter)\}.*$', '', s,flags=re.M)
            s=re.sub(r'\\chapter\{([^}]+)\}',r'\\atlas{taylor-\1}',s)
            s=re.sub(r'\\atlas\{[^}]+/([^}]+)\}',r'\\atlas{\1}',s)
        s=re.sub(r'\\begin\{verbatim\}(.*?)\\end\{verbatim\}',lambda m:'\n\n'+self.preserve(
            '<pre><code>'+escape(m[1].strip('\n'))+'</code></pre>')+'\n\n',s,flags=re.S)
        s=re.sub(r'(?<!\\)%[^\n]*\n','',s)
        s=s.replace(r'\renewcommand{\labelitemi}{$\bullet$}','')
        s=s.replace(r'{\small\[',r'\[').replace(r'\]}',r'\]')
        s=s.replace(r'\subsection*{',r'\subsection{')
        s=MATH.sub(self.formula,s)
        s=re.sub(r'\\begin\{tabular\}\{[^\n]*\}(.*?)\\end\{tabular\}',self.table,s,flags=re.S)
        s=re.sub(r'\\(?:begin|end)\{(?:center|table|abstract|document)\}(?:\[p\])?|\\(?:medskip|small|clearpage|centering|raggedright|hfill)\b|\\renewcommand\{\\arraystretch\}\{1.08\}',r'\n\n',s)
        s=re.sub(r'\\(section|subsection|paragraph|caption|appendix)(?:\{((?:[^{}]|\{[^{}]*\})*)\})?|'
                 r'\\begin\{(lemma|lem|theorem|thm|proof|proposition|prop|corollary|cor)\}(?:\[([^]]+)\])?',self.structure,s)
        s=re.sub(r'\\end\{(lemma|lem|theorem|thm|proof|proposition|prop|corollary|cor)\}',lambda m:
                 (' '+self.preserve('<span class="proof-end" aria-label="End of proof">□</span>') if m[1]=='proof' else '')+'\n\n',s)
        split=re.split(r'(\\(?:begin|end)\{(?:itemize|enumerate|thebibliography)\}(?:\{\d+\})?|\\item\b|\\bibitem\{[^}]+\})',s)
        blocks=[]
        lists=[]
        for i,part in enumerate(split):
            if i%2==0:
                for para in re.split(r'\n[ \t]*\n',part):
                    if not para.strip(): continue
                    body=self.inline(para)
                    if re.fullmatch(r'(<span class="proof-anchor" id="[^"]+"></span>)+',body):
                        blocks.append(body)
                    elif body.startswith(('<h2 ','<h3 ','<pre>','<div class="table-wrap">')):
                        blocks.append(body)
                    else: blocks.append('<p>'+body+'</p>')
            elif part.startswith('\\begin'):
                if 'bibliography' in part:
                    blocks.append('<h2 id="references">References</h2>')
                tag='ul' if 'itemize' in part else 'ol'
                lists.append([tag,0])
                blocks.append('<'+tag+'>')
            elif part.startswith('\\end'):
                tag,count=lists.pop()
                if count:blocks.append('</li>')
                blocks.append('</'+tag+'>')
            else:
                if lists[-1][1]:blocks.append('</li>')
                lists[-1][1]+=1
                if part.startswith('\\bibitem'):
                    key=part.split('{')[1][:-1]
                    blocks.append(f'<li id="source-{self.bib[key]}">')
                else:blocks.append('<li>')
        if lists:raise ValueError('Unclosed list')
        return '\n'.join(blocks)

    def chapters(self,edition):
        output=defaultdict(list)
        for slug,source in self.chunks:
            if slug.startswith('@'): continue
            for i,(original,revised) in enumerate(edition['edits']):
                if original in source:
                    if source.count(original)!=1 or i in edition['used']:
                        raise ValueError('Ambiguous editorial correction '+original)
                    source=source.replace(original,revised)
                    edition['used'].add(i)
            # Always advance the original article counters, even when using
            # an expanded, self-contained proof of a particular application.
            rendered=self.render_chunk(source)
            if slug=='stern-lucas-wreath-groups':
                # The original article ends Section 9 with Corollary 9.1.
                # Publish the separate proof without renumbering Section 10.
                rendered+='\n<h2 id="prime-norm-test">Further norm tests for Stern and Lucas polynomials</h2>\n'
                rendered+=self.render_chunk((self.directory/'lucas-norm-addendum.tex').read_text())
            supplements=edition.get('supplements',{}).get(slug)
            if supplements and ('thebibliography' in source or sum(owner==slug for _,owner in self.parts)==1):
                before,marker,refs=rendered.partition('<h2 id="references">')
                parts=[before.rstrip(), '<p class="proof-supplement">Additional results in the web edition</p>']
                for supplement in supplements:
                    if 'id' in supplement:
                        parts.append('<h2 id="'+supplement['id']+'">'+escape(supplement['title'])+'</h2>')
                    parts.append(self.render_chunk((self.directory/supplement['file']).read_text()))
                if marker:parts.append(marker+refs)
                rendered='\n'.join(parts)
            if slug in edition['expanded']:
                if output[slug]:
                    raise ValueError('Expected one application interval '+slug)
                rendered=edition['expanded'][slug].strip()
            output[slug].append(rendered)
        for slug,chunks in output.items():
            front=edition['intro'].get(slug,'').strip()
            body='\n'.join(filter(None,[front,*chunks]))
            body=re.sub(r'href="https://github\.com/KhaiHoanMath/polynomial-arithmetic-atlas/([^"]+)"',
                        published_link,body)
            if '⟦' in body:raise ValueError('Unexpanded placeholder')
            expected={identifier(k) for k,v in self.owners.items() if v==slug}
            actual=re.findall(r' id="ref-([^"]+)"',body)
            if len(actual)!=len(expected) or set(actual)!=expected:
                raise ValueError(f'Reference mismatch {slug} '+str(set(actual)^expected))
            yield slug,'\n'.join(line.rstrip() for line in body.split('\n'))+'\n'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='Replace generated chapter inputs')
    args=parser.parse_args()
    for name in EDITIONS:
        render(name,args.write)

def render(name,write):
    directory=ROOT/'literature/manuscripts'/name
    out=ROOT/'content/named-updates'/name
    edition=load(directory,'editorial.json')
    edition['used']=set()
    counts=[]
    chapters={}
    for stem,meta in load(directory,'references.json').items():
        paper=Paper(stem,meta,directory)
        for slug,body in paper.chapters(edition):
            if slug in chapters:raise ValueError('Repeated chapter '+slug)
            chapters[slug]=body
        counts.append(paper.eqcount)
    if len(edition['used'])!=len(edition['edits']):
        raise ValueError('Unapplied corrections '+str(set(range(len(edition['edits'])))-edition['used']))
    if (edition['intro'].keys()|edition['expanded'].keys()|edition.get('supplements',{}).keys())-chapters.keys():
        raise ValueError('Unknown chapter in editorial material')
    if write:out.mkdir(exist_ok=True,parents=True)
    for slug,body in chapters.items():
        path=out/(slug+'.html')
        if write:path.write_text(body)
        elif body!=path.read_text():raise ValueError('Changed chapter '+slug)
    print(f'Checked {len(counts)} papers, {len(chapters)} proof chapters, {sum(counts)} formulas.')

if __name__=='__main__':
    main()
