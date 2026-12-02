"""Validate the Wave 31 bundle and repeat the independent, bounded checks."""
from hashlib import sha1,sha256
from pathlib import Path
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent


def raw(name):
    return (ROOT/name).read_bytes()


def get(name):
    return json.loads(raw(name))


def need(value,label):
    if not value:
        raise SystemExit(label)


def main():
    manifest=get('manifest.json')
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()}
    need(actual=={*manifest['sha256'],'manifest.json'},'bundle coverage')
    for name,h in manifest['sha256'].items():
        need(sha256(raw(name)).hexdigest()==h,name)
    s=get('source-map.json')
    for row in s['sources']:
        b=raw(row['file'])
        need(sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==row['blob'],row['file'])
    receipt=get('receipts/light.json')
    need(receipt['exit_code']==0 and receipt['wall_seconds']>0,'recorded bounded run')
    for stream in ('stdout','stderr'):
        need(sha256(raw('receipts/light.'+stream)).hexdigest()==receipt[stream+'_sha256'],stream)
    want=raw('receipts/light.stdout')
    result=subprocess.check_output([sys.executable,'-I','-S','-B',str(ROOT/'light.py')],cwd=ROOT)
    need(result==want,'independent light check output')
    x=get('tools.json')
    need({k:t['this_wave_fresh_checks'] for k,t in x['tools'].items()}==json.loads(result),'machine-readable scope')
    need([r['pr'] for r in x['original_765_to_774']]==list(range(765,775)),'ten original scopes')
    need([p['pr'] for p in x['priority_first_three']]==[367,356,693],'priority heads')
    c=x['tools']['1059']['latest_count']
    need(c['literal_addresses']==14807057542757 and c['two_sided_visits']==14174181345
         and c['exact_squares_pinned']==71054360 and c['solutions_pinned']==0,'literal depth-82 split')
    print(f"PASS: {len(s['sources'])} pinned blobs, 6 tool controls, all original priority scopes preserved")


if __name__=='__main__':
    main()
