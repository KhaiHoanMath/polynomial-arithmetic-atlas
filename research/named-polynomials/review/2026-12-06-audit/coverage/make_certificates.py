#!/usr/bin/env python3
"""Record explicit coefficient/factor witnesses; all arrays are ascending."""
import json
from pathlib import Path
R=Path(__file__).parent
rows=[
 dict(type='F4',polynomial=[1,24,55,24,1],residual=[1,24,55,24,1],trace=[53,24,1],forced=[],pair_certificates=[dict(p=17,factors=[[2,7,1]])],flip_certificate=dict(p=11,factors=[[3,1],[4,1],[1,-5,1]])),
 dict(type='E6',polynomial=[1,36,204,351,204,36,1],residual=[1,36,204,351,204,36,1],trace=[279,201,36,1],forced=[],pair_certificates=[dict(p=2,factors=[[1,1,0,1]]),dict(p=11,factors=[[-1,1],[-4,4,1]])],flip_certificate=dict(p=113,factors=[[2,1],[4,1],[-56,1],[-28,1],[1,1,1]])),
 dict(type='E7',polynomial=[1,63,546,1470,1470,546,63,1],residual=[1,62,484,986,484,62,1],trace=[862,481,62,1],forced=[[1,1]],pair_certificates=[dict(p=3,factors=[[1,1,-1,1]]),dict(p=37,factors=[[-1,1],[-11,-11,1]])],flip_certificate=dict(p=229,factors=[[39,1],[47,1],[77,1],[-113,1],[1,12,1]])),
 dict(type='E8',polynomial=[1,120,1540,6120,9518,6120,1540,120,1],residual=[1,120,1540,6120,9518,6120,1540,120,1],trace=[6440,5760,1536,120,1],forced=[],pair_certificates=[dict(p=13,factors=[[5,1,2,3,1]]),dict(p=41,factors=[[-4,1],[-11,-18,1,1]]),dict(p=3,factors=[[1,1],[-1,1],[1,0,1]])],flip_certificate=dict(p=101,factors=[[33,1],[49,1],[-48,1],[-40,1],[-27,1],[-15,1],[1,-34,1]])),
 dict(type='H3',polynomial=[1,15,15,1],residual=[1,14,1],trace=[14,1],forced=[[1,1]],pair_certificates=[],flip_certificate=dict(p=5,factors=[[1,4,1]])),
 dict(type='H4',polynomial=[1,60,158,60,1],residual=[1,60,158,60,1],trace=[156,60,1],forced=[],pair_certificates=[dict(p=11,factors=[[2,5,1]])],flip_certificate=dict(p=13,factors=[[5,1],[-5,1],[1,-5,1]])),
]
(R/'coxeter_narayana_certificates.json').write_text(json.dumps({'coefficient_order':'ascending','base_field':'Q','cases':rows},indent=2)+'\n')
