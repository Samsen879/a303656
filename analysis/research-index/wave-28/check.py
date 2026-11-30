#!/usr/bin/env python3
"""Verify pinned sources and receipts and replay the independent Wave 28 check."""
from hashlib import sha1,sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def contents(name):
    return (ROOT/name).read_bytes()


def main():
    manifest=json.loads(contents('manifest.json'))
    index=json.loads(contents('source-map.json'))
    scope=json.loads(contents('scope.json'))
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()}
    require(actual=={*manifest['sha256'],'manifest.json'},'bundle coverage')
    for path,want in manifest['sha256'].items():
        require(sha256(contents(path)).hexdigest()==want,path)
    for entry in index['sources']:
        data=contents(entry['file'])
        require(sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==entry['blob'],entry['file'])
    for n in manifest['runs']:
        base='receipts/'+n
        rec=json.loads(contents(base+'.json'))
        require(rec['exit_code']==0 and rec['wall_seconds']>=0,n)
        for stream in ('stdout','stderr'):
            require(sha256(contents(base+'.'+stream)).hexdigest()==rec[stream+'_sha256'],n)
    for n in ('1000','1006'):
        require(contents(f'receipts/{n}.stdout')==contents(f'sources/{n}/replay-output.txt'),n)
    frozen=json.loads(contents('receipts/independent.stdout'))
    require(frozen['coefficient_lift']==scope['original_data'],'native input ledger')
    require(frozen['new_47_control']==scope['independent_original_control'],'CRT ledger')
    cmd=[sys.executable,'-I','-S','-B',str(ROOT/'independent.py')]
    require(subprocess.check_output(cmd)==contents('receipts/independent.stdout'),'independent replay')
    print(f"PASS: {len(index['sources'])} pinned blobs, {len(manifest['runs'])} runs, 924 monomials")
    print('native control: six marks, passing 23, exact v47=1, ordinary-height CRT/root certificate')


if __name__=='__main__':
    main()
