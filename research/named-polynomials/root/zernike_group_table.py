"""Expand the certificate and the exceptional-case theorems into one row per radial polynomial."""
from pathlib import Path
import csv
from collections import Counter

def group(k,a,certificate):
    degree=str(2*k)
    if certificate=="full":
        return "C2^k semidirect S_k", degree
    if k==2 and a in (2,23,146):
        return "C4",degree
    if k==2 and a in (6,47):
        return "C2 x C2","2 + 2"
    if (k,a) in ((3,4),(3,70)):
        return "C2^3 semidirect A3",degree
    if (k,a) in ((4,6),(10,6)):
        return "subgroup of C2^k semidirect S_k defined by (-1)^sum(v) = sign(pi)",degree
    if a==0 and 3<=k<=12:
        degrees="2 + "+str(2*k-2) if k%2 else degree
        return "C2^k semidirect W_floor(k/2)",degrees
    raise AssertionError((k,a,certificate))

if __name__=="__main__":
    root=Path(__file__).resolve().parent
    with (root/"zernike.csv").open() as input_file, (root/"zernike-case-groups.csv").open("w",newline="") as output_file:
        records=list(csv.DictReader(input_file))
        assert len(records)==1812
        assert len({(r["k"],r["a"]) for r in records})==1812
        write=csv.writer(output_file)
        write.writerow(("k","a","Galois group over Q of R_(a+2k)^a(r)/r^a","irreducible factor degrees over Q"))
        groups=Counter()
        for record in records:
            k,a=int(record["k"]),int(record["a"])
            name,degrees=group(k,a,record["signed_group_status"])
            write.writerow((k,a,name,degrees))
            groups[name]+=1
        assert sorted(groups.values())==[2,2,2,3,10,1793]
        print(dict(groups))
