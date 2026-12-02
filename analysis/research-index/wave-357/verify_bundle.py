"""Verify Wave 357's portable manifest, archived scope and exact offline replays."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import check_output
from sys import executable

ROOT=Path(__file__).resolve().parent
PREV=Path('sources/index-356')
HEADS={'2825':'56b5ee79ad2493a6b79a790645b6267e2c804ef9','2827':'eaa9db3bea0314db5f6dd63128e68d187e2fa3f2',
       '2829':'ce021cc1f470daadd988b0160204946336227942'}
MAIN='21ca85cc4eb2058ea165ceedabeb60425532a54d'
RELEASE='cd96a1757fb400b9d32f0fa8b401b4eaf74df4c3'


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
        RELEASE,'531f75be295fde5ccd268bd5a36faed1ecf4c4d5','68dec35ffa389906b17d0a9521a03376abc6e84a',96,True)
    old=load(PREV/'manifest.json')
    assert len(rr['covered_paths'])==15
    for p,b in rr['covered_paths'].items():
        data=raw(PREV/p)
        assert blob(data)==b and (p=='manifest.json' or sha(data)==old[p])
    assert blob(raw(PREV/'manifest.json'))=='4c363a40fb258e2cb13ef18b41a8a8db5746a41e'
    pins=load('indices/immutable-pins.json')
    assert len(pins)==76 and pins.keys()=={p for p in manifest if p.startswith('sources/')}
    for k,v in pins.items():
        data=raw(k)
        h=k.split('/')[1]
        assert v['head']==(RELEASE if h=='index-356' else HEADS[h])
        assert (len(data),sha(data),blob(data))==(v['bytes'],v['sha256'],v['git_blob']),k
    for n in HEADS:
        base=Path(f'sources/{n}')
        for line in raw(base/'SHA256SUMS').decode().splitlines():
            h,name=line.split()
            assert sha(raw(base/name))==h,name
    ext=load('indices/external-receipts.json')
    assert [len(ext[n]['files']) for n in ('first','next','third')]==[960,2880,1472]
    for n in ext:
        assert all(size>0 and len(h)==64 for size,h in ext[n]['files'].values())
    previous=load(PREV/'index/followup-dependencies-356.json')
    graph=load('index/followup-dependencies-357.json')
    assert graph['main']==previous['main']==MAIN and graph['heads']==HEADS
    assert graph['release_side']==rr and graph['preceding_local_seal']=='0943c248f176ea6fa19beabea70bf6872a3bc01f'
    assert graph['upstream_pins']==previous['upstream_pins']|previous['heads']
    for label in ('priority_prs','historical_s65','public_definition','historical_estimator_supersession'):
        assert graph[label]==previous[label]
    assert graph['priority_prs']==[356,367,693,*range(765,775)]
    assert graph['edges'][13:]==previous['edges']
    assert set(map(lambda x:x[0],graph['edges'][:13]))=={2825,2827,2829}
    for name in ('best-onsets.md','best-onsets.json'):
        assert raw(Path('index')/name)==raw(PREV/'index'/name)
    cert=load('index/certificates.json')
    w=cert.pop('wave-357')
    assert cert==load(PREV/'index/certificates.json') and set(w)==set(HEADS)
    for n in w: assert w[n]['head']==HEADS[n]
    q=w['2825']
    assert q['stationary_contact_exact'] and q['nonnegative_triangle_equals_best_axis']
    assert q['actual_matrix_optimum'] is False and q['finite_onset'] is None
    assert q['square_drop']==['0.000031255556441','0.000031255556442']
    x=w['2827']
    assert (x['covered'],x['whole_gcd'],x['whole_missing'],x['ledger'])==([[0,5312]],None,[[5312,16001]],[67,5,2])
    assert x['missing_with_omission']==[[5280,5281],[5312,16001]] and x['terminal']==928882898
    assert x['open_keys']==[[1,1],[1,17]] and x['covered_gcd']=='1'
    assert w['2829']['finite_onset'] is None and w['2829']['harmonic_surcharge_exceeds_margin']
    assert w['2829']['unpriced_analytic_parameter']=='C_epsilon'
    result=load('sources/2827/range_certificate.json')
    omission=load('sources/2827/evidence/omission5280.json')
    assert result['whole_gcd'] is omission['whole_gcd'] is None
    assert (result['verified_clips'],omission['verified_clips'])==(5312,5311)
    assert result['whole_missing_ranges']==x['whole_missing']
    assert omission['whole_missing_ranges']==x['missing_with_omission']
    for file in ('native','native-reference','phase','2825-reference','2829-reference'):
        assert raw(f'receipts/{file}.log') in raw('receipts/full-regression.log')
    return len(manifest)+1


def replay(file,*args,ref,isolated=True):
    cmd=[executable,'-IB' if isolated else '-B',str(ROOT/file),*(str(a) for a in args)]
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
            for n in ('2825','2829'):
                log=f'receipts/{n}-reference.log'
                replay(f'sources/{n}/verify.py','--recheck-order',ref=log,isolated=False)
                assert raw(log)==raw(f'sources/{n}/ORDER_REPLAY.txt')
            if a.archives:
                replay('reference_native.py',a.archives,ref='receipts/native-reference.log')
    print(f'PASS Wave 357 portable manifest, 76 immutable source pins, 5312 external receipt pins, {count} files')


if __name__=='__main__':
    main()

