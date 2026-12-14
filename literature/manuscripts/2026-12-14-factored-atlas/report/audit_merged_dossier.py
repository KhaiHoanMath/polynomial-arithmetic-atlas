#!/usr/bin/env python3
"""Independent source-to-merged PDF navigation and footer audit."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import datetime,json,re
import fitz

ROOT=Path(__file__).resolve().parents[1]
REPORT=ROOT/'report'

def rndrect(rect):return tuple(round(x,2) for x in rect)

def expected_link(doc,link,offset):
    kind=link['kind'];rect=rndrect(link['from'])
    if kind==fitz.LINK_NAMED and link.get('nameddest'):
        page,x,y=doc.resolve_link('#'+link['nameddest'])
        if page<0:raise ValueError('Unresolved source destination '+link['nameddest'])
        return ('goto',rect,offset+page,round(x,2),round(y,2))
    if kind==fitz.LINK_GOTO:
        point=link.get('to',fitz.Point(0,0))
        return ('goto',rect,offset+link['page'],round(point.x,2),round(point.y,2))
    if kind==fitz.LINK_URI:return ('uri',rect,link['uri'])
    return ('other',rect,kind)

def observed_link(link):
    kind=link['kind'];rect=rndrect(link['from'])
    if kind==fitz.LINK_GOTO:
        point=link.get('to',fitz.Point(0,0))
        return ('goto',rect,link['page'],round(point.x,2),round(point.y,2))
    if kind==fitz.LINK_URI:return ('uri',rect,link['uri'])
    return ('other',rect,kind)

def main():
    build=json.loads((REPORT/'dossier_build.json').read_text())
    path=ROOT.parent/'output'/build['pdf']
    doc=fitz.open(path)
    failures=[];expected_toc=[];internal=0;external=0;content_checks=0
    section_rows=[]
    for section in build['sections']:
        source=ROOT/Path(section['source']).with_suffix('.pdf')
        src=fitz.open(source);offset=section['first_page']-1
        assert len(src)==section['pages']
        expected_toc.append([1,section['title'],offset+1])
        for level,title,pageno in src.get_toc():
            if pageno>0:expected_toc.append([level+1,title,offset+pageno])
        link_count=0
        for pi,page in enumerate(src):
            target=doc[offset+pi]
            wanted=Counter(expected_link(src,l,offset) for l in page.get_links())
            got=Counter(observed_link(l) for l in target.get_links())
            missing=wanted-got;extra=got-wanted
            if missing or extra:
                failures.append({'page':offset+pi+1,'kind':'link_mismatch',
                    'missing':[(list(k),v) for k,v in missing.items()],
                    'extra':[(list(k),v) for k,v in extra.items()]})
            internal+=sum(n for key,n in wanted.items() if key[0]=='goto')
            external+=sum(n for key,n in wanted.items() if key[0]=='uri')
            link_count+=sum(wanted.values())
            before=page.get_text().strip()
            after=target.get_text().strip()
            marker='Dossier '+str(offset+pi+1)
            if after.count(marker)!=1 or not after.endswith(marker):
                failures.append({'page':offset+pi+1,'kind':'dossier_marker'})
            elif after[:-len(marker)].strip()!=before:
                failures.append({'page':offset+pi+1,'kind':'source_text_changed'})
            else:content_checks+=1
            for line in target.get_text('dict')['blocks']:
                if 'lines' not in line:continue
                for ln in line['lines']:
                    txt=''.join(s['text'] for s in ln['spans'])
                    if txt==marker:
                        rect=fitz.Rect(ln['bbox'])
                        if not target.rect.contains(rect):
                            failures.append({'page':offset+pi+1,'kind':'marker_outside_page'})
        section_rows.append({'source':str(source),'first_page':offset+1,
            'pages':len(src),'links_checked':link_count,
            'source_sha256':sha256(source.read_bytes()).hexdigest()})
    actual_toc=doc.get_toc()
    if actual_toc!=expected_toc:
        failures.append({'kind':'bookmark_mismatch','expected_count':len(expected_toc),
            'observed_count':len(actual_toc)})
    data={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'pdf':str(path),'pdf_sha256':sha256(path.read_bytes()).hexdigest(),
        'pages':len(doc),'bookmarks':len(actual_toc),
        'expected_internal_links':internal,'expected_external_links':external,
        'content_and_footer_pages_checked':content_checks,
        'sections':section_rows,'failures':failures,'status':'pass' if not failures else 'fail',
        'visual_review':'pending targeted final footer review'}
    (REPORT/'dossier_layout_audit.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:data[k] for k in ['pages','bookmarks','expected_internal_links',
        'expected_external_links','content_and_footer_pages_checked','status']},indent=2))
    print('failure_count',len(failures))

if __name__=='__main__':main()
