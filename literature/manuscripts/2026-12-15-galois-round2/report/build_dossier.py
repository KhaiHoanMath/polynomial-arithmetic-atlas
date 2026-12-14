#!/usr/bin/env python3
"""Compile and bind the reviewed proof chapters with a physical-page index."""
import hashlib,json,pathlib,subprocess
import fitz

ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT.parent/'output'
OUT.mkdir(exist_ok=True)
ARTICLES=[
 ('Joint rational covers: symmetric, cyclic, alternating and quartic scopes','symmetric/symmetric_scaled_covers.pdf'),
 ('Newton conics with nonzero middle coefficient','rational_exceptions/newton_conic_joint_groups.pdf'),
 ('The symmetric Newton-conic boundary and its nonsplit extension','rational_exceptions/symmetric_newton_conic_boundary.pdf'),
 ('The coalesced-pole Newton-conic boundary and additional factor splitting','rational_exceptions/coalesced_pole_newton_conic.pdf'),
 ('Reciprocal Krawtchouk and Meixner conics: closed cases','krawtchouk/krawtchouk_conic_joint_groups.pdf'),
 ('All Krawtchouk unit shifts: a complete effective arithmetic procedure','krawtchouk/krawtchouk_unit_shift_effective.pdf'),
 ('Carlitz quadratic residuals at every primitive order','root_blocks/carlitz_quadratic_residual_all_shifts.pdf'),
 ('Alternative q-Charlier quadratic residuals at every primitive order','root_blocks/alternative_q_charlier_quadratic_residual.pdf'),
 ('Carlitz cubic residuals at every primitive order','root_blocks/carlitz_cubic_all_orders_all_shifts.pdf'),
 ('Alternative q-Charlier cubic residuals at every primitive order','root_blocks/alternative_q_charlier_cubic_all_shifts.pdf'),
 ('Retained proof: Carlitz full and linear blocks at every order','retained/carlitz_joint_all_shifts.pdf'),
 ('Retained proof: alternative q-Charlier full and linear blocks','retained/alternative_q_charlier_higher_root_blocks.pdf'),
]

def compile_tex(rel):
    p=ROOT/rel
    run=subprocess.run(['tectonic','-X','compile',p.name,'--keep-logs'],
       cwd=p.parent,text=True,capture_output=True)
    (p.parent/(p.stem+'.build.txt')).write_text(run.stdout+run.stderr)
    if run.returncode: raise RuntimeError(run.stdout+run.stderr)
    if 'Undefined control sequence' in run.stderr: raise RuntimeError(run.stderr)

def index(start):
    lines=[r'\begin{longtable}{p{0.83\linewidth}r}',r'\toprule',
           r'Proof chapter & PDF page\\\midrule\endhead']
    entries=[];page=start+1
    for title,rel in ARTICLES:
        count=len(fitz.open(ROOT/rel))
        entries.append(dict(title=title,source=rel,start_page=page,pages=count))
        lines.append(title.replace('&',r'\&')+f' & {page}'+r'\\')
        page+=count
    lines += [r'\bottomrule',r'\end{longtable}']
    (ROOT/'report/article_index.tex').write_text('\n'.join(lines)+'\n')
    return entries

def main():
    for _,rel in ARTICLES:
        if not rel.startswith('retained/'):
            compile_tex(str(pathlib.Path(rel).with_suffix('.tex')))
    start=0
    for _ in range(4):
        entries=index(start);compile_tex('report/overview.tex')
        new=len(fitz.open(ROOT/'report/overview.pdf'))
        if new==start: break
        start=new
    else: raise RuntimeError('overview pagination did not stabilize')
    merged=fitz.open();toc=[];page=0;resolved_links=[]
    for title,rel in [('Overview and scope ledger','report/overview.pdf')]+ARTICLES:
        doc=fitz.open(ROOT/rel)
        merged.insert_pdf(doc,links=True,annots=True)
        # LaTeX named destinations are not copied by insert_pdf. Resolve
        # each to an explicit page destination before dropping source docs.
        for local_page in range(len(doc)):
            for link in doc[local_page].get_links():
                if link.get('kind')==fitz.LINK_NAMED and link.get('page',-1)>=0:
                    resolved_links.append((page+local_page,dict(
                        kind=fitz.LINK_GOTO,from_=link['from'],
                        page=page+link['page'],to=link.get('to',fitz.Point(0,0)),
                        zoom=link.get('zoom',0))))
        toc.append([1,title,page+1])
        for level,label,pno in doc.get_toc():
            if pno>0: toc.append([level+1,label,page+pno])
        page+=len(doc)
    for source_page,link in resolved_links:
        link['from']=link.pop('from_')
        merged[source_page].insert_link(link)
    merged.set_toc(toc)
    merged.set_metadata(dict(title='Galois groups of factored Atlas families: second research dossier',
        author='Research continuation for the Polynomial Arithmetic Atlas',
        subject='Complete scopes, splitting-field intersections, and arithmetic constants',
        keywords='Galois groups; Krawtchouk; Meixner; Al-Salam-Carlitz; q-Charlier; rational covers'))
    target=OUT/'Factored_Atlas_Galois_groups_round2_2026-12-14.pdf'
    merged.save(target,garbage=4,deflate=True)
    record={'overview_pages':start,'total_pages':len(merged),'chapters':entries,
       'resolved_internal_links':len(resolved_links),
       'file':str(target),'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}
    (ROOT/'report/dossier_index.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record,indent=2))

if __name__=='__main__': main()
