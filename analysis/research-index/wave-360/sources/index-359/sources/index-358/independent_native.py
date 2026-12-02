"""Refold the four signed native archives and reconstruct both fourth certificates."""
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
from json import dumps,loads
from math import ceil,gcd
from pathlib import Path
from sys import argv
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
BASE=HERE/'sources/index-357'
SRC=HERE/'sources/2831'
FOURTH='5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10'
FILENAME='D13_fixed_U_qp3_j10_s1_fourth_raw.zip'
spec=spec_from_file_location('wave357_native',BASE/'independent_native.py')
prior=module_from_spec(spec)
spec.loader.exec_module(prior)
core=prior.core
SPAN=((5312,6720),(6720,6888))
PACK=((6719,),(6720,6887))

def sha(b): return sha256(b).hexdigest()

def stage(reader,n,lo,hi):
    cal=core.decode(reader(f'evidence/{n}_calibration.json'))
    wave=core.decode(reader(f'evidence/{n}_wave.json'))
    met=core.decode(reader(f'evidence/{n}_metrics.json'))
    assert cal['stage']==wave['stage']==met['stage']==n and cal['range']==[lo,lo+32]
    assert met['range']==[lo,hi] and met['new_clips']==hi-lo
    assert met['skipped_clips']==(32 if n=='resume' else 0)
    assert len(cal['batch_us'])==4 and min(cal['batch_us'])>0
    assert cal['projected_us']==cal['elapsed_us']+((hi-lo-32)//8)*max(cal['batch_us'])
    assert cal['passes'] and cal['projected_us']<840_000_000
    assert met['calibration']==cal and wave['return_code']==0 and met['elapsed_s']<=wave['elapsed_s']<=900
    return cal,wave,met

def fourth(directory,row,m,old,known):
    archive=directory/FILENAME
    assert sha(archive.read_bytes())==FOURTH
    samples={}
    ranges={}
    pins={}
    with ZipFile(archive) as z:
        names=z.namelist()
        manifest={n.removeprefix('./'):h for h,n in map(str.split,z.read('SHA256SUMS').decode().splitlines())}
        assert len(set(names))==len(names) and set(names)-{'SHA256SUMS'}==manifest.keys()
        def raw(n):
            b=z.read(n)
            assert sha(b)==manifest[n],n
            return b
        for n in ('range_certificate.json','evidence/omission5312.json','evidence/optional_plan.json','audit_fourth.py'):
            assert raw(n)==(SRC/n).read_bytes()
        assert raw('rank.json')==prior.RANK and sha(raw('sampled_harness.zip'))==prior.SAMPLE
        ctx=prior.CONTEXT[2]
        H=prior.HASHES[2]
        old_sha=sha(core.canon(old))
        seed=core.decode(raw('evidence/resume_seed.json'))
        assert seed==dict(stage='resume',old_plan_sha256=ctx,prior_archive_sha256=H,
                         skipped=[[i,known[i][3][1]] for i in range(5280,5312)])
        assert core.decode(raw('evidence/run_start.json'))==dict(
            prior_sha256=H,prior_certificate_sha256=old_sha,resume_plan_sha256=ctx,
            hard_budget_s=900,forecast_limit_s=840,serial_workers=1)
        a=stage(raw,'resume',*SPAN[0]); b=stage(raw,'optional',*SPAN[1])
        assert a[0]['projected_us']==628589266 and b[0]['projected_us']==772838750
        assert 0<a[1]['elapsed_s']<b[1]['elapsed_s']<900
        decision=core.decode(raw('evidence/optional_decision.json'))
        used=decision['elapsed_us']
        assert ceil(a[1]['elapsed_s']*10**6)<=used<900_000_000
        max_batch=a[2]['max_batch_us']
        batches=max(0,min(60,(840_000_000-used-60_000_000)//max_batch))
        assert batches==21 and decision==dict(elapsed_us=used,remaining_before_840_us=840_000_000-used,
            fresh_setup_reserve_us=60_000_000,max_batch_us=max_batch,admitted_batches=batches)
        with ZipFile(directory/f'D13_fixed_U_qp3_j10_s1_third_raw.zip') as p:
            past=p.read('evidence/plan.json')
            assert sha(past)==ctx
        original=core.decode(past)
        assert original['whole_windows']==[row]
        opt=core.decode(raw('evidence/optional_plan.json'))
        left,right=SPAN[1]
        assert right==left+8*batches
        assert opt==dict(original,kind='one disjoint fourth-wave optional range',parent_plan_sha256=ctx,prior_sha256=H,
            admitted_range=[left,right],clip_ranges=[[left,right]],packed_reference_clips=[left,right-1],
            decision_sha256=sha(core.canon(decision)))
        assert core.decode(raw('evidence/optional_seed.json'))==dict(stage='optional',skipped=[],old_plan_sha256=ctx,prior_archive_sha256=H)
        for j,((lo,hi),folder,pin) in enumerate(zip(SPAN,('resumed','optional'),(ctx,manifest['evidence/optional_plan.json']),strict=True)):
            assert raw(f'evidence/{folder}/stocks.json')==prior.STOCK
            for i in range(lo,hi):
                name=f'evidence/{folder}/whole-1-1-{i:05d}.json'
                rr=raw(name)
                pins[name]=[len(rr),manifest[name]]
                ranges[i]=core.validate(rr,i,row,pin,i in PACK[j],m,samples)
        assert pins.keys()=={n for n in names if '/whole-' in n}
        for n in manifest.keys()-pins.keys(): raw(n)
    assert len(pins)==1576 and not known.keys()&ranges.keys()
    return ranges,(a,b,decision),dict(archive=FILENAME,sha256=FOURTH,files=pins)

def check(row,m,old,all_,fresh,calibration):
    a,b,decision=calibration
    assert sorted(all_)==list(range(6888))
    core.seams(all_,row)
    v0,_,atoms,_=core.add([all_[i] for i in range(5312)],m)
    assert old['covered_product']==f'{v0:x}' and old['verified_terminal']==sum(c for _,c,_ in atoms)==928882898
    for omit in (None,5312):
        present=[i for i in range(6888) if i!=omit]
        v,_,atoms,_=core.add([all_[i] for i in present],m)
        mask_count=sum(c for _,c,_ in atoms)
        parts=[core.interval(row,fresh,span,PACK[j],m,omit,style='range') for j,span in enumerate(SPAN)]
        assert parts[1]['terminal']==29377451
        if omit is None: assert parts[0]['terminal']==246210911
        right_entries=[all_[i] for i in range(5280,6720) if i!=omit]
        q,_,r_atoms,_=core.add(right_entries,m)
        right=dict(assigned_range=[5280,6720],verified_clips=len(right_entries),verified_terminal=sum(x[1] for x in r_atoms),
                   covered_product=f'{q:x}',interval_gcd=f'{gcd(q,m):x}' if omit is None else None)
        missing=core.intervals(sorted(set(range(row['clips']))-set(present)))
        assert [mask_count,missing]==([1204471260,[[6888,16001]]] if omit is None else [1204296258,[[5312,5313],[6888,16001]]])
        cert=dict(key=[1,1],phase=10,prior_sha256=prior.HASHES[2],prior_certificate_sha256=sha(core.canon(old)),resume_plan_sha256=prior.CONTEXT[2],
                  cover=row['cover'],whole_clips=16001,whole_status='open',whole_gcd=None,
                  sealed_ranges=core.intervals(present),whole_missing_ranges=missing,
                  verified_clips=len(present),verified_terminal=mask_count,covered_product=f'{v:x}',covered_product_gcd=f'{gcd(v,m):x}',
                  per_mask_products=atoms,existing_right=right,resumed_range=parts[0],resume_calibration=a[0],resume_wave=a[1],resume_metrics=a[2],
                  optional_decision=decision,optional_range=parts[1],optional_calibration=b[0],optional_wave=b[1],optional_metrics=b[2],
                  omitted_control_clip=omit,untouched_key=[1,17])
        raw=core.canon(cert)
        assert raw==(SRC/('range_certificate.json' if omit is None else 'evidence/omission5312.json')).read_bytes()
        print('PASS #2831',len(present),mask_count,'covered gcd',gcd(v,m),'whole gcd null',missing,sha(raw))
    print('PASS #2831 32 original skips; resume [5312,6720); 21 optional batches [6720,6888); three fresh packed commitments')
    print('PASS #2831 original signed physical cuts',core.bounds(row,0,6888),core.bounds(row,0,16001))

def main(directory,show):
    row,mod,docs,pins,gate=prior.archives(directory)
    prior.audits(row,mod,docs,gate)
    known={}
    for entries in docs:
        assert not known.keys()&entries.keys()
        known.update(entries)
    old=core.decode((BASE/'sources/2827/range_certificate.json').read_bytes())
    fresh,cal,pin=fourth(directory,row,mod,old,known)
    check(row,mod,old,known|fresh,fresh,cal)
    pins['fourth']=pin
    if show:
        print(dumps(pins,sort_keys=True,indent=2))
    else:
        assert pins==loads((HERE/'indices/external-receipts.json').read_bytes())

if __name__=='__main__':
    assert __debug__ and len(argv) in (2,3)
    main(Path(argv[1]),len(argv)==3 and argv[2]=='--show-manifest')

