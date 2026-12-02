"""Check immutable scope, portable file manifest, and optional cold regression."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import check_output
from sys import executable

ROOT=Path(__file__).resolve().parent
PREV=Path('sources/index-355')
HEADS={'2815':'fd0bedb2e8dfe57ce417e25f5efc826107828c30','2822':'13b7e13b6e5862aaf0574a14b8511e16f7ca0b64',
       '2823':'2161dcbad5a08ce75e5f128acad74cd4e82ddb73'}
ANTECEDENTS={'2818':'72d86ba7a9e5b68ce8d7a8b4b3c1d122bc046cf6','2819':'b9d3f2ff6ff1bbea86fab379147f846687819e19'}
MAIN='21ca85cc4eb2058ea165ceedabeb60425532a54d'
RELEASE='4db6ae56e7966cce251fcc915b61c72113c01f6e'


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
    for p,h in manifest.items(): assert h==sha(raw(p)), p
    rr=load('indices/release-readback.json')
    assert (rr['head'],rr['tree'],rr['subtree'],rr['tree_path_count'],rr['all_predecessor_blobs_matched'])==(
        RELEASE,'12e70d0985b2bb89dba34e6f8e0ef7c46765524e','97e47ac70371af9ae59f5d73a0f40d537d7baa48',98,True)
    old=load(PREV/'manifest.json')
    assert len(rr['covered_paths'])==15
    for p,b in rr['covered_paths'].items():
        data=raw(PREV/p)
        assert blob(data)==b and (p=='manifest.json' or sha(data)==old[p])
    assert blob(raw(PREV/'manifest.json'))=='75e04cbb08e8f0afb84a6e265b5e95e8a99db398'
    pins=load('indices/immutable-pins.json')
    assert len(pins)==78
    assert pins.keys()=={p for p in manifest if p.startswith('sources/')}
    for k,v in pins.items():
        data=raw(k)
        h=k.split('/')[1]
        assert v['head']==(RELEASE if h=='index-355' else (HEADS|ANTECEDENTS)[h])
        assert (len(data),sha(data),blob(data))==(v['bytes'],v['sha256'],v['git_blob']),k
    for n in HEADS:
        base=Path(f'sources/{n}')
        for line in raw(base/'SHA256SUMS').decode().splitlines():
            h,name=line.split()
            assert sha(raw(base/name))==h,name
    ext=load('indices/external-receipts.json')
    assert [len(ext[n]['files']) for n in ('2815','2818','2823')]==[2469,960,2880]
    for n in ext:
        assert all(size>0 and len(h)==64 for size,h in ext[n]['files'].values())
    old=load(PREV/'index/followup-dependencies-355.json')
    graph=load('index/followup-dependencies-356.json')
    assert graph['main']==old['main']==MAIN and graph['heads']==HEADS
    assert graph['release_side']==rr and graph['preceding_local_seal']=='a5b6928fdb73b3861cc2e0bada9c3eecba5c40fb'
    assert graph['upstream_pins']==old['upstream_pins']|old['heads']|ANTECEDENTS
    for label in ('priority_prs','historical_s65','public_definition','historical_estimator_supersession'):
        assert graph[label]==old[label]
    assert graph['priority_prs']==[356,367,693,*range(765,775)]
    assert graph['edges'][16:]==old['edges']
    assert set(map(lambda x:x[0],graph['edges'][:16]))=={2815,2822,2823}
    for name in ('best-onsets.md','best-onsets.json'):
        assert raw(Path('index')/name)==raw(PREV/'index'/name)
    cert=load('index/certificates.json')
    w=cert.pop('wave-356')
    assert cert==load(PREV/'index/certificates.json') and set(w)==set(HEADS)
    for n in w: assert w[n]['head']==HEADS[n]
    assert (w['2815']['key'],w['2815']['gcd'],w['2815']['terminal'],w['2815']['clips'])==([17,17],'1',473174391,2469)
    assert w['2815']['missing_with_omission']==[[1232,1233]] and w['2815']['whole_gcd_with_omission'] is None
    x=w['2823']
    assert (x['key'],x['new_ranges'],x['covered'],x['whole_gcd'],x['whole_missing'],x['ledger'])==(
        [1,1],[[960,2400],[2400,3840]],[[0,3840]],None,[[3840,16001]],[67,5,2])
    assert x['missing_with_omission']==[[2400,2401],[3840,16001]] and x['covered_terminal']==671483653
    assert x['open_keys']==[[1,1],[1,17]] and x['covered_gcd']=='1'
    assert w['2822']['finite_onset'] is None and w['2822']['global_improvement'] is False
    assert w['2822']['full_window_increment']=='0.000188469558824'
    result=load('sources/2823/range_certificate.json')
    omission=load('sources/2823/evidence/omission2400.json')
    assert result['whole_gcd'] is omission['whole_gcd'] is None
    assert (result['verified_clips'],omission['verified_clips'])==(3840,3839)
    assert result['whole_missing_ranges']==x['whole_missing']
    assert omission['whole_missing_ranges']==x['missing_with_omission']
    for file in ('native','native-reference','phase','order-reference'):
        assert raw(f'receipts/{file}.log') in raw('receipts/full-regression.log')
    return len(manifest)+1


def replay(file,*args,ref):
    cmd=[executable,'-IB' if not file.startswith('sources/2822/') else '-B',str(ROOT/file),*(str(a) for a in args)]
    data=check_output(cmd,timeout=150)
    assert data==raw(ref),file
    print(data.decode(),end='')


def main():
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument('--run',action='store_true')
    p.add_argument('--archives',type=Path)
    p.add_argument('--reference',action='store_true')
    a=p.parse_args()
    count=check()
    assert a.run or not (a.archives or a.reference)
    if a.run:
        replay('independent_phase.py',ref='receipts/phase.log')
        if a.archives:
            replay('independent_native.py',a.archives,ref='receipts/native.log')
        if a.reference:
            replay('sources/2822/verify.py','--recheck-order',ref='receipts/order-reference.log')
            assert raw('receipts/order-reference.log')==raw('sources/2822/ORDER_REPLAY.txt')
            if a.archives:
                # The reference wrapper imports the independent native archive constants.
                data=check_output([executable,'-B',str(ROOT/'reference_native.py'),str(a.archives)],timeout=120)
                assert data==raw('receipts/native-reference.log')
                print(data.decode(),end='')
    print(f'PASS Wave 356 portable manifest, 78 immutable source pins, 6309 external receipt pins, {count} files')


if __name__=='__main__':
    main()

