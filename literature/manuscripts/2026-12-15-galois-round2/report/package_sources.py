#!/usr/bin/env python3
"""Package the mathematical sources, exact certificates and retained proofs."""
import hashlib,json,pathlib,shutil,zipfile

ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT.parent/'output'
EXCLUDED={
    'audit/all_current_records_fast.json','audit/catalogue_after_updates.html',
    'audit/not_determined_fast.json','audit/not_determined_records.json',
    'krawtchouk/verification_progress.json',
}
SUFFIXES={'.tex','.py','.mjs','.json','.md','.csv','.pdf'}
def included(p):
    rel=p.relative_to(ROOT)
    return (p.is_file() and p.suffix in SUFFIXES and str(rel) not in EXCLUDED
            and '__pycache__' not in rel.parts and 'layout' not in rel.parts)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    files=sorted(p for p in ROOT.rglob('*') if included(p))
    source_hashes={digest(p):str(p.relative_to(ROOT)) for p in files
                   if p.suffix in {'.tex','.py','.mjs'}}
    pins=[]
    for p in files:
        if p.suffix!='.json':continue
        obj=json.loads(p.read_text())
        if not isinstance(obj,dict):continue
        for key,val in obj.items():
            if isinstance(val,str) and (key=='source_sha256' or key.endswith('.tex_sha256')):
                assert val in source_hashes,(str(p),key,val)
                pins.append(dict(certificate=str(p.relative_to(ROOT)),key=key,
                                 source=source_hashes[val],sha256=val))
    record={'status':'PASS','included_file_count_before_this_record':len(files),
            'source_certificate_pins':pins,
            'exclusions':'Transient logs, previews, oversized generated catalogue bodies, progress snapshots and external reference downloads.'}
    (ROOT/'report/package_validation.json').write_text(json.dumps(record,indent=2)+'\n')
    files=sorted(p for p in ROOT.rglob('*') if included(p))
    sums=''.join(f'{digest(p)}  {p.relative_to(ROOT)}\n' for p in files)
    target=OUT/'Atlas_Galois_completions_round2_sources_2026-12-14.zip'
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in files:z.write(p,str(p.relative_to(ROOT)))
        z.writestr('SHA256SUMS',sums)
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None
        for line in sums.splitlines():
            sha,name=line.split('  ',1)
            assert hashlib.sha256(z.read(name)).hexdigest()==sha,name
    for name in ['Atlas_factor_Galois_scope_audit_2026-12-14.csv',
                 'Completed_Galois_scopes_2026-12-14.json',
                 'README_Galois_completions_round2.md']:
        shutil.copy2(ROOT/'report'/name,OUT/name)
    print(json.dumps({'archive':str(target),'files':len(files)+1,
          'bytes':target.stat().st_size,'sha256':digest(target),
          'source_certificate_pins':len(pins)},indent=2))

if __name__=='__main__':main()
