#!/usr/bin/env python3
"""Map every supplied round2 result to public family notes and scoped records."""
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'content/named-updates/2026-12-13-complete-families'
SEED_H=['continuous-dual-hahn-rational-sum-groups','continuous-dual-hahn-fractional-sum-groups','continuous-dual-hahn-integral-sum-groups']
SEED_M=['meixner-positive-shape-groups','meixner-all-complex-shifts']
SEED_W=['wilson-positive-pair-groups']
def record(families,ids,proofs,note=''):
 return dict(families=families,entryIds=ids,proofs=proofs,scopeNote=note)
mapping={
 'WD13_SIGNED_ALL_POWERS':record(['signed-divisor'],['weighted-divisor-all-prime-step-powers'],['weighted-divisor-prime-step-powers'],'The complete signed degree-thirteen sector is included in the single unbounded prime-step record, not counted as a separate highlight.'),
 'WD_PRIME_STEP_ALL_POWERS':record(['signed-divisor'],['weighted-divisor-all-prime-step-powers'],['weighted-divisor-prime-step-powers'],'The four sufficient conditions for a symmetric seed are retained. The structural supplement gives the exact discriminant-selected formula beyond those conditions.'),
 'WALL_QCHARLIER_QLAGUERRE_BOTH_POWERS':record(['wall','q-charlier','q-laguerre'],['wall-every-positive-base-both-powers','q-charlier-every-positive-base-both-powers','q-laguerre-every-positive-base-both-powers'],['positive-q-local-monodromy','wall-positive-base-powers','q-charlier-positive-base-powers','q-laguerre-positive-base-powers'],'The joint source is separated into three family notes; the q-Laguerre parameter is the algebraic coordinate z=q^(-alpha).'),
 'LITTLE_Q_JACOBI_BOTH_POWERS':record(['little-q-jacobi'],['little-q-jacobi-positive-shape-both-powers'],['positive-q-local-monodromy','little-q-jacobi-positive-shape-powers'],'Earlier arbitrary-complex-shape translated-power formulas remain in place; this positive-shape theorem adds the stated parameter powers.'),
 'Q_HAHN_BOTH_POWERS':record(['q-hahn'],['q-hahn-positive-shape-every-cutoff-both-powers'],['q-hahn-positive-shape-powers'],'Every N>=n is included, including the grid-factor regime and the endpoint B=aq. Earlier free-second-shape formulas are preserved.'),
 'MEIXNER_ALL_NONEXCEPTIONAL_SHIFTS':record(['meixner'],['meixner-positive-shapes-nonexceptional-shifts'],SEED_M),
 'MEIXNER_DISTINGUISHED_SHIFTS':record(['meixner'],['meixner-positive-shapes-distinguished-shift-range'],SEED_M+['meixner-distinguished-shift-groups'],'The n<=4 or gcd(n,d,6)=1 restriction is retained for arbitrary positive real shapes.'),
 'MEIXNER_SIX_INTEGER_SHAPES_ALL_SHIFTS':record(['meixner'],['meixner-six-integer-shapes-every-shift'],SEED_M+['meixner-distinguished-shift-groups','meixner-six-integer-shapes'],'The direct n=1,B=0 factorization exception remains explicit.'),
 'MEIXNER_SIX_SHAPE_EXPLICIT_ARITHMETIC_ORIGINS':record(['meixner'],['meixner-six-integer-shapes-every-shift'],SEED_M+['meixner-distinguished-shift-groups','meixner-six-integer-shapes','meixner-integer-origin-arithmetic'],'Both native origins and direct B=-a, n>=2. Rational nonzero A,D remain allowed. Direct B=0 uses the complete norm table instead.'),
 'HAHN_56_RATIONAL_SUM_LINES':record(['continuous-dual-hahn'],['continuous-dual-hahn-fifty-six-rational-sum-lines'],SEED_H[:2],'The source shorthand Hahn means continuous dual Hahn. The split quadratic at {a,c}={11/8,-1/8}, n=2 is retained.'),
 'HAHN_SUM_TWO_DENOMINATOR_FAMILY':record(['continuous-dual-hahn'],['continuous-dual-hahn-sum-two-denominator-family'],SEED_H,'The reduced denominator has no prime p>=19 congruent to 3 modulo 4; primes 3,7,11 are unrestricted.'),
 'HAHN_POSITIVE_BOTH_POWERS':record(['continuous-dual-hahn'],['continuous-dual-hahn-positive-solved-shapes-both-powers'],SEED_H+['continuous-dual-hahn-positive-powers'],'The private-zero lemma holds for every positive pair; the Galois conclusion retains the solved seed-pair scope.'),
 'HAHN_ALL_57_BALANCED_SUMS':record(['continuous-dual-hahn'],['continuous-dual-hahn-positive-solved-shapes-both-powers'],SEED_H+['continuous-dual-hahn-positive-powers'],'A consequence of the positive-pair theorem, not an additional separately counted family.'),
 'HAHN_SHIFT_INTERVAL':record(['continuous-dual-hahn'],['continuous-dual-hahn-positive-morse-compositions'],SEED_H+['continuous-dual-hahn-positive-powers','continuous-dual-hahn-morse-compositions'],'Real v>−min(a,c)^2; parameter powers require v<=0.'),
 'HAHN_FIXED_MORSE_COMPOSITIONS':record(['continuous-dual-hahn'],['continuous-dual-hahn-positive-morse-compositions'],SEED_H+['continuous-dual-hahn-positive-powers','continuous-dual-hahn-morse-compositions'],'A real Morse polynomial with a largest real critical value in the stated interval. Parameter powers require that value <=0.'),
 'HAHN_GENERIC_TRANSLATION':record(['continuous-dual-hahn'],['continuous-dual-hahn-positive-morse-compositions'],SEED_H+['continuous-dual-hahn-positive-powers','continuous-dual-hahn-morse-compositions'],'The translation h remains an independent indeterminate; K is the monodromy of the fixed input polynomial.'),
 'WILSON_BOTH_PARAMETER_POWERS':record(['wilson'],['wilson-every-positive-pair-both-parameter-powers'],SEED_W+['continuous-dual-hahn-positive-powers','continuous-dual-hahn-morse-compositions','wilson-positive-morse-compositions'],'All positive real a,c; both parameters stay independent. No continuous-dual-Hahn sum restriction is inherited.'),
 'WILSON_FIXED_MORSE_COMPOSITIONS':record(['wilson'],['wilson-positive-pairs-fixed-morse-compositions'],SEED_W+['continuous-dual-hahn-positive-powers','continuous-dual-hahn-morse-compositions','wilson-positive-morse-compositions']),
 'WILSON_GENERIC_TRANSLATION':record(['wilson'],['wilson-positive-pairs-fixed-morse-compositions'],SEED_W+['continuous-dual-hahn-morse-compositions','wilson-positive-morse-compositions'],'The independent translation h is retained; no arbitrary-specialization assertion is made.'),
 'EXPLICIT_MORSE_ALL_DEGREES':record(['wilson','continuous-dual-hahn'],['wilson-positive-pairs-fixed-morse-compositions','continuous-dual-hahn-positive-morse-compositions'],SEED_H+SEED_W+['continuous-dual-hahn-positive-powers','continuous-dual-hahn-morse-compositions','wilson-positive-morse-compositions'],'G_m=X^m−mX+m for all m>=2; H_m=X^m−mX+(-1)^m(m−1) allows all stated parameter powers. The proof is repeated within each separate family note.'),
 'WILSON_COMPLEX_MORSE_NONREAL_CRITICAL_VALUE':record(['wilson'],['wilson-nonreal-morse-and-x-power-plus-x'],SEED_W+['wilson-positive-morse-compositions','wilson-nonreal-morse-compositions'],'The condition a−c not in Z is retained.'),
 'WILSON_X_POWER_PLUS_X_ALL_PARAMETER_POWERS':record(['wilson'],['wilson-nonreal-morse-and-x-power-plus-x'],SEED_W+['wilson-positive-morse-compositions','wilson-nonreal-morse-compositions'],'The full parameter-power corollary applies to X^m+X, m>=3; general complex Morse substitutions are not silently extended.')
}
source=json.loads((BASE/'source/round2/output/atlas_round2_scope_manifest_2026-12-13.json').read_text())
assert {x['result_id'] for x in source['results']}==set(mapping)
results=[dict(sourceResultId=x['result_id'],**mapping[x['result_id']]) for x in source['results']]
extra=[
 dict(deductionId='WEIGHTED_PRIME_STEP_ALL_SIGN_DISCRIMINANT_CLASSIFICATION',**record(['signed-divisor'],['weighted-divisor-all-prime-step-powers'],['weighted-divisor-prime-step-powers'],'Explicit structural supplement in the supplied proof: all signs, all odd prime steps >=5, exact A_n/S_n seed selector and the same conductor constraints. This extends the narrower sufficient-S_n scopes in the source JSON, not the source proof.')),
 dict(deductionId='ROUND1_SIGNED_QUINTIC_ALL_POWERS',**record(['signed-divisor'],['weighted-divisor-all-prime-step-powers'],['weighted-divisor-signed-quintic-powers'],'The complete s=3 case is proved in the supplied round1 report and joins the all-prime-step record.')),
 dict(deductionId='MEIXNER_POLLACZEK_POSITIVE_COMPLEX_SHIFT_COROLLARY',**record(['meixner-pollaczek'],['meixner-pollaczek-positive-shapes-coordinate-powers'],['meixner-positive-shape-groups','meixner-all-complex-shifts','meixner-pollaczek-positive-shape-groups'],'Direct affine transport of the supplied Meixner–Pollaczek seed identity and all-complex-shift theorem. The excluded shifts are exactly ±i lambda; every real shift is covered.'))
]
obj=dict(schemaVersion=1,sourceResultCount=len(results),policy='All source scopes are mapped; repeated consequences are not counted as additional broad families. Source shorthand Hahn is expanded to continuous dual Hahn.',results=results,additionalDeductions=extra)
p=BASE/'scope-map.json';body=json.dumps(obj,indent=2,ensure_ascii=False)+'\n'
if '--check' in sys.argv:
 assert p.read_text()==body,'Scope map differs from the reproducible mapping.'
else:p.write_text(body)
print('Mapped all',len(results),'round2 records and',len(extra),'explicit companion deductions')
