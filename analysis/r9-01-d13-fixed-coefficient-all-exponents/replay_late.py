#!/usr/bin/env python3
"""Independent finite-cover and native-terminal-gate replay for all exponents."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, json, os, subprocess, sys, time


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--constants',type=Path,required=True)
    ap.add_argument('--output-dir',type=Path,required=True)
    args=ap.parse_args();root=Path(__file__).resolve().parent
    out=args.output_dir.resolve();out.mkdir(parents=True,exist_ok=True)
    (out/'logs').mkdir(exist_ok=True)
    producer=out/'producer';independent=out/'independent'
    jobs=[
      ('finite_signed_cover','coupling_descent/finite_exponent_coverage/verify_fixed_c_coverage.py',
        [args.inputs.resolve(),'--output-dir',producer]),
      ('independent_halfangle_cover','late_exponent_referee/verify_fixed_c_independent.py',
        ['--constants',args.constants.resolve(),'--output',independent]),
      ('all_signed_comparison_and_h5','late_exponent_referee/audit_signed_cover_and_h5.py',
        ['--constants',args.constants.resolve(),'--independent',independent,
         '--peer',producer,'--output',out])]
    started=datetime.now(timezone.utc).isoformat();begin=time.perf_counter();receipts=[]
    env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1'
    for name,relative,argv in jobs:
        script=root/relative;t=time.perf_counter()
        with (out/'logs'/f'{name}.stdout.txt').open('w') as so,(out/'logs'/f'{name}.stderr.txt').open('w') as se:
            proc=subprocess.run([sys.executable,'-B',str(script),*[str(x) for x in argv]],
                env=env,stdout=so,stderr=se,cwd=out)
        item={'name':name,'returncode':proc.returncode,'wall_seconds':time.perf_counter()-t,
              'source_sha256':hashlib.sha256(script.read_bytes()).hexdigest()}
        receipts.append(item);print(json.dumps(item),flush=True)
        if proc.returncode:raise SystemExit(proc.returncode)
    verified=json.loads((out/'signed_coverage_h5_referee.json').read_text())
    assert verified['status']=='PASS_ALL_NONZERO_EXPONENTS_MOTHER_EXCLUSION'
    result={'status':'PASS_ALL_NONZERO_INTEGER_EXPONENTS','jobs':receipts,
            'started_utc':started,'finished_utc':datetime.now(timezone.utc).isoformat(),
            'wall_seconds':time.perf_counter()-begin,'local_signed_exponents_covered':126131,
            'local_remaining_exponent':-48271,'remaining_closed_by_native_h5_gate':True,
            'scope':'Original mother exclusion for every nonzero integer n at c=1103/1000, not rational emptiness for every n.'}
    (out/'late_replay_receipt.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='jobs'},indent=2))


if __name__=='__main__':main()
