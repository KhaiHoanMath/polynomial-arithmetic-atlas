"""Check witness table sizes, index coverage, and declared partial ranges."""
import json
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    with (HERE / name).open(encoding='utf-8') as source:
        return json.load(source)


def is_prime(n):
    return n > 1 and all(n % p for p in range(2, isqrt(n) + 1))


def reached(indices, first, select):
    n = first
    while not select(n) or n in indices:
        n += 1
    return n


def main():
    info = load('coverage.json')
    if not __debug__:
        raise RuntimeError('Run without -O or -OO.')
    tables = {}
    for name in ('mirimanoff_certificates.json', 'mirimanoff_large_certificates.json'):
        rows = load(name)
        values = {record['n'] for record in rows}
        assert len(rows) == len(values)
        tables[name] = values
    all_indices = set().union(*tables.values())
    assert 7 not in all_indices
    assert len(all_indices) == info['mirimanoff_unique_indices']
    assert reached(all_indices, 6, lambda n: n != 7) == info['first_missing_integer_index']
    assert reached(all_indices, 11, is_prime) == info['first_missing_prime_index']
    assert reached(all_indices, 10001, is_prime) == info['first_missing_prime_above_10000']
    for name, count in info['mirimanoff_table_records'].items():
        assert len(tables[name]) == count
    knots = {(record['a'], record['b']) for record in load('jones_certificates.json')}
    assert knots == {(a, b) for b in range(3, 113) for a in range(2, b)
                     if a+b <= 112 and gcd(a, b) == 1}
    ramanujan = load('ramanujan_certificates.json')
    assert len(ramanujan) == info['ramanujan_bound']
    assert {r['k'] for r in ramanujan} == set(range(1, info['ramanujan_bound'] + 1))
    for r in ramanujan:
        assert not r['constraints']
        assert r['extra_quadratics'] == [t for t, d in [(-1, 2), (-3, 3)] if not r['k'] % d]
    print(json.dumps(info, indent=2))


if __name__ == '__main__':
    main()
