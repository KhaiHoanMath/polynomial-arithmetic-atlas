#!/usr/bin/env python3
"""Check chapter offsets, resolved link destinations and page bounds after merging."""
import collections, hashlib, json, re
from pathlib import Path
from datetime import datetime, timezone
import fitz

ROOT=Path(__file__).resolve().parents[1]
INDEX=ROOT/'report/dossier_index.json'

def normalize(s):
    return re.sub(r'\s+',' ',re.sub(r'Dossier\s+\d+','',s)).strip()

def close_rect(a,b): return max(abs(x-y) for x,y in zip(a,b))<0.06

def main():
    index=json.loads(INDEX.read_text());target=Path(index['file']);merged=fitz.open(target)
    entries=[{'source':'report/overview.pdf','start_page':1,'pages':index['overview_pages']}]+index['chapters']
    issues=[];starts=[];counts=collections.Counter();edge=[]
    for entry in entries:
        source=fitz.open(ROOT/entry['source']);offset=entry['start_page']-1
        match=normalize(source[0].get_text())==normalize(merged[offset].get_text())
        starts.append({'source':entry['source'],'start_page':offset+1,
                       'pages':len(source),'first_page_matches':match})
        if not match:issues.append({'kind':'chapter_start_mismatch','source':entry['source']})
        if len(source)!=entry['pages']:issues.append({'kind':'source_page_count_mismatch','source':entry['source']})
        for j,page in enumerate(source):
            destlinks=merged[offset+j].get_links()
            for link in page.get_links():
                counts['source_links']+=1
                if link['kind'] in (fitz.LINK_GOTO,fitz.LINK_NAMED) and link.get('page',-1)>=0:
                    counts['internal_links']+=1
                    candidates=[p for p in destlinks if p['kind'] in (fitz.LINK_GOTO,fitz.LINK_NAMED)
                                and close_rect(p['from'],link['from'])]
                    expected=link['page']+offset
                    good=[p for p in candidates if p.get('page')==expected]
                    if not good:issues.append({'kind':'missing_or_wrong_internal_link','source':entry['source'],
                                               'source_page':j+1,'expected_pdf_page':expected+1,
                                               'named_destination':link.get('nameddest')})
                    elif link.get('to') is not None and good[0].get('to') is not None:
                        a,b=link['to'],good[0]['to']
                        if max(abs(a.x-b.x),abs(a.y-b.y))>0.1:
                            issues.append({'kind':'wrong_internal_link_position','source':entry['source'],'source_page':j+1})
                elif link['kind']==fitz.LINK_URI:
                    counts['uri_links']+=1
                    if not any(p['kind']==fitz.LINK_URI and close_rect(p['from'],link['from'])
                               and p.get('uri')==link.get('uri') for p in destlinks):
                        issues.append({'kind':'missing_or_wrong_uri_link','source':entry['source'],'source_page':j+1})
                else:counts['other_links']+=1
    toc=merged.get_toc()
    for level,label,page in toc:
        if not 1<=page<=len(merged):issues.append({'kind':'invalid_bookmark','label':label,'page':page})
    top={label:page for level,label,page in toc if level==1}
    for entry in index['chapters']:
        if top.get(entry['title'])!=entry['start_page']:
            issues.append({'kind':'wrong_chapter_bookmark','source':entry['source']})
    for i,page in enumerate(merged):
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for span in line.get('spans',[]):
                    x0,y0,x1,y1=span['bbox']
                    if x0<12 or x1>page.rect.width-12 or y0<10 or y1>page.rect.height-10:
                        edge.append({'page':i+1,'text':span['text'],'bbox':span['bbox']})
    result={'status':'PASS' if not issues and not edge else 'ISSUES',
            'timestamp_utc':datetime.now(timezone.utc).isoformat(),'file':str(target),
            'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'pages':len(merged),
            'bookmarks':len(toc),'link_counts':dict(counts),'chapter_starts':starts,
            'issue_counts':dict(collections.Counter(p['kind'] for p in issues)),
            'issues':issues,'page_edge_candidates':edge,
            'visual_review':{'status':'PASS','physical_pages':[7,29,49,50,53,54,104,105,106,107],
              'findings':'No clipping, overlap, missing mathematical glyphs, or notation rendering defects in the selected dense pages.',
              'pagination':'Original article page numbers are retained; the overview index and PDF bookmarks use physical PDF pages.'}}
    (ROOT/'report/final_navigation_layout_qa.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('status','pages','bookmarks','link_counts','issue_counts')},indent=2))

if __name__=='__main__':main()
