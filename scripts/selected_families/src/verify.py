"""Run the proof checks in this directory. Python 3.11+, python-flint, C++17.
The programs are deterministic. Run with Python assertions enabled.
"""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys,os
from time import monotonic
if not __debug__:
    raise RuntimeError("Enable assertions")
os.chdir(Path(__file__).resolve().parent)
os.environ.pop('PYTHONOPTIMIZE',None)
def check(cmd, test=None):
    print('+',*map(str,cmd),flush=True)
    t=monotonic()
    c=run(cmd,check=True,stdout=-1)
    if test:assert c.stdout==Path(test).read_bytes()
    else:print(c.stdout.decode().strip())
    print('OK %.1f s'%(monotonic()-t),flush=True)
def verify():
    with TemporaryDirectory() as tmp:
        for p in sorted(Path('.').glob('*.cpp')):
            exe=Path(tmp)/p.stem
            check(['g++','-O3','-std=c++17',p,'-o',exe])
            check([exe], 'deriv.txt' if p.stem=='derivative_sieve' else None)
    for p in sorted(Path('.').glob('*.py')):
        if p.name not in ['verify.py','groups.py']:
            check([sys.executable,'-B',p])
    print('All checks completed.')
if __name__=='__main__':verify()
