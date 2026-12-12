"""Replay the second volume and run the web edition's additional checks."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import csv
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
MANIFEST = "a196d2c9353328d60564bcbb022103a0f6837aa71d8bd14a5f733ef366c5e46a"


def stage(folder):
    manifest = (ROOT / 'SHA256SUMS').read_text(encoding='ascii')
    if sha256(manifest.encode('ascii')).hexdigest() != MANIFEST:
        raise ValueError("Changed input manifest")
    for line in manifest.splitlines():
        digest, name = line.split('  ', 1)
        data = (ROOT / name).read_bytes().replace(b'\r\n', b'\n')
        # Restore the supplied CSV line endings and five final blank lines.
        if name == 'audit/Galois_audit.csv':
            data = data.replace(b'\n', b'\r\n')
        if sha256(data).hexdigest() != digest:
            data += b'\n'
            if sha256(data).hexdigest() != digest:
                raise ValueError("Changed input " + name)
        (folder / name).parent.mkdir(exist_ok=True, parents=True)
        (folder / name).write_bytes(data)
    print("Verified the 24 supplied calculation and audit files.", flush=True)


def check_selection(folder):
    snapshot = ROOT.parents[1] / 'content/galois-ii-audit.json'
    with (folder / 'audit/Galois_audit.csv').open(encoding='utf-8', newline='') as file:
        rows = [dict(id=row['id'], original=row['original'], outcome=row['outcome'],
                     articles=row['articles'].split(', ') if row['articles'] else [])
                for row in csv.DictReader(file)]
    assert json.loads(snapshot.read_text(encoding='utf-8'))['records'] == rows


def main():
    if not __debug__:
        raise SystemExit('Run Python with assertions enabled')
    env = os.environ.copy()
    for name in ('PYTHONPATH', 'PYTHONOPTIMIZE', 'PYTHONSAFEPATH'):
        env.pop(name, None)
    env.update(PYTHONHASHSEED='0', PYTHONDONTWRITEBYTECODE='1')
    with TemporaryDirectory(prefix='atlas-ii-') as tmp:
        folder = Path(tmp)
        stage(folder)
        check_selection(folder)

        def run(script):
            result = subprocess.check_output([sys.executable, '-B', str(script)],
                                             cwd=folder, env=env, text=True)
            print(script.name, result, sep='\n', flush=True)
            return result

        run(folder / 'audit/check_selection.py')
        actual = run(folder / 'verify.py')
        if actual != (folder / 'verification.txt').read_text(encoding='utf-8'):
            raise ValueError('Changed certificate transcript')
        checks = sorted((ROOT / 'diagnostics').glob('*.py'))
        if len(checks) != 18:
            raise ValueError('Incomplete set of independent checks')
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(run, checks))
        print("Volume II replay, inventory and 18 additional checks passed.")


if __name__ == '__main__':
    main()
