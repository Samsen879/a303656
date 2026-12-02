"""Verify the compact Wave 355 index and optionally cold-replay its controls."""

from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from os import environ
from pathlib import Path
from subprocess import check_output
from sys import executable

HERE = Path(__file__).resolve().parent
PREV = Path('sources/index-354')
HEADS = {
    '2808': '916231975af7853614f0bfbc3a1a146aa4aba486',
    '2810': '9c713fb853a525617867999b9682b4d21c630963',
    '2811': '1cce7d5c58a9cf857ebc81c55543e0317767467e',
}
LATER = {
    '2815': 'fd0bedb2e8dfe57ce417e25f5efc826107828c30',
    '2818': '72d86ba7a9e5b68ce8d7a8b4b3c1d122bc046cf6',
}
MAIN = '21ca85cc4eb2058ea165ceedabeb60425532a54d'
RELEASE = '3ac0de2ade1de3952e243fe729736a95779c484d'


def raw(p):
    return (HERE/p).read_bytes()


def load(p):
    return loads(raw(p))


def sha(b):
    return sha256(b).hexdigest()


def git_blob(b):
    return sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()


def manifest():
    expected = load('manifest.json')
    actual = {p.relative_to(HERE).as_posix() for p in HERE.rglob('*')
              if p.is_file() and p != HERE/'manifest.json'}
    assert actual == expected.keys()
    for path,digest in expected.items():
        assert sha(raw(path))==digest, path
    return len(actual)+1


def scope():
    release=load('indices/release-readback.json')
    assert (release['head'],release['tree'],release['subtree'],release['tree_path_count'])==(
        RELEASE,'82927954df04b796672c05f6622e8990c3d06a77','960335e43a22065cba34be50a67a856f4e8c7aef',53)
    prior_manifest=load(PREV/'manifest.json')
    assert len(release['covered_paths'])==6
    for p,h in release['covered_paths'].items():
        b=raw(PREV/p)
        assert git_blob(b)==h and (p=='manifest.json' or sha(b)==prior_manifest[p])
    assert git_blob(raw(PREV/'manifest.json'))=='0d9742de734df3c3d74f7219750b99e80048f28a'

    graph=load('index/followup-dependencies-355.json')
    old=load(PREV/'index/followup-dependencies-354.json')
    assert graph['main']==old['main']==MAIN and graph['heads']==HEADS
    assert graph['priority_prs']==old['priority_prs']==[356,367,693,*range(765,775)]
    assert graph['public_definition']==old['public_definition']
    assert graph['upstream_pins']=={**old['upstream_pins'],**old['heads']}
    assert graph['release_side']==release and graph['preceding_local_seal']=='26fe6dc7366843fcb10fbac7d151157f64c79dac'
    assert graph['later_ledger_readback_pins']==LATER
    assert graph['historical_estimator_supersession']==old['historical_estimator_supersession']
    h=graph['historical_s65']
    assert (h['pr'],h['head'],h['audit_wave'],h['onset'],h['denominator'],h['comparison_only'])==(
        2384,'75c52451f57643be7a2be85b3c7004308b422262',287,'X >= 2^(2^65)','floor(2X)-floor(X)',True)
    assert (h['strict_split5_ppm'],h['strict_split17_ppm'])==('224.202272783652','224.202242748242')
    new=[(2808,2785),(2808,2764),(2808,2757),(2808,2781),(2808,2787),(2808,2804),(2810,2806),
         (2811,2808),(2811,2785),(2811,2764),(2811,2757),(2811,2781),(2811,2787),(2815,2811),(2818,2815)]
    assert list(map(lambda edge:tuple(edge[:2]),graph['edges'][:len(new)]))==new
    assert graph['edges'][len(new):]==old['edges']
    for name in ('best-onsets.md','best-onsets.json'):
        assert raw(Path('index')/name)==raw(PREV/'index'/name)
    cert=load('index/certificates.json')
    w=cert.pop('wave-355')
    assert cert==load(PREV/'index/certificates.json') and set(w)==set(HEADS)
    for n in HEADS: assert w[n]['head']==HEADS[n]
    assert w['2808']['clips']==22 and w['2808']['terminal']==3898884 and w['2808']['whole_gcd'] is None
    assert w['2810']['lean_axioms_checked']==64 and w['2810']['analytical_asymptotic'] is False
    assert w['2811']['latest_ledger_after_2815']==dict(excluded=67,rank_empty=5,open_keys=[[1,1],[1,17]])
    assert w['2811']['2818_readback']==dict(first_interval=[0,960],whole_remaining=[[960,16001]],whole_gcd=None)
    assert w['2811']['constant_denominator']==751523345253473997563299418129
    assert w['2811']['native_positions']==517429804303190
    assert w['2811']['gcd']=='1' and w['2811']['terminal']==473179263
    return graph,w


def inputs(graph,w):
    pins=load('indices/immutable-pins.json')
    sources={p.relative_to(HERE).as_posix() for p in (HERE/'sources').rglob('*') if p.is_file()}
    assert len(pins)==82 and pins.keys()==sources
    for path,pin in pins.items():
        b=raw(path)
        assert (len(b),sha(b),git_blob(b))==(pin['bytes'],pin['sha256'],pin['git_blob']), path
        n=path.split('/')[1]
        h=RELEASE if n=='index-354' else HEADS.get(n) or LATER.get(n) or graph['upstream_pins'][n]
        assert h==pin['head']
    for pr in HEADS:
        base=Path('sources')/pr
        for line in raw(base/'SHA256SUMS').decode().splitlines():
            digest,path=line.split()
            assert sha(raw(base/path))==digest, path
    for line in raw('sources/2810/REUSED-CUBE.sha256').decode().splitlines():
        digest,path=line.split()
        data=raw(Path('sources/2810')/path)
        assert sha(data)==digest and data==raw(Path('sources/2806')/path)
    ext=load('indices/external-receipts.json')
    assert set(ext)=={'2808','2811'}
    assert len(ext['2808']['files'])==22 and len(ext['2811']['files'])==2469
    for n in ext: assert ext[n]['sha256']==w[n]['archive_sha256']
    plan=load('sources/2811/evidence/plan.json')
    assert plan['clip_ranges']==[[0,1232],[1232,2469]]
    assert plan['rank_sha256']==sha(raw('sources/2785/exact.json'))
    assert sha(raw('sources/2811/evidence/fold/result.json'))==w['2811']['fold_sha256']
    lean=raw('receipts/2810-lean.log')
    assert sum(b' depends on axioms:' in l or l.endswith(b'does not depend on any axioms') for l in lean.splitlines())==64
    for path in ('2810-lean.log','independent.log','reference.log'):
        assert raw('receipts/'+path) in raw('receipts/full-regression.log')


def run(a):
    options=[]
    for name,value,n in (('--sample',a.sample_archive,'2808'),('--whole',a.raw_archive,'2811')):
        if value is not None:
            assert sha(value.read_bytes())==load('indices/external-receipts.json')[n]['sha256']
            options+=[name,str(value.resolve())]
    out=check_output([executable,'-IB',str(HERE/'independent.py'),*options],timeout=90)
    target=raw('receipts/independent.log')
    if a.sample_archive and a.raw_archive:
        assert out==target
    else:
        assert set(out.splitlines())<=set(target.splitlines())
    print(out.decode(),end='')
    if a.reference:
        assert options,'external archive paths required for --reference'
        out=check_output([executable,'-IB',str(HERE/'reference_replay.py'),*options],timeout=90)
        target=raw('receipts/reference.log')
        if a.sample_archive and a.raw_archive: assert out==target
        else: assert set(out.splitlines())<=set(target.splitlines())
        print(out.decode(),end='')
    if a.lean:
        env={**environ,'LEAN':str(a.lean.resolve())}
        out=check_output(['sh',str(HERE/'sources/2810/replay.sh')],env=env,timeout=90)
        # Architecture can differ. Compare the pinned version/commit and subsequent exact receipt.
        current,saved=out.splitlines(),raw('receipts/2810-lean.log').splitlines()
        assert b'version 4.28.0,' in current[0] and b'7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' in current[0]
        assert current[1:]==saved[1:]
        print(out.decode(),end='')


def main():
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument('--run',action='store_true')
    p.add_argument('--lean',type=Path)
    p.add_argument('--sample-archive',type=Path)
    p.add_argument('--raw-archive',type=Path)
    p.add_argument('--reference',action='store_true')
    a=p.parse_args()
    count=manifest()
    graph,w=scope()
    inputs(graph,w)
    assert a.run or not (a.lean or a.sample_archive or a.raw_archive or a.reference)
    if a.run: run(a)
    print(f'PASS Wave 355 manifest, 82 immutable source pins, 2491 external entry pins, {count} portable files')


if __name__=='__main__':
    main()

