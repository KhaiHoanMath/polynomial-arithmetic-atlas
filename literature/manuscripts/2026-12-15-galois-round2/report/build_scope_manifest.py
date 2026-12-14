#!/usr/bin/env python3
"""Build an exact scope ledger without altering broad Atlas statuses."""
import csv, json, pathlib

ROOT=pathlib.Path(__file__).resolve().parents[1]
COMMIT='dc68dc08948a508e7aefd8cd78d92d72fb92613c'
BASE='https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#'
scopes=[]
def add(code,title,parents,scope,kind,proof):
    scopes.append(dict(code=code,title=title,parent_records=parents,
        exact_scope=scope,classification=kind,proof_files=proof,
        status='complete within the stated scope',
        broad_parent_status='retain Not determined',
        repository_commit=COMMIT))

ZERO='big-q-laguerre-zero-shape-rational-factorization'
add('S01','All symmetric rational spectral maps',[ZERO],
    'G=U/V in Q(X), degree d>=2, geometric monodromy S_d; every n,s>=1, D!=0, rational q!=0,+1,-1. Both discriminant cases, all constants and all root actions.',
    'closed arithmetic and geometric classification',
    ['symmetric/symmetric_scaled_covers.tex'])
add('S02','All coprime trinomial spectral maps',[ZERO],
    'G=X^d+uX^a+v, d>=2, 1<=a<d, gcd(a,d)=1, u!=0, rational u,v; every scaled progression and parameter power, including the full alternating boundary.',
    'closed arithmetic and geometric classification',
    ['symmetric/coprime_trinomials.tex'])
add('S03','Every rational cubic spectral map',[ZERO],
    'Every rational function G in Q(X) of degree 3; all n,s>=1, rational D!=0 and q!=0,+1,-1. Pure-cube arithmetic factorization included.',
    'closed arithmetic and geometric classification',
    ['symmetric/all_rational_cubic_maps.tex'])
add('S04','Every geometrically indecomposable rational quartic',[ZERO],
    'Every rational G of degree 4 indecomposable over Qbar, hence geometric group A4 or S4; all scaled progressions and parameter powers, including the tetrahedral common-cubic exception.',
    'closed arithmetic and geometric classification',
    ['symmetric/symmetric_scaled_covers.tex','symmetric/all_A4_rational_maps.tex'])
add('S05','Every geometrically cyclic rational spectral map',[ZERO],
    'Every rational G of geometric monodromy C_d, d>=2, including nonsplit forms; all progression levels and positive powers; pure-power boundary evaluated by signed rational Kummer matrices.',
    'closed arithmetic and geometric classification',
    ['symmetric/cyclic_scaled_covers.tex'])
add('S06','Alternating rational spectral maps',[ZERO],
    'Every rational G of geometric monodromy A_d for d>=5; all non-torsion rational levels and positive powers. Explicit odd-degree polynomial family and its A_9 products included.',
    'closed arithmetic and geometric classification',
    ['symmetric/alternating_scaled_covers.tex'])
add('S07','Klein-four quartics with overlapping scaled branches',[ZERO],
    'G=[q^2(X^4+1)+2q(q+2)X^2]/[X^4+2(2q+1)X^2+1], q rational !=0,+1,-1; all n,s>=1 and D!=0. Exact C2 ranks, triangle relations and constant Q(sqrt(-q)).',
    'closed arithmetic and geometric classification',
    ['symmetric/klein_four_overlap_family.tex'])

CONIC_PARENTS=[
 'al-salam-carlitz-fixed-base-rational-compositions-and-powers',
 'q-charlier-fixed-base-rational-compositions-and-powers',
 'q-meixner-fixed-shape-rational-compositions-and-powers',
 'quantum-q-krawtchouk-rational-compositions-and-powers',
 'affine-q-krawtchouk-rational-compositions-and-powers',
 'big-q-laguerre-fixed-shape-rational-compositions-and-powers',
 'q-laguerre-fixed-base-rational-compositions-and-powers']
add('C01','Powered distinct-pole Newton-conic parametrizations',CONIC_PARENTS,
    'J(H)=H^2-bH+c, H=AX^d+B, T=Dt^m; F+=TJ(H)-kappa H, F-=TJ(H)-kappa(b-H). Nonzero b,c,kappa,A,D and b^2!=4c; every B,d,m. Eight named q-family transfers with their stated admissibility conditions.',
    'closed geometric classification and exact arithmetic actions; rational constants evaluated by a finite matrix',
    ['rational_exceptions/newton_conic_joint_groups.tex'])
add('C02','Symmetric distinct-pole Newton-conic boundary',[],
    'The zero-middle-coefficient boundary b=0, with c,kappa,A,D nonzero and every B,d,m. Exact nonsplitting criterion at B^2=c; rational arithmetic evaluated in closed form. Includes the Cayley rational substitution in even-index Carlitz at q=-1, outside the existing infinite-order-base rational parent.',
    'closed arithmetic and geometric classification for rational coefficients; exact constants/actions over every stated coefficient field',
    ['rational_exceptions/symmetric_newton_conic_boundary.tex'])
add('C03','Coalesced-pole Newton-conic boundary',[p for p in CONIC_PARENTS if not p.startswith('al-salam-carlitz')],
    'The boundary b^2=4c with b,c,kappa,A,D nonzero, every B,d,m; exact even-power factor splitting, all field intersections, nonsplit extensions, constants and arithmetic actions. Includes the exceptional q-Charlier value q=-1/3 and admissible double-pole transfers. Together C01-C03 cover all smooth conics in the stated affine-power parametrization.',
    'closed geometric classification and exact arithmetic actions; rational constants evaluated by a finite matrix',
    ['rational_exceptions/coalesced_pole_newton_conic.tex'])

KP=['krawtchouk-fixed-cutoff-rational-compositions-and-powers',
    'meixner-fixed-shape-rational-compositions-and-powers']
add('K01','Reciprocal Krawtchouk and negative-shape Meixner conics',KP,
    'N>=2, G=-N/((AX^d+B)^2-1), c=Dt^m, A,D nonzero rational, B rational, d,m>=1. Closed formulas for B!=+1,-1 and for N=2,4 at every shift.',
    'closed arithmetic and geometric classification',
    ['krawtchouk/krawtchouk_conic_joint_groups.tex'])
add('K02','All remaining Krawtchouk unit shifts',KP,
    'Same reciprocal-conic family, every N>=2 and B=+1 or -1. Exact arithmetic group determined by one explicit binomial factorization over Q(zeta_d,sqrt(1-N)); termination, all phase actions and N=243,d=5 example proved.',
    'complete effective arithmetic classification; closed geometric group',
    ['krawtchouk/krawtchouk_unit_shift_effective.tex','krawtchouk/compute_unit_shift.py'])

CP='al-salam-carlitz-fixed-complex-base-polynomial-compositions'
AP='alternative-q-charlier-fixed-complex-base-polynomial-compositions'
add('R01','Carlitz quadratic residuals at all roots of unity',[CP],
    'Primitive q of order ell>=3, n=m ell+2 with m>=1; Y=AX^d+B and a=Dt^s, every shift and positive d,s. Both types, full block, residual, every intersection and arithmetic action. Together with retained residual 0 and 1 proofs, every index at primitive cube roots.',
    'closed geometric groups and exact arithmetic constants/actions',
    ['root_blocks/carlitz_quadratic_residual_all_shifts.tex','retained/carlitz_joint_all_shifts.tex'])
add('R02','Alternative q-Charlier quadratic residuals at all roots of unity',[AP],
    'Primitive q of order ell>=3, n=m ell+2; every shifted spectral power and parameter power. Full and residual fields geometrically disjoint for every shift. With retained residual 0 and 1, every index at primitive cube roots.',
    'closed geometric groups and exact arithmetic constants/actions',
    ['root_blocks/alternative_q_charlier_quadratic_residual.tex','retained/alternative_q_charlier_higher_root_blocks.tex'])
add('R03','Carlitz cubic residuals at every primitive order',[CP],
    'Every primitive q of order ell>=4, n=m ell+3, every shift and both positive powers; exact joint fields and arithmetic actions. Combining residuals 0,1,2,3 completes every index at q=+i,-i. Every single cubic residual is included as well.',
    'closed geometric groups and exact arithmetic constants/actions',
    ['root_blocks/carlitz_cubic_all_orders_all_shifts.tex','root_blocks/carlitz_quadratic_residual_all_shifts.tex','retained/carlitz_joint_all_shifts.tex'])
add('R04','Alternative q-Charlier cubic residuals at every primitive order',[AP],
    'Every primitive q of order ell>=4, n=m ell+3, every affine shift and both positive powers. Full block and cubic residual are geometrically disjoint at every shift, with exact arithmetic constants and root actions. Combining residuals 0,1,2,3 completes every index at q=+i,-i.',
    'closed geometric groups and exact arithmetic constants/actions',
    ['root_blocks/alternative_q_charlier_cubic_all_shifts.tex','root_blocks/alternative_q_charlier_quadratic_residual.tex','retained/alternative_q_charlier_higher_root_blocks.tex'])

records=json.loads((ROOT/'audit/not_determined_snapshot.json').read_text())
parents=[]
for rec in records:
    if rec.get('outcome') not in ['Factored as specified','Factorization criterion']:
        continue
    related=[s['code'] for s in scopes if rec['id'] in s['parent_records']]
    parents.append(dict(id=rec['id'],title=rec['title'],
        atlas_factor_status=rec['outcome'],atlas_galois_status='Not determined',
        completed_subscopes='; '.join(related),
        continuation_result=('complete new subscopes' if related else 'no new completion in this continuation'),
        parent_status_recommendation='retain Not determined',
        url=BASE+rec['id'],repository_commit=COMMIT))
assert len(parents)==15, (len(parents),[x.get('outcome') for x in records])
assert sum(bool(p['completed_subscopes']) for p in parents)==12
for scope in scopes:
    for f in scope['proof_files']:
        assert (ROOT/f).is_file(),f
out=ROOT/'report'
(out/'Completed_Galois_scopes_2026-12-14.json').write_text(json.dumps({
    'date':'2026-12-14','repository_commit':COMMIT,
    'scope_counts':{'total':len(scopes),'mapped_to_catalogue':sum(bool(s['parent_records']) for s in scopes),'additional_supporting_scopes':sum(not s['parent_records'] for s in scopes)},
    'meaning_of_complete':'Every parameter in the explicitly stated scope is covered; broader parent records are not claimed complete.',
    'parents':parents,'completed_scopes':scopes},indent=2,ensure_ascii=False)+'\n')
with (out/'Atlas_factor_Galois_scope_audit_2026-12-14.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(parents[0]));w.writeheader();w.writerows(parents)
print(json.dumps({'factor_parents':len(parents),'parents_with_completed_subscopes':12,'completed_scopes':len(scopes)}))
