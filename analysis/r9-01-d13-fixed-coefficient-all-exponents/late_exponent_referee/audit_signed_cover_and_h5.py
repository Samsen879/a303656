#!/usr/bin/env python3
"""Compare independently generated local tables and close the sole h<9 case."""
import argparse
import json
import math
import time
from pathlib import Path


def read(path):
    return json.loads(path.read_text())


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--constants',type=Path,required=True)
    ap.add_argument('--independent',type=Path,required=True)
    ap.add_argument('--peer',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    start=time.perf_counter(); cpu=time.process_time()
    c={k:int(v,16) if isinstance(v,str) else v for k,v in read(args.constants).items()}
    ours=read(args.independent/'independent_coverage_receipt.json')
    peer=read(args.peer/'coverage_receipt.json')
    assert ours['panel']==peer['requested_fixed_panel']
    assert ours['bound']==peer['max_abs_exponent']==63066
    peer_rows={r['prime']:r for r in peer['prime_tables']}
    compared=[]
    for r in ours['tables']:
        q=peer_rows[r['prime']]
        assert (r['status']=='GOOD') == q['usable']
        if r['status']!='GOOD':
            assert r['prime']==103
            continue
        assert r['ordinary_zero_counts']==q['root_counts_by_exponent_residue']
        assert r['ordinary_first_zero_x']==q['first_root_halfangle_by_exponent_residue']
        assert r['ordinary_root_free_residues']==q['root_free_exponent_residues_mod_p_plus_1']
        assert r['lambda']==q['anchor_lambda_mod_p']
        compared.append(r['prime'])
    assignments=read(args.independent/'independent_signed_witnesses.json')
    assert [a for a in assignments if a[1] is not None]==read(args.peer/'first_prime_assignment.json')
    assert len(assignments)==126132
    assert [n for n,p in assignments if p is None]==[-48271]
    remaining=read(args.peer/'remaining_exponents.json')
    assert remaining['positive']==[] and remaining['negative_signed']==[-48271]
    bound=2103**2*(c['Omega']//136)
    assert 9**48271>bound and 5**48271<=bound
    assert 5**63066<=bound<5**63067
    points=[]
    for h in [1,5]:
        for X in range(-h,h+1):
            for Y in range(-h,h+1):
                if X*X+Y*Y!=h*h or math.gcd(math.gcd(abs(X),abs(Y)),h)!=1:
                    continue
                ln=X*c['L']-Y*c['T']; tn=Y*c['L']+X*c['T']
                un=X*c['u']-Y*c['v']; vn=Y*c['u']+X*c['v']
                record={'X':X,'Y':Y,'h':h,
                  'L_T_integral':ln%h==tn%h==0,
                  'beta_integral':un%h==vn%h==0,
                  'negative_coordinate_remainders':[ln%h,tn%h],
                  'beta_remainders':[un%h,vn%h],
                  'original_L_window':h*c['L0']<=ln<=h*c['L1'],
                  'T_positive':tn>0,
                  'original_lower_t_trace':tn*c['t0']>=h*(c['t0']**2-13*c['S']),
                  'original_upper_t_trace':tn*c['t1']<=h*(c['t1']**2-13*c['S'])}
                assert not (record['L_T_integral'] and record['original_L_window'])
                points.append(record)
    assert sum(p['h']==1 for p in points)==4
    assert sum(p['h']==5 for p in points)==8
    window_points=[p for p in points if p['original_L_window']]
    assert [(p['X'],p['Y'],p['h']) for p in window_points]==[(3,-4,5)]
    p=window_points[0]
    assert not p['L_T_integral'] and p['T_positive']
    assert p['original_lower_t_trace'] and p['original_upper_t_trace']
    receipt={'status':'PASS_ALL_NONZERO_EXPONENTS_MOTHER_EXCLUSION',
      'compared_ordinary_tables_at_primes':compared,
      'all_126132_signed_first_witness_assignments_identical':True,
      'finite_certificate_remaining_exponents':[-48271],
      'height_n_48271_forces_h_below_9':True,
      'primitive_norm_one_denominator_classification_below_9':
        'h odd; h=3,7 are inert and force a common divisor; hence h=1 or5',
      'complete_h1_h5_phase_controls':points,
      'single_remaining_exponent_eliminated_by_native_integrality_and_original_L_window':True,
      'tail_63067_verified':True,
      'theorem_scope':'All n!=0: no original physical integer mother axis on W=F_(1103/1000)(theta^n) W*. This is not a claim that every graph has no nonanchor rational coupling point.',
      'no_dynamic_prime_panel_expansion':True,
      'wall_seconds':time.perf_counter()-start,'cpu_seconds':time.process_time()-cpu}
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'signed_coverage_h5_referee.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({'status':receipt['status'],'compared_tables':len(compared),
      'signed_assignments':len(assignments),'single_physical_fractional_control':p,
      'wall_seconds':receipt['wall_seconds'],'cpu_seconds':receipt['cpu_seconds']},indent=2))


if __name__=='__main__':
    main()
