#!/usr/bin/env python3
"""Package the original proof sources and exact certificates, without papers."""
from pathlib import Path
import hashlib,json,platform,zipfile
import importlib.metadata
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT.parent/'output'
EXCLUDE={'all_current_records_fast.json','catalogue_after_updates.html',
         'not_determined_fast.json','not_determined_records.json'}
EXTENSIONS={'.tex','.py','.json','.md','.csv','.mjs'}

def main():
    OUT.mkdir(exist_ok=True)
    files=sorted(p for p in ROOT.rglob('*') if p.is_file()
                 and p.suffix in EXTENSIONS and p.name not in EXCLUDE
                 and p.name!='source_checksums.json')
    manifest={'python':platform.python_version(),'packages':{},'files':{}}
    for package in ['sympy','python-flint','PyMuPDF','pypdf']:
        try:manifest['packages'][package]=importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:manifest['packages'][package]=None
    for p in files:
        manifest['files'][str(p.relative_to(ROOT))]={
          'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
    checks=ROOT/'report/source_checksums.json'
    checks.write_text(json.dumps(manifest,indent=2)+'\n');files.append(checks)
    destination=OUT/'Factored_Atlas_Galois_sources_2026-12-14.zip'
    with zipfile.ZipFile(destination,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in files:z.write(p,'factor_research/'+str(p.relative_to(ROOT)))
    with zipfile.ZipFile(destination) as z:assert z.testzip() is None
    print(json.dumps({'zip':str(destination),'files':len(files),
        'bytes':destination.stat().st_size,
        'sha256':hashlib.sha256(destination.read_bytes()).hexdigest()},indent=2))

if __name__=='__main__':main()
