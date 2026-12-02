"""Verify all exact source bytes and optional cold offline replays for Wave 359."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import check_output
from sys import executable

ROOT=Path(__file__).resolve().parent
PREV=Path('sources/index-358')
MAIN='21ca85cc4eb2058ea165ceedabeb60425532a54d'
RELEASE='dc9c8cea699497ac265854badf39c458c999e623'
HEADS={'2833':'e54cac82a2d6351d7e933fe1a0df3d6f8673f710',
       '2836':'a4f42760b491e5c8d1f4ae4b941833bd139808fa',
       '2838':'2e1c387f32d2e14e6563ab41f9e64ba61837dcc6'}
FILES={'math':'math.log','native':'native.log','rect':'2833-reference.log',
       'cover':'2836-reference.log','published':'native-reference.log'}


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
        RELEASE,'221bc9210d512320ecec114b00d8e8e3aba6665e','bd3b3b5a65a845f44b8f75491903dc0c24e77966',127,True)
    old=load(PREV/'manifest.json')
    assert len(rr['covered_paths'])==23
    assert blob(raw(PREV/'manifest.json'))=='63846b7c4f819dadf351e930b32622ff1b1e28b7'
    for p,b in rr['covered_paths'].items():
        data=raw(PREV/p)
        assert blob(data)==b and (p=='manifest.json' or sha(data)==old[p])
    pins=load('indices/immutable-pins.json')
    assert len(pins)==62 and pins.keys()=={p for p in manifest if p.startswith('sources/')}
    for p,v in pins.items():
        data=raw(p)
        part=p.split('/')[1]
        assert v['head']==(RELEASE if part=='index-358' else HEADS[part])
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

    for filename in ('completion.py','sources/PAIR_PROOF.md','sources/ODD_INPUT.md'):
        assert raw('sources/2833/'+filename)==raw('sources/2836/'+filename)
    assert raw('sources/2833/PROOF.md')==raw('sources/2836/sources/COMPLETION_PROOF.md')

    ext=load('indices/external-receipts.json')
    roles=('first','next','third','fourth','fifth')
    assert set(ext)==set(roles)
    assert [len(ext[k]['files']) for k in roles]==[960,2880,1472,1576,1584]
    assert ext['fifth']['sha256']=='a808565201d57ab7e159f29bbc85feeee0cf4a51de26cc6d7f03b1c0f1602aab'
    assert sorted(int(p.rsplit('-',1)[1][:-5]) for p in ext['fifth']['files'])==list(range(6888,8472))
    for role in roles:
        assert ext[role]['archive']==f'D13_fixed_U_qp3_j10_s1_{role}_raw.zip'
        assert all(size>0 and len(h)==64 for size,h in ext[role]['files'].values())

    previous=load(PREV/'index/followup-dependencies-358.json')
    graph=load('index/followup-dependencies-359.json')
    assert graph['main']==previous['main']==MAIN and graph['heads']==HEADS
    assert graph['release_side']==rr and graph['preceding_local_seal']=='bafed728031e59d7496caae699417ae072a67dfc'
    assert graph['upstream_pins']==previous['upstream_pins']|previous['heads']
    for label in ('priority_prs','historical_s65','public_definition','historical_estimator_supersession','later_ledger_readback_pins'):
        assert graph[label]==previous[label],label
    assert graph['priority_prs']==[356,367,693,*range(765,775)]
    assert graph['edges'][12:]==previous['edges']
    assert {(a,b) for a,b,_ in graph['edges'][:12]}=={
        (2833,2790),(2833,2829),(2833,2834),(2836,2833),(2836,2790),(2836,2834),
        (2838,2831),(2838,2827),(2838,2823),(2838,2818),(2838,2785),(2838,2764)}
    for name in ('best-onsets.md','best-onsets.json'):
        assert raw(Path('index')/name)==raw(PREV/'index'/name)
    cert=load('index/certificates.json')
    w=cert.pop('wave-359')
    assert cert==load(PREV/'index/certificates.json') and set(w)==set(HEADS)
    for n in w:
        assert w[n]['head']==HEADS[n] and w[n]['finite_onset'] is None
    assert w['2833']['handles_singular_and_zero'] and w['2833']['original_endpoint_flags']
    assert w['2833']['independent_boxes']==1620
    assert w['2833']['full_analytic_constant'] is w['2836']['full_analytic_constant'] is None
    assert w['2836']['pivot_controls']==[[4,14,248,20,400,5],[2,652,2828,5,25,5]]
    d=w['2838']
    assert d['key']==[1,1] and d['phase']==10 and d['whole_clips']==16001
    assert (d['covered'],d['whole_gcd'],d['whole_missing'],d['ledger'])==([[0,8472]],None,[[8472,16001]],[67,5,2])
    assert d['missing_with_omission']==[[6888,6889],[8472,16001]] and d['omit']==6888
    assert d['terminal']==1481455069 and d['omitted_terminal']==1481280819
    assert d['open_keys']==[[1,1],[1,17]] and d['covered_gcd']=='1' and not d['native_regeneration']

    result=load('sources/2838/range_certificate.json')
    omission=load('sources/2838/evidence/omission6888.json')
    for x,clips,t,missing in ((result,8472,d['terminal'],d['whole_missing']),
                               (omission,8471,d['omitted_terminal'],d['missing_with_omission'])):
        assert (x['verified_clips'],x['verified_terminal'],x['whole_missing_ranges'])==(clips,t,missing)
        assert x['whole_gcd'] is None and x['covered_product_gcd']=='1'
    assert raw('receipts/2833-reference.log')==raw('sources/2833/ROOT_REPLAY.txt')
    assert raw('receipts/2836-reference.log')==raw('sources/2836/ROOT_REPLAY.txt')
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
            replay('sources/2833/verify.py','rect',isolated=False)
            replay('sources/2836/verify.py','cover',isolated=False)
            if opts.archives:
                replay('reference_native.py','published',opts.archives)
    print(f'PASS Wave 359 portable manifest, 62 immutable source pins, 8472 external receipt pins, {count} files')


if __name__=='__main__':
    main()
