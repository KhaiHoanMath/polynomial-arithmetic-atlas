#!/usr/bin/env python3
"""Run every exact certificate suite for the complete 2pq necklace theorem.

Every invocation runs the boundary, cube, reciprocal, and full seed checks.
There is no option to omit a suite or replace seed replay with a layout check.
"""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from time import monotonic

HERE = Path(__file__).resolve().parent


def positive_integer(value: str) -> int:
    try:
        result = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError('workers must be a positive integer') from error
    if result < 1:
        raise argparse.ArgumentTypeError('workers must be a positive integer')
    return result


def commands(workers: int) -> list[tuple[str,list[str]]]:
    """Run short structural checks first, followed by both complete long suites."""
    jobs = [
        ('Boundary and cyclotomic formula checks', 'verify_boundaries.py', []),
        ('All 53 noncube witnesses', 'verify_cubes.py', []),
        ('All 4554 reciprocal-factor exclusions', 'verify_reciprocal.py',
         ['--workers', str(workers)]),
        ('All 35 irreducibility seeds', 'verify_seeds.py',
         ['--workers', str(workers)]),
    ]
    return [(label, [sys.executable, '-u', str(HERE/script), *arguments])
            for label,script,arguments in jobs]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=positive_integer, default=2,
                        help='parallel workers for reciprocal and seed replay (default: 2)')
    args = parser.parse_args()
    if sys.flags.optimize:
        parser.error('run without -O or -OO: certificate assertions must remain enabled')
    jobs = commands(args.workers)
    for _,command in jobs:
        if not Path(command[2]).is_file():
            parser.error(f'missing certificate script: {command[2]}')
    environment = os.environ.copy()
    # Child interpreters must keep assertions even if an embedding host ignored
    # an inherited PYTHONOPTIMIZE setting when starting this interpreter.
    environment.pop('PYTHONOPTIMIZE', None)
    start = monotonic()
    results = []
    for position,(label,command) in enumerate(jobs,1):
        print(f'[{position}/{len(jobs)}] {label}', flush=True)
        check_start = monotonic()
        try:
            subprocess.run(command, cwd=HERE, env=environment, check=True)
        except subprocess.CalledProcessError as error:
            print(f'Certificate suite failed: {label} (exit {error.returncode})',
                  file=sys.stderr, flush=True)
            return error.returncode if error.returncode > 0 else 1
        results.append({'script':Path(command[2]).name,
                        'seconds':round(monotonic()-check_start,3)})
    print(json.dumps({'complete':True, 'workers':args.workers, 'suites':results,
                      'seconds':round(monotonic()-start,3)}), flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
