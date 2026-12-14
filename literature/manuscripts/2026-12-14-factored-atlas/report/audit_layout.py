#!/usr/bin/env python3
"""Read-only PDF layout/link inventory, plus Poppler contact sheets."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,re,subprocess,datetime
import fitz
from pypdf import PdfReader
from pypdf.generic import IndirectObject,ArrayObject,DictionaryObject
from PIL import Image,ImageDraw,ImageFont

BASE=Path(__file__).resolve().parents[1]
REPORT=BASE/'report'
PREV=REPORT/'layout_previews'
PREV.mkdir(exist_ok=True)

def digest(path):return sha256(path.read_bytes()).hexdigest()

def inputs(path,seen=None):
    seen=set() if seen is None else seen
    if path in seen or not path.exists():return []
    seen.add(path);out=[path]
    txt=path.read_text()
    for target in re.findall(r'\\(?:input|include)\{([^}]+)\}',txt):
        p=path.parent/target
        if not p.suffix:p=p.with_suffix('.tex')
        out+=inputs(p.resolve(),seen)
    return out

def ref_key(value):
    if isinstance(value,IndirectObject):return (value.idnum,value.generation)
    ref=getattr(value,'indirect_reference',None)
    return (ref.idnum,ref.generation) if ref else None

def inspect_pdf(path):
    doc=fitz.open(path)
    reader=PdfReader(path)
    named=reader.named_destinations
    page_refs={ref_key(page):i for i,page in enumerate(reader.pages)}
    bad=[];internal=0;external=0
    def valid_dest(dest):
        if isinstance(dest,IndirectObject):dest=dest.get_object()
        if isinstance(dest,(str,bytes)):
            if isinstance(dest,bytes):dest=dest.decode('utf-8',errors='replace')
            if str(dest) not in named:return False,'missing named destination '+str(dest)
            try:
                number=reader.get_destination_page_number(named[str(dest)])
                return number is not None and 0<=number<len(reader.pages),'named page '+str(number)
            except Exception as exc:return False,str(exc)
        if isinstance(dest,ArrayObject) and dest:
            first=dest[0]
            key=ref_key(first)
            if key:return key in page_refs,'page reference '+str(key)
            if isinstance(first,int):return 0<=first<len(reader.pages),'page number '+str(first)
            return False,'unrecognized array page '+str(first)
        if isinstance(dest,DictionaryObject):
            if '/D' in dest:return valid_dest(dest['/D'])
            if '/Page' in dest:
                return ref_key(dest.raw_get('/Page')) in page_refs,'dictionary page'
        return False,'unrecognized destination '+str(dest)
    for pi,page in enumerate(reader.pages):
        for ref in page.get('/Annots',[]):
            ann=ref.get_object()
            if ann.get('/Subtype')!='/Link':continue
            if '/Dest' in ann:
                internal+=1;ok,why=valid_dest(ann.raw_get('/Dest'))
                if not ok:bad.append({'page':pi+1,'reason':why})
            elif '/A' in ann:
                action=ann['/A']
                if action.get('/S')=='/GoTo':
                    internal+=1;ok,why=valid_dest(action.raw_get('/D'))
                    if not ok:bad.append({'page':pi+1,'reason':why})
                elif action.get('/S') in ['/URI','/GoToR']:external+=1
    source=path.with_suffix('.tex')
    deps=inputs(source.resolve()) if source.exists() else []
    margin=None
    if source.exists():
        match=re.search(r'(?<![\w])margin\s*=\s*([\d.]+)\s*(mm|cm|in|pt)',source.read_text())
        if match:margin=float(match.group(1))*{'mm':72/25.4,'cm':72/2.54,'in':72,'pt':1}[match.group(2)]
    clipped=[];intrusions=[];unresolved=[]
    for pi,page in enumerate(doc):
        txt=page.get_text()
        if '??' in txt:unresolved.append(pi+1)
        for block in page.get_text('dict')['blocks']:
            if 'lines' not in block:continue
            for line in block['lines']:
                spans=line['spans']
                text=''.join(sp['text'] for sp in spans).strip()
                if not text:continue
                rect=fitz.Rect(line['bbox'])
                if rect.x0< -1 or rect.y0< -1 or rect.x1>page.rect.width+1 or rect.y1>page.rect.height+1:
                    clipped.append({'page':pi+1,'bbox':[round(z,2) for z in rect],'text':text[:150]})
                if margin and rect.x1>page.rect.width-margin+5:
                    intrusions.append({'page':pi+1,'right_intrusion_pt':round(rect.x1-(page.rect.width-margin),2),
                                       'text':text[:150]})
    logfile=path.with_suffix('.log')
    warnings=[];log_current=False
    if logfile.exists():
        log_current=abs(logfile.stat().st_mtime-path.stat().st_mtime)<60
        log=logfile.read_text(errors='replace')
        warnings=[{'kind':m.group(1),'excess_pt':float(m.group(2)),
                   'source_lines':m.group(3)} for m in re.finditer(
            r'Overfull \\([hv]box) \(([\d.]+)pt too (?:wide|high)\).*?lines? ([\d-]+)',log)]
    return {'pdf':str(path),'source':str(source) if source.exists() else None,
            'source_inputs':[str(p) for p in deps],'pages':len(doc),
            'pdf_sha256':digest(path),'source_sha256':digest(source) if source.exists() else None,
            'source_newer_than_pdf':[str(p) for p in deps if p.stat().st_mtime>path.stat().st_mtime+0.01],
            'log':str(logfile) if logfile.exists() else None,'log_current':log_current,
            'overfull_warnings':warnings,'internal_links':internal,'external_links':external,
            'invalid_internal_links':bad,'unresolved_reference_pages':unresolved,
            'text_outside_page':clipped,'possible_right_margin_intrusions':intrusions,
            'visual_review':'pending','contact_sheets':[]}

def render(row):
    path=Path(row['pdf']);out=PREV/path.stem;out.mkdir(exist_ok=True)
    for old in out.glob('page-*.png'):old.unlink()
    for old in out.glob('contact_*.png'):old.unlink()
    prefix=out/'page'
    subprocess.run(['pdftoppm','-r','72','-scale-to','850','-png',str(path),str(prefix)],
                   check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    pages=sorted(out.glob('page-*.png'),key=lambda p:int(p.stem.split('-')[-1]))
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
    contacts=[]
    for start in range(0,len(pages),4):
        ims=[Image.open(p).convert('RGB') for p in pages[start:start+4]]
        w=max(im.width for im in ims);h=max(im.height for im in ims)+30
        canvas=Image.new('RGB',(2*w,2*h),'#dadada');draw=ImageDraw.Draw(canvas)
        for j,im in enumerate(ims):
            xx=(j%2)*w;yy=(j//2)*h
            canvas.paste(im,(xx,yy+30));draw.text((xx+12,yy+5),f'{path.stem}: page {start+j+1}',font=font,fill='black')
        name=out/f'contact_{start+1:02}_{min(start+4,len(pages)):02}.png'
        canvas.save(name);contacts.append(str(name))
    row['contact_sheets']=contacts
    row['rendered_pdf_hash_matches']=digest(path)==row['pdf_sha256']
    return row

def main():
    pdfs=sorted(p for p in BASE.rglob('*.pdf') if 'layout_previews' not in str(p)
                and '/output/' not in str(p))
    auditfile=REPORT/'layout_audit.json'
    old=json.loads(auditfile.read_text()) if auditfile.exists() else {}
    previous={r['pdf']:r for r in old.get('files',[])}
    rows=[];changed=[]
    for path in pdfs:
        row=inspect_pdf(path)
        prior=previous.get(str(path))
        if prior and prior['pdf_sha256']==row['pdf_sha256']:
            for key in ['visual_review','visual_notes','contact_sheets','rendered_pdf_hash_matches']:
                if key in prior:row[key]=prior[key]
        else:changed.append(row)
        rows.append(row)
    with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(render,changed))
    summary={'files':len(rows),'pages':sum(r['pages'] for r in rows),
        'invalid_internal_links':sum(len(r['invalid_internal_links']) for r in rows),
        'text_outside_page':sum(len(r['text_outside_page']) for r in rows),
        'unresolved_reference_pages':sum(len(r['unresolved_reference_pages']) for r in rows),
        'visual_reviewed_pages':sum(r['pages'] for r in rows if r['visual_review']=='pass'),
        'pending_visual_review':[r['pdf'] for r in rows if r['visual_review']!='pass']}
    result={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'scope':'Current standalone PDFs; no mathematical theorem content was edited by this audit.',
        'files':rows,'summary':summary}
    auditfile.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
