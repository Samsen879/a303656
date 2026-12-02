"""Verify Wave 358 archived scope, exact pins, and optional offline cold replays."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from os import environ
from pathlib import Path
from subprocess import check_output
from sys import executable

ROOT=Path(__file__).resolve().parent
PREV=Path('sources/index-357')
HEADS={'2830':'be74f150629dcf48837ab293cd8dcded692c57c8','2831':'601bd0757a0cdaf2ca04f0bba14f4e9636dab049',
       '2834':'b7377fc110664ad44c3c802356f7c896a39f2775'}
LIB='3ea9aa1581583d7efd603f191f4756e82d9d6913'
MAIN='21ca85cc4eb2058ea165ceedabeb60425532a54d'
RELEASE='8fa4956bd56ec3acc4d6deb41ef0b2a47e37dbdb'


def raw(p):
    return (ROOT/p).read_bytes()


def load(p):
    return loads(raw(p))


def sha(b):
    return sha256(b).hexdigest()


def blob(b):
    return sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()


def check():
    manifest=load('manifest.json')
    assert set(manifest)=={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
        if p.is_file() and p!=ROOT/'manifest.json'}
    for p,h in manifest.items(): assert h==sha(raw(p)),p
    rr=load('indices/release-readback.json')
    assert (rr['head'],rr['tree'],rr['subtree'],rr['tree_path_count'],rr['all_predecessor_blobs_matched'])==(
        RELEASE,'9d10e5297e610a466d79416ad10224895d20e338','7a6d037b4532856335ba5d81d95e7d25cb7d4c10',95,True)
    old=load(PREV/'manifest.json')
    assert len(rr['covered_paths'])==34
    for p,b in rr['covered_paths'].items():
        data=raw(PREV/p)
        assert blob(data)==b and (p=='manifest.json' or sha(data)==old[p])
    assert blob(raw(PREV/'manifest.json'))=='c1601e1237d27d9d9360c81ab850d4b135b7fe12'
    pins=load('indices/immutable-pins.json')
    assert len(pins)==108 and pins.keys()=={p for p in manifest if p.startswith('sources/')}
    for k,v in pins.items():
        data=raw(k)
        h=k.split('/')[1]
        assert v['head']==(RELEASE if h=='index-357' else (HEADS|{'2828':LIB})[h])
        assert (len(data),sha(data),blob(data))==(v['bytes'],v['sha256'],v['git_blob']),k
    for n in HEADS:
        base=Path(f'sources/{n}')
        for line in raw(base/'SHA256SUMS').decode().splitlines():
            h,name=line.split()
            assert sha(raw(base/name))==h,name
    for name in ('Directed.lean','Quadratic.lean'):
        assert raw(f'sources/2830/{name}')==raw(f'sources/2828/{name}')
    base=Path('sources/2830/pinned')
    upstream=raw(base/'UPSTREAM.sha256')
    assert upstream==raw(PREV/'sources/2825/SHA256SUMS')
    targets=[p.name for p in (ROOT/base).iterdir() if p.is_file() and p.name!='UPSTREAM.sha256']
    assert len(targets)==10
    for name in targets:
        assert raw(base/name)==raw(PREV/'sources/2825'/name)
    assert raw('sources/2834/finite_arithmetic.py')==raw(PREV/'sources/2829/finite_arithmetic.py')
    ext=load('indices/external-receipts.json')
    assert [len(ext[n]['files']) for n in ('first','next','third','fourth')]==[960,2880,1472,1576]
    for n in ext:
        assert all(size>0 and len(h)==64 for size,h in ext[n]['files'].values())
    previous=load(PREV/'index/followup-dependencies-357.json')
    graph=load('index/followup-dependencies-358.json')
    assert graph['main']==previous['main']==MAIN and graph['heads']==HEADS
    assert graph['release_side']==rr and graph['preceding_local_seal']=='9cc7996ed41cd2d43eb7ed3f38f8a9158bbc9f9b'
    assert graph['upstream_pins']==previous['upstream_pins']|previous['heads']|{'2828':LIB}
    for label in ('priority_prs','historical_s65','public_definition','historical_estimator_supersession'):
        assert graph[label]==previous[label]
    assert graph['priority_prs']==[356,367,693,*range(765,775)]
    assert graph['edges'][11:]==previous['edges']
    assert set(map(lambda x:x[0],graph['edges'][:11]))=={2830,2831,2834}
    for name in ('best-onsets.md','best-onsets.json'):
        assert raw(Path('index')/name)==raw(PREV/'index'/name)
    cert=load('index/certificates.json')
    w=cert.pop('wave-358')
    assert cert==load(PREV/'index/certificates.json') and set(w)==set(HEADS)
    for n in w: assert w[n]['head']==HEADS[n]
    q=w['2830']
    assert q['regenerated_native_data'] and q['exact_upstream_log']
    assert q['finite_optimum'] and not q['analytic_transfer'] and q['finite_onset'] is None
    log=raw('receipts/2830-lean.log')
    assert sum(b' depends on axioms:' in l or l.endswith(b'does not depend on any axioms')
               for l in log.splitlines())==q['audited_lean_declarations']==42
    x=w['2831']
    assert (x['covered'],x['whole_gcd'],x['whole_missing'],x['ledger'])==([[0,6888]],None,[[6888,16001]],[67,5,2])
    assert x['missing_with_omission']==[[5312,5313],[6888,16001]] and x['terminal']==1204471260
    assert x['open_keys']==[[1,1],[1,17]] and x['covered_gcd']=='1'
    assert w['2834']['new_upper']==['0.000797406970','0.000797532160']
    assert w['2834']['unpriced_analytic_parameter']=='C_epsilon' and w['2834']['finite_onset'] is None
    result=load('sources/2831/range_certificate.json')
    omission=load('sources/2831/evidence/omission5312.json')
    assert result['whole_gcd'] is omission['whole_gcd'] is None
    assert (result['verified_clips'],omission['verified_clips'])==(6888,6887)
    assert result['whole_missing_ranges']==x['whole_missing']
    assert omission['whole_missing_ranges']==x['missing_with_omission']
    for file in ('native','native-reference','math','2830-lean','2834-reference'):
        data=raw(f'receipts/{file}.log')
        assert data and data in raw('receipts/full-regression.log')
    return len(manifest)+1


def replay(file,*args,ref,isolated=True):
    cmd=[executable,'-IB' if isolated else '-B',str(ROOT/file),*(str(a) for a in args)]
    data=check_output(cmd,timeout=160)
    assert data==raw(ref),file
    print(data.decode(),end='')


def lean_replay(path):
    data=check_output(['sh',str(ROOT/'sources/2830/replay.sh'),'--upstream'],
             env={**environ,'LEAN':str(path.resolve())},timeout=230)
    recorded=raw('receipts/2830-lean.log')
    # The toolchain hash and exact source checks pin the build. Allow the OS tag to vary.
    got,want=data.splitlines(),recorded.splitlines()
    assert b'version 4.28.0,' in got[0] and b'7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' in got[0]
    assert got[1:]==want[1:]
    print(data.decode(),end='')


def main():
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument('--run',action='store_true')
    p.add_argument('--archives',type=Path)
    p.add_argument('--lean',type=Path)
    p.add_argument('--reference',action='store_true')
    a=p.parse_args()
    count=check()
    assert a.run or not (a.archives or a.reference or a.lean)
    if a.run:
        replay('independent_math.py',ref='receipts/math.log')
        if a.archives:
            replay('independent_native.py',a.archives,ref='receipts/native.log')
        if a.lean:
            lean_replay(a.lean)
        if a.reference:
            log='receipts/2834-reference.log'
            replay('sources/2834/verify.py','--recheck-order',ref=log,isolated=False)
            assert raw(log)==raw('sources/2834/ORDER_REPLAY.txt')
            if a.archives:
                replay('reference_native.py',a.archives,ref='receipts/native-reference.log')
    print(f'PASS Wave 358 portable manifest, 108 immutable source pins, 6888 external receipt pins, {count} files')


if __name__=='__main__':
    main()

