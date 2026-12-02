"""Verify all exact source bytes and optional cold offline replays for Wave 361."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import check_output
from sys import executable

ROOT=Path(__file__).resolve().parent
PREV=Path('sources/index-360')
MAIN='21ca85cc4eb2058ea165ceedabeb60425532a54d'
RELEASE='46ff0c1ca871f1d652c79de9f36b5b6d87517d27'
HEADS={'2847':'7893cf39dac3cbde85cb23e86c667b197360842e',
       '2849':'b7c4b702b41d8009b86e79e3b7b7499167c34c28',
       '2846':'b3f7ccf5fca6895df07d2bb3183df78c7ce7f77b'}
FILES={'math':'math.log','native':'native.log','rect':'2847-reference.log',
       'cover':'2849-reference.log','published':'native-reference.log'}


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
        RELEASE,'92f54ccc97362f70d64b303a64213c380957e310','e6af2d66884415a8298b19eb52bddac147a38bac',109,True)
    old=load(PREV/'manifest.json')
    assert len(rr['covered_paths'])==79
    assert blob(raw(PREV/'manifest.json'))=='4e4e586c12bb2ba02bf04df1fe7e25b9f55feeee'
    for p,b in rr['covered_paths'].items():
        data=raw(PREV/p)
        assert blob(data)==b and (p=='manifest.json' or sha(data)==old[p])
    pins=load('indices/immutable-pins.json')
    assert len(pins)==145 and pins.keys()=={p for p in manifest if p.startswith('sources/')}
    for p,v in pins.items():
        data=raw(p)
        part=p.split('/')[1]
        assert v['head']==(RELEASE if part=='index-360' else HEADS[part])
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

    base=Path('sources/2849')
    prior_pair=Path('sources/2847')
    prior_paths={'TOTIENT.md':'sources/2839/PROOF.md','BOUNDARY_ROWS.md':'sources/2843/PROOF.md',
                 'COMPLETION.md':'sources/index-359/sources/2833/PROOF.md',
                 'WEDGE_COVER.md':'sources/index-359/sources/2836/PROOF.md'}
    previous359=load(PREV/'sources/index-359/manifest.json')
    for n,p in prior_paths.items():
        entries=previous359 if p.startswith('sources/index-359/') else old
        key=p.removeprefix('sources/index-359/') if entries is previous359 else p
        assert sha(raw(prior_pair/'sources'/n))==entries[key]
    for f in (ROOT/base).glob('*.py'):
        if f.name!='verify.py':
            assert f.read_bytes()==raw(prior_pair/f.name)
    assert raw(base/'sources/PAIR_LEDGER.md')==raw(prior_pair/'PROOF.md')
    assert raw(base/'sources/ACTIVE_TAIL_REPLAY.txt')==raw(prior_pair/'sources/ACTIVE_TAIL_REPLAY.txt')
    assert raw('sources/2846/sixth.py')==raw(PREV/'sources/2841/sixth.py')
    assert sha(raw(PREV/'sources/2841/range_certificate.json'))=='26bab8ca619e4d75d6efc3c361976aea6c2643c2743b1dcf05e4bc5b5237c225'

    ext=load('indices/external-receipts.json')
    roles=('first','next','third','fourth','fifth','sixth','seventh')
    assert set(ext)==set(roles)
    assert [len(ext[k]['files']) for k in roles]==[960,2880,1472,1576,1584,1616,1440]
    assert ext['seventh']['sha256']=='90ad4e74eb911a1ee5d70176a25db8fe6bb0cbeb765f0cc2114e182cd3e2ae45'
    assert sorted(int(p.rsplit('-',1)[1][:-5]) for p in ext['seventh']['files'])==list(range(10088,11528))
    for role in roles:
        assert ext[role]['archive']==f'D13_fixed_U_qp3_j10_s1_{role}_raw.zip'
        assert all(size>0 and len(h)==64 for size,h in ext[role]['files'].values())

    previous=load(PREV/'index/followup-dependencies-360.json')
    graph=load('index/followup-dependencies-361.json')
    assert graph['main']==previous['main']==MAIN and graph['heads']==HEADS
    assert graph['release_side']==rr and graph['preceding_local_seal']=='bf9ece28d2d87c4258f2af7a423791ac0de6f3b2'
    assert graph['upstream_pins']==previous['upstream_pins']|previous['heads']
    for label in ('priority_prs','historical_s65','public_definition','historical_estimator_supersession','later_ledger_readback_pins'):
        assert graph[label]==previous[label],label
    assert graph['priority_prs']==[356,367,693,*range(765,775)]
    assert graph['edges'][16:]==previous['edges']
    assert {(a,b) for a,b,_ in graph['edges'][:16]}=={
        (2846,2841),(2846,2838),(2846,2831),(2846,2827),(2846,2823),(2846,2818),(2846,2785),(2846,2764),
        (2847,2833),(2847,2836),(2847,2839),(2847,2843),(2847,2790),(2847,2834),(2849,2847),(2849,2834)}
    for name in ('best-onsets.md','best-onsets.json'):
        assert raw(Path('index')/name)==raw(PREV/'index'/name)
    cert=load('index/certificates.json')
    w=cert.pop('wave-361')
    assert cert==load(PREV/'index/certificates.json') and set(w)==set(HEADS)
    for n in w:
        assert w[n]['head']==HEADS[n] and w[n]['finite_onset'] is None
    assert w['2847']['effective_pair_constant'] and w['2847']['exact_endpoint_flags']
    assert w['2847']['error_scale']=='Z^(15/16+epsilon)' and w['2847']['coefficient_slots']==720
    assert w['2849']['singular_pivot']==[13,5,325,25,5] and w['2849']['cap_units']=='10^-23'
    assert w['2849']['physical_widths']==['2^2048','2^2048+1'] and w['2849']['label_counts']==[1141715,1141719]
    assert w['2849']['cap_ticks']==[1333108930,5261015298] and w['2849']['signed_harmonic_above_margin']
    d=w['2846']
    assert d['key']==[1,1] and d['phase']==10 and d['whole_clips']==16001
    assert (d['covered'],d['whole_gcd'],d['whole_missing'],d['ledger'])==([[0,11528]],None,[[11528,16001]],[67,5,2])
    assert d['missing_with_omission']==[[10088,10089],[11528,16001]] and d['omit']==10088
    assert d['terminal']==2015842597 and d['omitted_terminal']==2015668044
    assert d['open_keys']==[[1,1],[1,17]] and d['covered_gcd']=='1' and not d['native_regeneration']

    result=load('sources/2846/range_certificate.json')
    omission=load('sources/2846/evidence/omission10088.json')
    for x,clips,t,missing in ((result,11528,d['terminal'],d['whole_missing']),
                               (omission,11527,d['omitted_terminal'],d['missing_with_omission'])):
        assert (x['verified_clips'],x['verified_terminal'],x['whole_missing_ranges'])==(clips,t,missing)
        assert x['whole_gcd'] is None and x['covered_product_gcd']=='1'
    assert raw('receipts/2847-reference.log')==raw('sources/2847/ROOT_REPLAY.txt')
    assert raw('receipts/2849-reference.log')==raw('sources/2849/ROOT_REPLAY.txt')
    combined=[raw(f'receipts/{f}') for f in FILES.values()]
    assert all(combined) and b''.join(combined)==raw('receipts/full-regression.log')
    return len(manifest)+1


def replay(script,label,*args,isolated=True):
    cmd=[executable,'-IB' if isolated else '-B',str(ROOT/script),*(str(a) for a in args)]
    data=check_output(cmd,timeout=325)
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
            replay('sources/2847/verify.py','rect',isolated=False)
            replay('sources/2849/verify.py','cover',isolated=False)
            if opts.archives:
                replay('reference_native.py','published',opts.archives)
    print(f'PASS Wave 361 portable manifest, 145 immutable source pins, 11528 external receipt pins, {count} files')


if __name__=='__main__':
    main()
