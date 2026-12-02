"""Offline fold of all five immutable D13 j10 (1,1) receipt archives."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from json import dumps, loads
from math import ceil, gcd
from pathlib import Path
from sys import argv, stderr
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
BASE = HERE / 'sources/index-358'
SRC = HERE / 'sources/2838'
FILENAME = 'D13_fixed_U_qp3_j10_s1_fifth_raw.zip'
FIFTH = 'a808565201d57ab7e159f29bbc85feeee0cf4a51de26cc6d7f03b1c0f1602aab'
SPANS = ((6888, 8328), (8328, 8472))
NAMES = ('main', 'extra')
spec = spec_from_file_location('wave358_native', BASE / 'independent_native.py')
wave358 = module_from_spec(spec)
spec.loader.exec_module(wave358)
prior, core = wave358.prior, wave358.core


def sha(b):
    return sha256(b).hexdigest()


def stage(read, name, span, skipped, reserve):
    lo, hi = span
    cal, wave, metrics = (read(f'evidence/{name}_{kind}.json')
                          for kind in ('calibration', 'wave', 'metrics'))
    assert cal['stage'] == wave['stage'] == metrics['stage'] == name
    assert cal['range'] == [lo+skipped, lo+skipped+32]
    assert len(cal['batch_us']) == 4 and min(cal['batch_us']) > 0
    projected = cal['elapsed_us'] + ((hi-lo-skipped-32)//8)*max(cal['batch_us']) + reserve
    assert cal['projected_us'] == projected < 840_000_000 and cal['passes'] is True
    assert cal['packed_endpoint_reserve_us'] == reserve
    assert metrics['calibration'] == cal and metrics['range'] == [lo, hi]
    assert (metrics['new_clips'], metrics['skipped_clips'], metrics['stop']) == (hi-lo-skipped, skipped, 'finished')
    assert metrics['max_batch_us'] >= max(cal['batch_us'])
    assert 0 < sum(metrics['rss_kib']) <= 224*1024
    assert 0 < metrics['elapsed_s'] <= wave['elapsed_s'] < 900 and wave['return_code'] == 0
    return dict(calibration=cal, wave=wave, metrics=metrics)


def fifth(directory, row, modulus, previous):
    archive = directory/FILENAME
    assert sha(archive.read_bytes()) == FIFTH
    old_sha = sha(core.canon(previous))
    template_sha = prior.CONTEXT[2]
    with ZipFile(directory/'D13_fixed_U_qp3_j10_s1_third_raw.zip') as old_zip:
        template_raw = old_zip.read('evidence/plan.json')
    assert sha(template_raw) == template_sha
    template = core.decode(template_raw)
    assert template['whole_windows'] == [row]
    with ZipFile(archive) as z:
        names = z.namelist()
        pairs = [line.split() for line in z.read('SHA256SUMS').decode().splitlines()]
        manifest = {n.removeprefix('./'):h for h,n in pairs}
        assert len(set(names)) == len(names) and len(manifest) == len(pairs)
        assert set(names)-{'SHA256SUMS'} == manifest.keys()
        def raw(n):
            b = z.read(n)
            assert sha(b) == manifest[n], n
            return b
        def read(n):
            return core.decode(raw(n))

        assert raw('rank.json') == prior.RANK and sha(raw('sampled_harness.zip')) == prior.SAMPLE
        for name in ('range_certificate.json', 'audit_fifth.py', 'fifth.py', 'rank.json'):
            assert raw(name) == (SRC/name).read_bytes()
        for name in ('run_start', 'main_plan', 'main_seed', 'main_calibration', 'main_metrics', 'main_wave',
                     'extra_decision', 'extra_plan', 'extra_calibration', 'extra_metrics', 'extra_wave', 'omission6888'):
            name = f'evidence/{name}.json'
            assert raw(name) == (SRC/name).read_bytes()

        root = 'evidence_sample/main_'
        probe = read('evidence_startup_probe/main_wave.json')
        assert probe['return_code'] == 1 and 0 < probe['elapsed_s'] < 1
        assert not any(n.startswith('evidence_startup_probe/') and '/whole-' in n for n in names)
        c, mt, wa = (read(root+k+'.json') for k in ('calibration', 'metrics', 'wave'))
        assert c['stage'] == mt['stage'] == wa['stage'] == 'main'
        assert c['range'] == [6888,6920] and c['passes'] is False
        assert len(c['batch_us']) == 4 and min(c['batch_us']) > 0
        assert c['projected_us'] == c['elapsed_us'] + 176*max(c['batch_us']) >= 840_000_000
        assert (mt['new_clips'], mt['skipped_clips'], mt['stop'], mt['calibration']) == (32,0,'forecast_840_at_first_32',c)
        assert wa['return_code'] == 0 and 0 < mt['elapsed_s'] <= wa['elapsed_s'] < 60
        seed_us = ceil((probe['elapsed_s']+wa['elapsed_s'])*10**6)
        assert seed_us == 26689251
        assert read('evidence/run_start.json') == dict(prior_sha256=wave358.FOURTH,
            prior_certificate_sha256=old_sha, original_plan_sha256=template_sha,
            main=[6888,8328], hard_seconds=900, forecast_seconds=840, serial_workers=1, elapsed_seed_us=seed_us)
        metas = [stage(read,*args) for args in zip(NAMES,SPANS,(32,0),(8000000,0),strict=True)]
        assert metas[0]['wave']['elapsed_s'] < metas[1]['wave']['elapsed_s']
        decision = read('evidence/extra_decision.json')
        used = decision['elapsed_us']
        assert ceil(metas[0]['wave']['elapsed_s']*10**6) <= used < 900_000_000
        max_batch = metas[0]['metrics']['max_batch_us']
        batches = min(48,max(0,(840_000_000-used-60_000_000)//max_batch))
        assert batches == 18 and 8328+8*batches == 8472
        assert decision == dict(elapsed_us=used,max_batch_us=max_batch,reserve_us=60_000_000,admitted_batches=batches)

        fresh, pins, copies, hashes = {}, {}, set(), []
        for meta,name,(lo,hi) in zip(metas,NAMES,SPANS,strict=True):
            plan_file = f'evidence/{name}_plan.json'
            assert read(plan_file) == dict(template,kind=f'fifth serial {name}',
                parent_plan_sha256=template_sha,prior_sha256=wave358.FOURTH,prior_certificate_sha256=old_sha,
                admitted_range=[lo,hi],clip_ranges=[[lo,hi]],packed_reference_clips=[lo,hi-1])
            meta['plan_sha256'] = manifest[plan_file]
            assert raw(f'evidence/{name}/stocks.json') == prior.STOCK
            if name == 'main':
                assert raw('evidence_sample/main/stocks.json') == prior.STOCK
                assert raw('evidence_sample/main_plan.json') == raw(plan_file)
            for i in range(lo,hi):
                name_i = f'whole-1-1-{i:05d}.json'
                path = f'evidence/{name}/{name_i}'
                data = raw(path)
                pins[path] = [len(data),manifest[path]]
                fresh[i] = core.validate(data,i,row,manifest[plan_file],i in (lo,hi-1),modulus,{})
                if i < 6920:
                    dup = f'evidence_sample/main/{name_i}'
                    assert raw(dup) == data
                    hashes.append([i,manifest[path]])
                    copies.add(dup)
        assert len(pins) == 1584 and len(copies) == 32
        assert set(pins)|copies == {n for n in names if '/whole-' in n}
        assert hashes == read('evidence/main_seed.json')
        for name in manifest.keys()-pins.keys()-copies:
            raw(name)
    return fresh, metas, decision, seed_us, dict(archive=FILENAME,sha256=FIFTH,files=pins)


def verify_extension(row,m,old,known,fresh,metas,decision,seed_us):
    assert not known.keys() & fresh.keys()
    joined = known|fresh
    assert sorted(joined)==list(range(8472)) and row['clips']==16001
    core.seams(joined,row)
    prod0,_,masks0,_=core.add([known[i] for i in range(6888)],m)
    assert old['covered_product']==f'{prod0:x}' and old['per_mask_products']==masks0
    assert sum(c for _,c,_ in masks0)==1204471260
    seed = core.interval(row,fresh,(6888,6920),(6888,),m,style='range')
    assert seed['terminal']==5595770
    for omit in (None,6888):
        ids=[i for i in range(8472) if i!=omit]
        p0,_,masks,_=core.add([joined[i] for i in ids],m)
        terminal=sum(n for _,n,_ in masks)
        sections=[]
        for span,meta in zip(SPANS,metas,strict=True):
            lo,hi=span
            section=core.interval(row,fresh,span,(lo,hi-1),m,omit,style='range')
            sections.append(dict(section,**meta))
        actual_gcd=gcd(p0,m)
        missing=core.intervals(sorted(set(range(row['clips']))-set(ids)))
        assert actual_gcd==1 and sections[1]['terminal']==25178646
        assert terminal==old['verified_terminal']+sum(r['terminal'] for r in sections)
        if omit is None:
            assert terminal==1481455069 and missing==[[8472,16001]]
        else:
            assert missing==[[6888,6889],[8472,16001]]
        certificate=dict(key=[1,1],phase=10,prior_sha256=wave358.FOURTH,prior_certificate_sha256=sha(core.canon(old)),
            original_plan_sha256=prior.CONTEXT[2],cover=row['cover'],whole_clips=16001,whole_status='open',whole_gcd=None,
            sealed_ranges=core.intervals(ids),whole_missing_ranges=missing,verified_clips=len(ids),verified_terminal=terminal,
            covered_product=f'{p0:x}',covered_product_gcd=f'{actual_gcd:x}',per_mask_products=masks,
            sampled_range=seed,elapsed_seed_us=seed_us,main_range=sections[0],extra_decision=decision,extra_range=sections[1],
            omitted_control_clip=omit)
        raw=core.canon(certificate)
        assert raw==(SRC/('range_certificate.json' if omit is None else 'evidence/omission6888.json')).read_bytes()
        print('PASS #2838',len(ids),terminal,'covered gcd',actual_gcd,'whole gcd null',missing,sha(raw))
    print('PASS #2838 32 duplicate seed receipts; both forecasts; 18 extra batches; four fresh packed commitments')
    print('PASS #2838 original signed physical cuts',core.bounds(row,0,8472),core.bounds(row,0,16001))


def main(directory,show):
    row,modulus,docs,pins,gate=prior.archives(directory)
    prior.audits(row,modulus,docs,gate)
    known={}
    for entries in docs:
        assert not known.keys()&entries.keys()
        known.update(entries)
    old=core.decode((wave358.BASE/'sources/2827/range_certificate.json').read_bytes())
    fourth,calibration,pins['fourth']=wave358.fourth(directory,row,modulus,old,known)
    wave358.check(row,modulus,old,known|fourth,fourth,calibration)
    known.update(fourth)
    latest=core.decode((wave358.SRC/'range_certificate.json').read_bytes())
    fresh,metas,decision,seed_us,pins['fifth']=fifth(directory,row,modulus,latest)
    verify_extension(row,modulus,latest,known,fresh,metas,decision,seed_us)
    if show:
        print(dumps(pins,sort_keys=True,indent=2),file=stderr)
    else:
        assert pins==loads((HERE/'indices/external-receipts.json').read_bytes())


if __name__=='__main__':
    assert __debug__ and (len(argv)==2 or (len(argv)==3 and argv[2]=='--show-manifest'))
    main(Path(argv[1]),len(argv)==3)
