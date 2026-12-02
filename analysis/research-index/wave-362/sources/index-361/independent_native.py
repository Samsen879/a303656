"""Reconstruct the seventh D13 signed j10 receipt prefix without native execution."""
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
from json import dumps,loads
from math import ceil,gcd
from pathlib import Path
from sys import argv,stderr
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
SRC=HERE/'sources/2846'
BASE=HERE/'sources/index-360'
ARCHIVE='D13_fixed_U_qp3_j10_s1_seventh_raw.zip'
DIGEST='90ad4e74eb911a1ee5d70176a25db8fe6bb0cbeb765f0cc2114e182cd3e2ae45'
FIRST,LAST=10088,11528
NPROBE=40
RESERVE=8_000_000
TARGET=840_000_000
spec=spec_from_file_location('wave360_native',BASE/'independent_native.py')
oldwave=module_from_spec(spec)
spec.loader.exec_module(oldwave)
core=oldwave.core
prior=oldwave.prior


def sha(b):
    return sha256(b).hexdigest()


def logs(read):
    probe,run='evidence_probe/main_','evidence/main_'
    pcal,pm,pw=[read(probe+n+'.json') for n in ('calibration','metrics','wave')]
    assert pcal['range']==[FIRST,FIRST+NPROBE] and pcal['stage']=='main'
    pb=pcal['batch_us']
    assert len(pb)==NPROBE//8 and min(pb)>0
    assert pcal['packed_endpoint_reserve_us']==RESERVE
    expected=pcal['elapsed_us']+((LAST-FIRST-NPROBE)//8)*max(pb[1:])+RESERVE
    assert pcal['projected_us']==expected==857642503 and expected>=TARGET and pcal['passes'] is False
    assert (pm['stage'],pm['range'],pm['new_clips'],pm['skipped_clips'],pm['stop'],pm['calibration'])==(
        'main',[FIRST,LAST],NPROBE,0,'forecast_840_at_calibration',pcal)
    assert pm['max_batch_us']==max(pb) and pw['stage']=='main' and pw['return_code']==0
    assert 0<pm['elapsed_s']<=pw['elapsed_s']<120
    spent=ceil(pw['elapsed_s']*10**6)
    assert spent==40855265
    cal,m,wave=[read(run+n+'.json') for n in ('calibration','metrics','wave')]
    assert wave['stage']==m['stage']==cal['stage']=='main' and wave['return_code']==0
    assert cal['range']==[FIRST+NPROBE,FIRST+2*NPROBE]
    bs=cal['batch_us']
    assert len(bs)==NPROBE//8 and min(bs)>0
    available=TARGET-1-cal['elapsed_us']-RESERVE
    admit=min(LAST,FIRST+2*NPROBE+8*max(0,available//max(bs)))
    expect=cal['elapsed_us']+((LAST-FIRST-2*NPROBE)//8)*max(bs)+RESERVE
    assert cal['admit_through']==admit==LAST
    assert cal['projected_us']==expect==814749649<TARGET
    assert cal['packed_endpoint_reserve_us']==RESERVE and cal['passes'] is True
    assert (m['range'],m['new_clips'],m['skipped_clips'],m['stop'],m['calibration'])==(
        [FIRST,LAST],LAST-FIRST-NPROBE,NPROBE,'finished',cal)
    assert m['max_batch_us']>=max(bs) and 0<sum(m['rss_kib'])<=224*1024
    assert 0<m['elapsed_s']<=wave['elapsed_s']<900
    decision=read('evidence/extra_decision.json')
    t=decision['elapsed_us']
    assert ceil(wave['elapsed_s']*10**6)<=t<900_000_000
    batch_max=max(m['max_batch_us'],pm['max_batch_us'])
    batches=min(48,max(0,(TARGET-t-60_000_000)//batch_max))
    assert batches==0 and decision==dict(elapsed_us=t,max_batch_us=batch_max,reserve_us=60_000_000,admitted_batches=batches)
    return spent,pcal,dict(wave=wave,metrics=m,calibration=cal),decision


def seventh(directory,row,m,old):
    path=directory/ARCHIVE
    assert sha(path.read_bytes())==DIGEST
    ctx=prior.CONTEXT[2]
    with ZipFile(directory/'D13_fixed_U_qp3_j10_s1_third_raw.zip') as z:
        raw_template=z.read('evidence/plan.json')
    assert sha(raw_template)==ctx
    template=core.decode(raw_template)
    assert template['whole_windows']==[row]
    old_sha=sha(core.canon(old))
    pins,fresh={},{}
    with ZipFile(path) as z:
        names=z.namelist()
        lines=[line.split() for line in z.read('SHA256SUMS').decode().splitlines()]
        manifest={p.removeprefix('./'):h for h,p in lines}
        assert len(set(names))==len(names) and len(manifest)==len(lines)
        assert manifest.keys()==set(names)-{'SHA256SUMS'}
        def raw(p):
            b=z.read(p)
            assert sha(b)==manifest[p],p
            return b
        def read(p):
            return core.decode(raw(p))
        for p in ('fifth.py','sixth.py','seventh.py','seventh_probe.py','audit_seventh.py','rank.json',
                  'range_certificate.json','evidence/omission10088.json'):
            assert raw(p)==(SRC/p).read_bytes()
        assert raw('sixth.py')==(oldwave.SRC/'sixth.py').read_bytes()
        assert raw('fifth.py')==(oldwave.wave359.SRC/'fifth.py').read_bytes()
        assert raw('rank.json')==prior.RANK and sha(raw('sampled_harness.zip'))==prior.SAMPLE
        spent,pcal,meta,decision=logs(read)
        start=read('evidence/run_start.json')
        gap=start['recovery_gap_us']
        assert gap==86026985 and spent+gap<meta['calibration']['elapsed_us']
        assert start==dict(prior_sha256=oldwave.DIGEST,prior_certificate_sha256=old_sha,original_plan_sha256=ctx,
            main=[FIRST,LAST],hard_seconds=900,forecast_seconds=840,serial_workers=1,calibration_clips=NPROBE,
            probe_elapsed_us=spent,recovery_gap_us=gap)
        plan='evidence/main_plan.json'
        assert read(plan)==dict(template,kind='seventh serial main',parent_plan_sha256=ctx,prior_sha256=oldwave.DIGEST,
            prior_certificate_sha256=old_sha,admitted_range=[FIRST,LAST],clip_ranges=[[FIRST,LAST]],
            packed_reference_clips=[FIRST,LAST-1])
        assert raw(plan)==raw('evidence_probe/main_plan.json')
        hash_plan=manifest[plan]
        meta['plan_sha256']=hash_plan
        assert 'evidence/extra_plan.json' not in names
        assert not any(n.startswith('evidence/extra/') for n in names)
        assert raw('evidence/main/stocks.json')==raw('evidence_probe/main/stocks.json')==prior.STOCK
        duplicate_hashes=[]
        copies=set()
        for i in range(FIRST,LAST):
            name=f'main/whole-1-1-{i:05d}.json'
            p='evidence/'+name
            b=raw(p)
            pins[p]=[len(b),manifest[p]]
            fresh[i]=core.validate(b,i,row,hash_plan,i in (FIRST,LAST-1),m,{})
            if i<FIRST+NPROBE:
                dup='evidence_probe/'+name
                assert raw(dup)==b
                duplicate_hashes.append([i,manifest[p]])
                copies.add(dup)
        assert len(fresh)==len(pins)==1440 and len(copies)==NPROBE
        assert set(pins)|copies=={p for p in names if '/whole-' in p}
        assert duplicate_hashes==read('evidence/main_seed.json')
        for p in manifest.keys()-pins.keys()-copies:
            raw(p)
    return fresh,(spent,gap,pcal,meta,decision),dict(archive=ARCHIVE,sha256=DIGEST,files=pins)


def verify_extension(row,m,old,known,fresh,details):
    spent,gap,pcal,meta,decision=details
    assert sorted(known)==list(range(FIRST)) and not known.keys()&fresh.keys()
    joined=known|fresh
    assert sorted(joined)==list(range(LAST)) and row['clips']==16001
    core.seams(joined,row)
    old_prod,_,old_masks,_=core.add([known[i] for i in range(FIRST)],m)
    assert old['covered_product']==f'{old_prod:x}' and old['per_mask_products']==old_masks
    assert sum(c for _,c,_ in old_masks)==old['verified_terminal']==1764035627
    sample=core.interval(row,fresh,(FIRST,FIRST+NPROBE),(FIRST,),m,style='range')
    assert sample['terminal']==6994470 and sample['verified_clips']==NPROBE
    for omit,total in ((None,2015842597),(FIRST,2015668044)):
        ids=[i for i in range(LAST) if i!=omit]
        value,_,masks,_=core.add([joined[i] for i in ids],m)
        count=sum(c for _,c,_ in masks)
        g=gcd(value,m)
        assert count==total and g==1
        stage=core.interval(row,fresh,(FIRST,LAST),(FIRST,LAST-1),m,omit,style='range')
        assert stage['terminal']==(251806970 if omit is None else 251632417)
        assert count==old['verified_terminal']+stage['terminal']
        missing=core.intervals(sorted(set(range(row['clips']))-set(ids)))
        assert missing==([[11528,16001]] if omit is None else [[10088,10089],[11528,16001]])
        out=dict(key=[1,1],phase=10,prior_sha256=oldwave.DIGEST,prior_certificate_sha256=sha(core.canon(old)),
            original_plan_sha256=prior.CONTEXT[2],cover=row['cover'],whole_clips=16001,whole_status='open',
            whole_gcd=None,sealed_ranges=core.intervals(ids),whole_missing_ranges=missing,verified_clips=len(ids),
            verified_terminal=count,covered_product=f'{value:x}',covered_product_gcd=f'{g:x}',per_mask_products=masks,
            sampled_range=sample,probe_elapsed_us=spent,recovery_gap_us=gap,probe_calibration=pcal,
            main_range=dict(stage,**meta),extra_decision=decision,extra_range=None,omitted_control_clip=omit)
        b=core.canon(out)
        assert b==(SRC/('range_certificate.json' if omit is None else 'evidence/omission10088.json')).read_bytes()
        print('PASS #2846',len(ids),count,'covered gcd',g,'whole gcd null',missing,sha(b))
    print('PASS #2846 40 reused probe receipts, one recovery charge, two packed commitments and no extra batches')
    print('PASS #2846 genuine signed physical cuts',core.bounds(row,0,LAST),core.bounds(row,0,16001))


def main(directory,show):
    row,m,docs,pins,gate=prior.archives(directory)
    prior.audits(row,m,docs,gate)
    known={}
    for doc in docs:
        assert not known.keys()&doc.keys()
        known.update(doc)
    w359,w358=oldwave.wave359,oldwave.wave358
    third=core.decode((w358.BASE/'sources/2827/range_certificate.json').read_bytes())
    fresh,cal,pins['fourth']=w358.fourth(directory,row,m,third,known)
    w358.check(row,m,third,known|fresh,fresh,cal)
    known.update(fresh)
    fourth=core.decode((w358.SRC/'range_certificate.json').read_bytes())
    fresh,metas,decision,seed,pins['fifth']=w359.fifth(directory,row,m,fourth)
    w359.verify_extension(row,m,fourth,known,fresh,metas,decision,seed)
    known.update(fresh)
    fifth=core.decode((w359.SRC/'range_certificate.json').read_bytes())
    fresh,metas,decision,pins['sixth']=oldwave.sixth(directory,row,m,fifth)
    oldwave.extension(row,m,fifth,known,fresh,metas,decision)
    known.update(fresh)
    sixth=core.decode((oldwave.SRC/'range_certificate.json').read_bytes())
    fresh,details,pins['seventh']=seventh(directory,row,m,sixth)
    verify_extension(row,m,sixth,known,fresh,details)
    if show:
        print(dumps(pins,indent=2,sort_keys=True),file=stderr)
    else:
        assert pins==loads((HERE/'indices/external-receipts.json').read_bytes())


if __name__=='__main__':
    assert __debug__ and (len(argv)==2 or (len(argv)==3 and argv[2]=='--show-manifest'))
    main(Path(argv[1]),len(argv)==3)
