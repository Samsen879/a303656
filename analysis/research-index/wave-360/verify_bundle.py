"""Verify all exact source bytes and optional cold offline replays for Wave 360."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import check_output
from sys import executable

ROOT=Path(__file__).resolve().parent
PREV=Path('sources/index-359')
MAIN='21ca85cc4eb2058ea165ceedabeb60425532a54d'
RELEASE='461f73518176c02d3f0c8146d484b5538f284db6'
HEADS={'2839':'bdddd7521b0e824b849e8027a92d9bc5be287bc3',
       '2843':'7dcdddb0dfc92d02541efbcdbdd3898f1b4a2a8d',
       '2841':'c8b6c985ea87c28908af6020c6e45ed57683cbc3'}
FILES={'math':'math.log','native':'native.log','rect':'2839-reference.log',
       'cover':'2843-reference.log','published':'native-reference.log'}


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
        RELEASE,'64f18b48fb27d04026b504ae3ba1b15b9262e384','af865d0d021856c47053461bbeadbe5cec3ae4b6',81,True)
    old=load(PREV/'manifest.json')
    assert len(rr['covered_paths'])==51
    assert blob(raw(PREV/'manifest.json'))=='22d9658ed0ad71d4eb882da3fc63cfe43bd7613c'
    for p,b in rr['covered_paths'].items():
        data=raw(PREV/p)
        assert blob(data)==b and (p=='manifest.json' or sha(data)==old[p])
    pins=load('indices/immutable-pins.json')
    assert len(pins)==90 and pins.keys()=={p for p in manifest if p.startswith('sources/')}
    for p,v in pins.items():
        data=raw(p)
        part=p.split('/')[1]
        assert v['head']==(RELEASE if part=='index-359' else HEADS[part])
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

    for filename in ('sources/PAIR_PROOF.md','sources/ODD_INPUT.md'):
        assert raw('sources/2839/'+filename)==raw('sources/2843/'+filename)
    assert raw('sources/2839/PROOF.md')==raw('sources/2843/sources/TOTIENT_PROOF.md')
    assert sha(raw('sources/2839/sources/WEDGE_PROOF.md'))==old['sources/2836/PROOF.md']
    assert raw('sources/2841/fifth.py')==raw(PREV/'sources/2838/fifth.py')
    assert sha(raw(PREV/'sources/2838/range_certificate.json'))=='17c05cf08e2f2b0c1600562a07796d06938235ffa912a9afc5f08057d4e3f90d'

    ext=load('indices/external-receipts.json')
    roles=('first','next','third','fourth','fifth','sixth')
    assert set(ext)==set(roles)
    assert [len(ext[k]['files']) for k in roles]==[960,2880,1472,1576,1584,1616]
    assert ext['sixth']['sha256']=='aa6e1e36006dd4f6077a83d7574f83a6bd09ee75802c33436965c2af4adea852'
    assert sorted(int(p.rsplit('-',1)[1][:-5]) for p in ext['sixth']['files'])==list(range(8472,10088))
    for role in roles:
        assert ext[role]['archive']==f'D13_fixed_U_qp3_j10_s1_{role}_raw.zip'
        assert all(size>0 and len(h)==64 for size,h in ext[role]['files'].values())

    previous=load(PREV/'index/followup-dependencies-359.json')
    graph=load('index/followup-dependencies-360.json')
    assert graph['main']==previous['main']==MAIN and graph['heads']==HEADS
    assert graph['release_side']==rr and graph['preceding_local_seal']=='77e9ae2b390e69b01e3318cfc07c00b794396fe7'
    assert graph['upstream_pins']==previous['upstream_pins']|previous['heads']
    for label in ('priority_prs','historical_s65','public_definition','historical_estimator_supersession','later_ledger_readback_pins'):
        assert graph[label]==previous[label],label
    assert graph['priority_prs']==[356,367,693,*range(765,775)]
    assert graph['edges'][15:]==previous['edges']
    assert {(a,b) for a,b,_ in graph['edges'][:15]}=={
        (2839,2790),(2839,2833),(2839,2836),(2839,2834),
        (2841,2838),(2841,2831),(2841,2827),(2841,2823),(2841,2818),(2841,2785),(2841,2764),
        (2843,2790),(2843,2839),(2843,2836),(2843,2834)}
    for name in ('best-onsets.md','best-onsets.json'):
        assert raw(Path('index')/name)==raw(PREV/'index'/name)
    cert=load('index/certificates.json')
    w=cert.pop('wave-360')
    assert cert==load(PREV/'index/certificates.json') and set(w)==set(HEADS)
    for n in w:
        assert w[n]['head']==HEADS[n] and w[n]['finite_onset'] is None
    assert w['2839']['nonunit_pins'] and w['2839']['exact_endpoint_flags']
    assert w['2839']['arithmetic_prefixes']==273 and w['2839']['per_class_BF_factors']==[12,20]
    assert w['2839']['combined_pair_constant'] is w['2843']['combined_pair_constant'] is None
    assert w['2843']['native_anchors']==6 and w['2843']['signed_checks']==256
    assert w['2843']['main_weight_separate_once'] and w['2843']['exact_endpoint_flags']
    d=w['2841']
    assert d['key']==[1,1] and d['phase']==10 and d['whole_clips']==16001
    assert (d['covered'],d['whole_gcd'],d['whole_missing'],d['ledger'])==([[0,10088]],None,[[10088,16001]],[67,5,2])
    assert d['missing_with_omission']==[[8472,8473],[10088,16001]] and d['omit']==8472
    assert d['terminal']==1764035627 and d['omitted_terminal']==1763860420
    assert d['open_keys']==[[1,1],[1,17]] and d['covered_gcd']=='1' and not d['native_regeneration']

    result=load('sources/2841/range_certificate.json')
    omission=load('sources/2841/evidence/omission8472.json')
    for x,clips,t,missing in ((result,10088,d['terminal'],d['whole_missing']),
                               (omission,10087,d['omitted_terminal'],d['missing_with_omission'])):
        assert (x['verified_clips'],x['verified_terminal'],x['whole_missing_ranges'])==(clips,t,missing)
        assert x['whole_gcd'] is None and x['covered_product_gcd']=='1'
    assert raw('receipts/2839-reference.log')==raw('sources/2839/ROOT_REPLAY.txt')
    assert raw('receipts/2843-reference.log')==raw('sources/2843/ROOT_REPLAY.txt')
    combined=[raw(f'receipts/{f}') for f in FILES.values()]
    assert all(combined) and b''.join(combined)==raw('receipts/full-regression.log')
    return len(manifest)+1


def replay(script,label,*args,isolated=True):
    cmd=[executable,'-IB' if isolated else '-B',str(ROOT/script),*(str(a) for a in args)]
    data=check_output(cmd,timeout=220)
    assert data==raw('receipts/'+FILES[label]),script
    print(data.decode(),end='')


def main():
    assert __debug__
    arg=ArgumentParser(description=__doc__)
    arg.add_argument('--run',action='store_true')
    arg.add_argument('--archives',type=Path)
    arg.add_argument('--reference',action='store_true')
    opts=arg.parse_args()
    count=check()
    assert opts.run or not (opts.archives or opts.reference)
    if opts.run:
        replay('independent_math.py','math')
        if opts.archives:
            replay('independent_native.py','native',opts.archives)
        if opts.reference:
            replay('sources/2839/verify.py','rect',isolated=False)
            replay('sources/2843/verify.py','cover',isolated=False)
            if opts.archives:
                replay('reference_native.py','published',opts.archives)
    print(f'PASS Wave 360 portable manifest, 90 immutable source pins, 10088 external receipt pins, {count} files')


if __name__=='__main__':
    main()
