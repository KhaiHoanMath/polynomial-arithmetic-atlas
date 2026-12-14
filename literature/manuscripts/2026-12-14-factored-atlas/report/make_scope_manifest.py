from pathlib import Path
import csv,json
ROOT=Path(__file__).resolve().parents[1]
COMMIT='684a27f6a021f1de66c8d5445e5537216de23592'
SCOPES=[
 ('quadratic-rational-fibers','Big q-Laguerre, zero second shape','Every quadratic rational map, all indices, powers and nonzero levels; rational full-orbit products and all square-map boundaries.','quadratic_maps/quadratic_zero_shape.tex'),
 ('cyclic-rational-fibers','Big q-Laguerre, zero second shape','G=M(H^d) with M,H in PGL_2(k), every degree, index, power and nonzero level; rational full orbits and all power boundaries.','cyclic_maps/cyclic_zero_shape.tex'),
 ('dickson-fibers','Big q-Laguerre, zero second shape','Every Dickson D_e(X,a), a nonzero, all indices, levels and powers; rational full-orbit products, including e=1,2.','dickson/dickson_joint_groups.tex'),
 ('morse-rational-fibers','Big q-Laguerre, zero second shape','Every rational map U/V whose finite branch values each have exactly one ramified point of index two, all other points unramified; infinity unrestricted; at least one nonzero finite branch value. Every parameter power and all levels with pairwise non-torsion quotients. Includes all Morse polynomials with a nonzero critical value, all infinite-order q, and the quadratic-square boundary in the quadratic chapter. Also every rational trinomial shift, all nonzero rational q,D and d>=2,n,s>=1.','morse/morse_scaled_fibers.tex'),
 ('singular-meixner-affine','Meixner','Every negative integral shape -j, n>=j+1; all rational affine shifts A*X^d+B, A,D nonzero, both direct and native parameter powers, including both distinguished shifts.','graph/meixner_singular_joint_groups.tex; signed_kummer/signed_rational_meixner.tex'),
 ('carlitz-root-blocks','Al-Salam-Carlitz I and II','Every root-of-unity order ell, indices m*ell and m*ell+1, every affine spectral shift and both independent powers; every index at q=-1.','tutte/carlitz_joint_all_shifts.tex'),
 ('alternative-charlier-root-blocks','Alternative q-Charlier','Every root-of-unity order ell, indices m*ell and m*ell+1, every affine spectral shift and both independent powers; every index at q=-1.','tutte/alternative_q_charlier_minus_one_joint.tex; tutte/alternative_q_charlier_higher_root_blocks.tex'),
 ('newton-quadratic-boundary','Newton polynomials','(A*X^(2d)+B*t^m)^2-C*X^(2d), every nonzero rational A,B,C and d,m>=1.','newton/newton_quadratic_joint_groups.tex'),
]
MAP={
 'big-q-laguerre-zero-shape-rational-factorization':[s[0] for s in SCOPES[:4]],
 'meixner-fixed-shape-polynomial-compositions':['singular-meixner-affine'],
 'meixner-fixed-shape-coordinate-powers':['singular-meixner-affine'],
 'al-salam-carlitz-fixed-complex-base-polynomial-compositions':['carlitz-root-blocks'],
 'alternative-q-charlier-fixed-complex-base-polynomial-compositions':['alternative-charlier-root-blocks'],
 'newton-fixed-data-polynomial-compositions':['newton-quadratic-boundary']}
REMAIN={
 'big-q-laguerre-zero-shape-rational-factorization':'Arbitrary rational maps outside the exact quadratic, split cyclic, Dickson and Morse theorems.',
 'meixner-fixed-shape-polynomial-compositions':'Arbitrary complex shapes and general polynomial maps outside the stated affine-power scope.',
 'meixner-fixed-shape-coordinate-powers':'Arbitrary complex nonsingular shapes outside previously retained positive-shape results.',
 'al-salam-carlitz-fixed-complex-base-polynomial-compositions':'Non-torsion bases with general compositions, higher residual degrees 2,...,ell-1, and other spectral maps.',
 'alternative-q-charlier-fixed-complex-base-polynomial-compositions':'Non-torsion bases with general compositions, higher residual degrees 2,...,ell-1, and other spectral maps.',
 'newton-fixed-data-polynomial-compositions':'Longer Newton arrays and other polynomial compositions outside the stated quadratic boundary.'}

def main():
    source=json.loads((ROOT/'audit/not_determined_clean.json').read_text())
    rows=[dict(r) for r in source if r['outcome'] in ['Factored as specified','Factorization criterion']]
    assert len(rows)==16
    for r in rows:
        r.update(completed_scope_ids=MAP.get(r['id'],[]),full_catalogue_scope_completed=False,
          remaining_scope=REMAIN.get(r['id'],'No completion claimed here; original scope and prior results remain as stated.'))
    scopes=[dict(zip(['id','family','parameters','proofs'],s),theorem_scope_complete=True,
       result='Complete factors and multiplicities, geometric group, exact constants, and all arithmetic root permutations under the written hypotheses.',
       base_field='The specified k(t); Q(t) for rational arithmetic statements and algebraically closed constants for geometric statements.') for s in SCOPES]
    data=dict(date='2026-12-14',repository_commit=COMMIT,catalogue_records=839,
      strict_not_determined=28,factorization_records=16,completed_exact_scopes=8,
      affected_catalogue_records=6,complete_scopes=scopes,catalogue_records_reviewed=rows,
      scope_policy='Each theorem is complete within its written hypotheses. No broader catalogue record is declared fully completed. Zero-shape root-of-unity extensions exceed the original non-torsion-base hypothesis and are separately justified. No historical novelty is inferred from a catalogue label.')
    output=ROOT.parent/'output';output.mkdir(exist_ok=True)
    for folder in [ROOT/'report',output]:
        (folder/'Factored_Atlas_scope_manifest_2026-12-14.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
        with (folder/'Factored_Atlas_scope_manifest_2026-12-14.csv').open('w',newline='') as f:
            fields=['id','title','outcome','galois_status','completed_scope_ids','full_catalogue_scope_completed','remaining_scope','link']
            writer=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');writer.writeheader()
            for r in rows:writer.writerow(dict(r,completed_scope_ids='; '.join(r['completed_scope_ids'])))
    print('Saved eight complete theorem scopes against sixteen original catalogue records.')

if __name__=='__main__':main()
