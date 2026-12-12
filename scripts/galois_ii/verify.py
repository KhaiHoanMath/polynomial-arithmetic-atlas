"""Reproduce the finite calculations, with assertions enabled."""
from pathlib import Path
import sys, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).resolve().parent/'certificates'
def run(name):
    if name=='gould':
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'check'
            d=ROOT/name
            subprocess.run(['g++','-std=c++17','-O2',str(d/'check.cpp'),'-o',str(exe)],check=True)
            result=subprocess.run([str(exe)],capture_output=True,check=True)
            assert result.stdout==(d/'exceptions.txt').read_bytes()
            return result.stderr.decode()+subprocess.check_output([sys.executable,'verify.py'],cwd=d,text=True)
    args=['--check'] if name=='hahn_group.py' else []
    return subprocess.check_output([sys.executable,name]+args,cwd=ROOT,text=True)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable Python assertions')
    jobs=sorted(x.name for x in ROOT.glob('*.py'))+['gould']
    with ThreadPoolExecutor(4) as pool:
        for name,result in zip(jobs,pool.map(run,jobs)):
            print(name,result,sep='\n',flush=True)
    print('All included verifiers passed.')
