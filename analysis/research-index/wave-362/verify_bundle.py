"""Verify all exact source bytes and optional cold offline replays for Wave 362."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from os import environ
from subprocess import check_output
from sys import executable

ROOT=Path(__file__).resolve().parent
PREV=Path('sources/index-361')
MAIN='21ca85cc4eb2058ea165ceedabeb60425532a54d'
RELEASE='581411689fd68b8f02215cf441db5e3afc0d86a9'
HEADS={'2851':'8752c9b6f788ce104cf6d03a9100662218934960',
       '2854':'9f2b50578a8b10b8f3ec6b04b96af3e2a280a687',
       '2850':'5ab162027e1bd428d695db4f4a0c6ec5c4ce95aa'}
FILES={'native':'native.log','route':'route.log','lean':'lean.log','prefix':'prefix.log'}
LEAN_COMMIT=b'7e01a1bf5c70fc6167d49c345d3bf80596e9a79b'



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
    for p,h in manifest.items():
        assert h==sha(raw(p)),p

    rr=load('indices/release-readback.json')
    assert (rr['head'],rr['tree'],rr['subtree'],rr['tree_path_count'],rr['all_predecessor_blobs_matched'])==(
        RELEASE,'a470608a19d474d1c007e444a25712fe24eddb5e','983cd1b12e2ad4c468fcbba16f041c4f5bcbf0d5',164,True)
    old=load(PREV/'manifest.json')
    assert len(rr['covered_paths'])==106
    assert blob(raw(PREV/'manifest.json'))=='9005cbd1a467369edd2b69ed433629206cc403d1'
    for p,b in rr['covered_paths'].items():
        data=raw(PREV/p)
        assert blob(data)==b and (p=='manifest.json' or sha(data)==old[p])
    pins=load('indices/immutable-pins.json')
    assert len(pins)==165 and pins.keys()=={p for p in manifest if p.startswith('sources/')}
    for p,v in pins.items():
        data=raw(p)
        part=p.split('/')[1]
        assert v['head']==(RELEASE if part=='index-361' else HEADS[part])
        assert (len(data),sha(data),blob(data))==(v['bytes'],v['sha256'],v['git_blob']),p
    for n in HEADS:
        base=Path(f'sources/{n}')
        recorded={}
        for line in raw(base/'SHA256SUMS').decode().splitlines():
            h,name=line.split()
            assert name not in recorded and sha(raw(base/name))==h,name
            recorded[name]=h
        assert set(recorded)=={p.relative_to(ROOT/base).as_posix() for p in (ROOT/base).rglob('*')
                                if p.is_file() and p.name!='SHA256SUMS'}

    rpin=load('sources/2851/SOURCE-PINS.json')
    assert rpin['publication']=='c8b6c985ea87c28908af6020c6e45ed57683cbc3'
    assert sha(raw(PREV/'sources/index-360/sources/2841/rank.json'))==rpin['raw']['members']['rank.json']
    assert sha(raw(PREV/'sources/index-360/sources/2841/evidence/main_plan.json'))==rpin['raw']['members']['evidence/main_plan.json']
    assert sha(raw('sources/2854/sources/PAIR_ANALYTIC_REPLAY.txt'))==old['sources/2849/ROOT_REPLAY.txt']
    assert raw('sources/2850/seventh.py')==raw(PREV/'sources/2846/seventh.py')
    assert sha(raw(PREV/'sources/2846/range_certificate.json'))=='275e29e4a5d207b88f7425256e53a83e8ab42f228cb44388aaf71d4409519044'

    ext=load('indices/external-receipts.json')
    roles=('first','next','third','fourth','fifth','sixth','seventh','eighth')
    assert set(ext)==set(roles)
    assert [len(ext[k]['files']) for k in roles]==[960,2880,1472,1576,1584,1616,1440,1592]
    assert ext['eighth']['sha256']=='edec16b4178bb74996329e217cff5ba66fbdcae0920c8cab6e79992e7f0386fa'
    assert ext['sixth']['sha256']==rpin['raw']['sha256']
    assert sorted(int(p.rsplit('-',1)[1][:-5]) for p in ext['eighth']['files'])==list(range(11528,13120))
    for role in roles:
        assert ext[role]['archive']==f'D13_fixed_U_qp3_j10_s1_{role}_raw.zip'
        assert all(size>0 and len(h)==64 for size,h in ext[role]['files'].values())

    previous=load(PREV/'index/followup-dependencies-361.json')
    graph=load('index/followup-dependencies-362.json')
    assert graph['main']==previous['main']==MAIN and graph['heads']==HEADS
    assert graph['release_side']==rr and graph['preceding_local_seal']=='eb146a3a60fe799701c62d7332eb7485593cb6eb'
    assert graph['upstream_pins']==previous['upstream_pins']|previous['heads']
    for label in ('priority_prs','historical_s65','public_definition','historical_estimator_supersession','later_ledger_readback_pins'):
        assert graph[label]==previous[label],label
    assert graph['priority_prs']==[356,367,693,*range(765,775)]
    assert graph['edges'][17:]==previous['edges']
    assert {(a,b) for a,b,_ in graph['edges'][:17]}=={
        (2850,2846),(2850,2841),(2850,2838),(2850,2831),(2850,2827),(2850,2823),(2850,2818),(2850,2785),(2850,2764),
        (2851,2841),(2851,2757),(2851,2785),(2851,2764),(2854,2829),(2854,2825),(2854,2834),(2854,2849)}
    for name in ('best-onsets.md','best-onsets.json'):
        assert raw(Path('index')/name)==raw(PREV/'index'/name)
    cert=load('index/certificates.json')
    w=cert.pop('wave-362')
    assert cert==load(PREV/'index/certificates.json') and set(w)==set(HEADS)
    for n in w:
        assert w[n]['head']==HEADS[n] and w[n]['finite_onset'] is None
    n=w['2851']
    assert n['input_regenerated'] and n['edges']==[[30,31],[31,33]] and n['rules']==27
    assert n['stock_bits']==3635 and n['covered_by']==[31] and n['axiom_declarations']==46
    assert n['omission_preserves_union'] and not n['terminal_inference']
    assert n['lanes']==[11,49,68,125,163,220,239,277]
    log=raw('receipts/lean.log')
    assert b'Pinned archive route and incidence data regenerated byte-for-byte.' in log
    assert sum(b" depends on axioms:" in l or l.endswith(b"does not depend on any axioms")
               for l in log.splitlines())==46
    p=w['2854']
    assert p['original_widths']==['2^2048','2^2048+1'] and p['eligible_counts']==[1141715,1141719]
    assert p['selected_moduli']==[1,9,16,25,4093] and not p['all_moduli_independent_replay']
    assert p['deleted_counts']==[4,0] and p['terminal_counts']==[16931,4]
    bench=raw('sources/2854/ROOT_REPLAY.txt')
    for a,b in p['published_prefix_loss_intervals']:
        assert f'total directed prefix loss [{a}, {b}]'.encode() in bench
    d=w['2850']
    assert d['key']==[1,1] and d['phase']==10 and d['whole_clips']==16001
    assert (d['covered'],d['whole_gcd'],d['whole_missing'],d['ledger'])==([[0,13120]],None,[[13120,16001]],[67,5,2])
    assert d['missing_with_omission']==[[11528,11529],[13120,16001]] and d['omit']==11528
    assert d['terminal']==2294227421 and d['omitted_terminal']==2294052802
    assert d['open_keys']==[[1,1],[1,17]] and d['covered_gcd']=='1' and not d['native_regeneration']

    result=load('sources/2850/range_certificate.json')
    omission=load('sources/2850/evidence/omission11528.json')
    for x,clips,t,missing in ((result,13120,d['terminal'],d['whole_missing']),
                               (omission,13119,d['omitted_terminal'],d['missing_with_omission'])):
        assert (x['verified_clips'],x['verified_terminal'],x['whole_missing_ranges'])==(clips,t,missing)
        assert x['whole_gcd'] is None and x['covered_product_gcd']=='1'
    combined=[raw(f'receipts/{f}') for f in FILES.values()]
    assert all(combined) and b''.join(combined)==raw('receipts/full-regression.log')
    return len(manifest)+1


def replay(script,label,*args,isolated=True):
    cmd=[executable,'-IB' if isolated else '-B',str(ROOT/script),*(str(a) for a in args)]
    data=check_output(cmd,timeout=325)
    assert data==raw('receipts/'+FILES[label]),script
    print(data.decode(),end='')


def lean_replay(archives,lean):
    pins=load('sources/2851/SOURCE-PINS.json')
    paths=[str((archives/pins[n]['name']).resolve()) for n in ('raw','ancestry')]
    data=check_output(['sh',str(ROOT/'sources/2851/replay.sh'),*paths],
        env={**environ,'LEAN':str(lean.resolve())},timeout=200)
    got,want=data.splitlines(),raw('receipts/lean.log').splitlines()
    assert b'version 4.28.0,' in got[0] and LEAN_COMMIT in got[0]
    assert got[1:]==want[1:]
    print(data.decode(),end='')


def main():
    assert __debug__
    arg=ArgumentParser(description=__doc__)
    arg.add_argument('--run',action='store_true')
    arg.add_argument('--archives',type=Path)
    arg.add_argument('--lean',type=Path)
    arg.add_argument('--full-prefix',action='store_true')
    opts=arg.parse_args()
    count=check()
    assert opts.run or not (opts.archives or opts.lean or opts.full_prefix)
    assert not opts.lean or opts.archives
    if opts.run:
        if opts.archives:
            replay('independent_native.py','native',opts.archives)
            replay('independent_route.py','route',opts.archives)
        if opts.lean:
            lean_replay(opts.archives,opts.lean)
        replay('independent_prefix.py','prefix')
        if opts.full_prefix:
            data=check_output([executable,'-B',str(ROOT/'sources/2854/verify.py')],timeout=900)
            assert data==raw('sources/2854/ROOT_REPLAY.txt')
            print('PASS #2854 optional all-modulus benchmark')
    print(f'PASS Wave 362 portable manifest, 165 immutable source pins, 13120 external receipt pins, {count} files')


if __name__=='__main__':
    main()
