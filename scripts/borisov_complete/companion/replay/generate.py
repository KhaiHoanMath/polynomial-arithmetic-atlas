"""Optionally export the cut coordinates used in the original search.

The standalone replay trusts no sign decisions from this program.
It can also be used to validate a different subdivision certificate.
"""
import gzip
import sys
from pathlib import Path
from math import gcd
from io import BytesIO
from collections import Counter

if not __debug__:
    raise SystemExit('Run without -O.')
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "verification"))
import small, large


class Recorder:
    """Record a depth-first traversal with upper child visited first."""
    def __init__(self):
        self.events=Counter()
        self.stream=BytesIO()
        self.parent=None

    def observe(self, box, outcome):
        if self.parent is not None:
            # The first child of an unresolved node has exactly one
            # lower coordinate changed. Recover its exact dyadic value.
            i, = [k for k in range(6) if self.parent[k]!=box[k]]
            assert i in (0,2,4) and self.parent[i]<box[i]<self.parent[i+1]
            axis=1+i//2
            m,d=box[i].as_integer_ratio()
            assert d>0 and d&(d-1)==0
            self.stream.write(f"{axis} {m} {d.bit_length()-1}\n".encode('ascii'))
            self.events[axis]+=1
            self.parent=None
        if outcome:
            self.stream.write(b'0\n')
            self.events[0]+=1
        else:
            self.parent=box


def main():
    record=Recorder()
    fixed=small.evaluate
    varying=large.evaluate
    def trace_fixed(u,v,box):
        outcome,info=fixed(u,v,box)
        record.observe(box,outcome)
        return outcome,info
    def trace_varying(box,which,cap):
        outcome,info=varying(box,which,cap)
        record.observe(box,outcome)
        return outcome,info
    small.evaluate=trace_fixed
    large.evaluate=trace_varying
    try:
        for u in range(2,36):
            for v in range(2,36):
                if gcd(u,v)==1:
                    res=small.cover(u,v)
                    assert res['certified'] and record.parent is None
        for side in [0,1]:
            res=large.cover(side)
            assert res['certified'] and record.parent is None
    finally:
        small.evaluate=fixed
        large.evaluate=varying
    print("Leaves and cuts by coordinate", dict(record.events))
    print("Records", sum(record.events.values()))
    target=here/'splits.txt.gz'
    data=record.stream.getvalue()
    if target.exists():
        if gzip.decompress(target.read_bytes())==data:
            print('Reproduced the supplied cut coordinates exactly.')
            return
        target=here/'regenerated.txt.gz'
    target.write_bytes(gzip.compress(data,mtime=0))
    print("Wrote",target)


if __name__=='__main__':
    main()
