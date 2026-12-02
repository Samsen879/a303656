"""Reconstruct the scoped D13 j10 (1,1) cumulative and omission receipts."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from json import dumps, loads
from math import ceil, gcd
from pathlib import Path
from sys import argv, stderr
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
SRC=HERE/'sources/2841'
FILENAME='D13_fixed_U_qp3_j10_s1_sixth_raw.zip'
DIGEST='aa6e1e36006dd4f6077a83d7574f83a6bd09ee75802c33436965c2af4adea852'
SPAN=((8472,9912),(9912,10088))
NAMES=('main','extra')
spec=spec_from_file_location('wave359_native',HERE/'sources/index-359/independent_native.py')
wave359=module_from_spec(spec)
spec.loader.exec_module(wave359)
prior,core,wave358=wave359.prior,wave359.core,wave359.wave358


def sha(raw):
    return sha256(raw).hexdigest()


def stage(read,name,lo,hi):
    cal,metrics,wave=(read(f'evidence/{name}_{label}.json') for label in ('calibration','metrics','wave'))
    assert cal['stage']==metrics['stage']==wave['stage']==name
    assert cal['range']==[lo,lo+40] and metrics['range']==[lo,hi]
    batches=cal['batch_us']
    assert len(batches)==5 and min(batches)>0
    reserve=cal['packed_endpoint_reserve_us']
    assert reserve==8_000_000
    projection=cal['elapsed_us']+((hi-lo)//8-5)*max(batches[1:])+reserve
    assert projection==cal['projected_us']<840_000_000 and cal['passes'] is True
    assert (metrics['new_clips'],metrics['skipped_clips'],metrics['stop'])==(hi-lo,0,'finished')
    assert metrics['max_batch_us']>=max(batches) and metrics['calibration']==cal
    assert 0<sum(metrics['rss_kib'])<=224*1024
    assert 0<metrics['elapsed_s']<=wave['elapsed_s']<900 and wave['return_code']==0
    return dict(calibration=cal,metrics=metrics,wave=wave)


def sixth(directory,row,m,old):
    path=directory/FILENAME
    assert sha(path.read_bytes())==DIGEST
    original=prior.CONTEXT[2]
    with ZipFile(directory/'D13_fixed_U_qp3_j10_s1_third_raw.zip') as z:
        byte=z.read('evidence/plan.json')
    assert sha(byte)==original
    template=core.decode(byte)
    assert template['whole_windows']==[row]
    old_hash=sha(core.canon(old))
    pins,fresh={},{}
    with ZipFile(path) as z:
        names=z.namelist()
        lines=[line.split() for line in z.read('SHA256SUMS').decode().splitlines()]
        manifest={p.removeprefix('./'):h for h,p in lines}
        assert len(set(names))==len(names) and len(manifest)==len(lines)
        assert manifest.keys()==set(names)-{'SHA256SUMS'}
        def raw(name):
            b=z.read(name)
            assert sha(b)==manifest[name],name
            return b
        def read(name):
            return core.decode(raw(name))
        assert raw('rank.json')==prior.RANK and sha(raw('sampled_harness.zip'))==prior.SAMPLE
        pinned={'range_certificate.json','fifth.py','sixth.py','audit_sixth.py','rank.json'}
        pinned.update('evidence/'+n+'.json' for n in ('run_start','main_plan','main_calibration','main_metrics',
            'main_wave','extra_decision','extra_plan','extra_calibration','extra_metrics','extra_wave','omission8472'))
        for n in pinned:
            assert raw(n)==(SRC/n).read_bytes()
        assert raw('fifth.py')==(wave359.SRC/'fifth.py').read_bytes()
        assert read('evidence/run_start.json')==dict(prior_sha256=wave359.FIFTH,
             prior_certificate_sha256=old_hash,original_plan_sha256=original,main=[8472,9912],
             hard_seconds=900,forecast_seconds=840,serial_workers=1,calibration_clips=40)
        metas=[stage(read,n,*span) for n,span in zip(NAMES,SPAN,strict=True)]
        assert [meta['calibration']['projected_us'] for meta in metas]==[664279996,782203092]
        main,extra=metas
        assert main['wave']['elapsed_s']<extra['wave']['elapsed_s']
        decision=read('evidence/extra_decision.json')
        spent=decision['elapsed_us']
        assert ceil(main['wave']['elapsed_s']*10**6)<=spent<900_000_000
        top_batch=main['metrics']['max_batch_us']
        batches=min(48,max(0,(840_000_000-spent-60_000_000)//top_batch))
        assert batches==22 and 9912+8*batches==10088
        assert decision==dict(elapsed_us=spent,max_batch_us=top_batch,reserve_us=60_000_000,admitted_batches=batches)
        for name,(lo,hi),meta in zip(NAMES,SPAN,metas,strict=True):
            plan=f'evidence/{name}_plan.json'
            assert read(plan)==dict(template,kind=f'sixth serial {name}',
                parent_plan_sha256=original,prior_sha256=wave359.FIFTH,prior_certificate_sha256=old_hash,
                admitted_range=[lo,hi],clip_ranges=[[lo,hi]],packed_reference_clips=[lo,hi-1])
            context=manifest[plan]
            meta['plan_sha256']=context
            assert raw(f'evidence/{name}/stocks.json')==prior.STOCK
            for i in range(lo,hi):
                p=f'evidence/{name}/whole-1-1-{i:05d}.json'
                b=raw(p)
                pins[p]=[len(b),manifest[p]]
                fresh[i]=core.validate(b,i,row,context,i in (lo,hi-1),m,{})
        assert len(fresh)==len(pins)==1616
        assert pins.keys()=={p for p in names if '/whole-' in p}
        for p in manifest.keys()-pins.keys():
            raw(p)
    return fresh,metas,decision,dict(archive=FILENAME,sha256=DIGEST,files=pins)


def extension(row,m,old,known,fresh,metas,decision):
    assert sorted(known)==list(range(8472)) and not known.keys()&fresh.keys()
    joined=known|fresh
    assert sorted(joined)==list(range(10088)) and row['clips']==16001
    core.seams(joined,row)
    old_prod,_,old_masks,_=core.add([known[i] for i in range(8472)],m)
    assert old['covered_product']==f'{old_prod:x}' and old['per_mask_products']==old_masks
    assert old['verified_terminal']==sum(c for _,c,_ in old_masks)==1481455069
    for omit,total in ((None,1764035627),(8472,1763860420)):
        ids=[i for i in range(10088) if i!=omit]
        value,_,masks,_=core.add([joined[i] for i in ids],m)
        count=sum(c for _,c,_ in masks)
        g=gcd(value,m)
        assert count==total and g==1
        parts=[]
        for (lo,hi),meta in zip(SPAN,metas,strict=True):
            p=core.interval(row,fresh,(lo,hi),(lo,hi-1),m,omit,style='range')
            parts.append(dict(p,**meta))
        assert parts[1]['terminal']==30774009
        assert parts[0]['terminal']==(251806549 if omit is None else 251631342)
        assert count==old['verified_terminal']+sum(p['terminal'] for p in parts)
        missing=core.intervals(sorted(set(range(row['clips']))-set(ids)))
        assert missing==([[10088,16001]] if omit is None else [[8472,8473],[10088,16001]])
        out=dict(key=[1,1],phase=10,prior_sha256=wave359.FIFTH,prior_certificate_sha256=sha(core.canon(old)),
            original_plan_sha256=prior.CONTEXT[2],cover=row['cover'],whole_clips=16001,whole_status='open',
            whole_gcd=None,sealed_ranges=core.intervals(ids),whole_missing_ranges=missing,
            verified_clips=len(ids),verified_terminal=count,covered_product=f'{value:x}',
            covered_product_gcd=f'{g:x}',per_mask_products=masks,main_range=parts[0],
            extra_decision=decision,extra_range=parts[1],omitted_control_clip=omit)
        b=core.canon(out)
        assert b==(SRC/('range_certificate.json' if omit is None else 'evidence/omission8472.json')).read_bytes()
        print('PASS #2841',len(ids),count,'covered gcd',g,'whole gcd null',missing,sha(b))
    print('PASS #2841 two 40-clip forecasts; 22 additional batches; four fresh packed commitments')
    print('PASS #2841 genuine signed physical cuts',core.bounds(row,0,10088),core.bounds(row,0,16001))


def main(directory,show):
    row,m,docs,pins,gate=prior.archives(directory)
    prior.audits(row,m,docs,gate)
    known={}
    for doc in docs:
        assert not known.keys()&doc.keys()
        known.update(doc)
    third=core.decode((wave358.BASE/'sources/2827/range_certificate.json').read_bytes())
    fresh,cal,pins['fourth']=wave358.fourth(directory,row,m,third,known)
    wave358.check(row,m,third,known|fresh,fresh,cal)
    known.update(fresh)
    fourth=core.decode((wave358.SRC/'range_certificate.json').read_bytes())
    fresh,metas,decision,seed,pins['fifth']=wave359.fifth(directory,row,m,fourth)
    wave359.verify_extension(row,m,fourth,known,fresh,metas,decision,seed)
    known.update(fresh)
    fifth=core.decode((wave359.SRC/'range_certificate.json').read_bytes())
    fresh,metas,decision,pins['sixth']=sixth(directory,row,m,fifth)
    extension(row,m,fifth,known,fresh,metas,decision)
    if show:
        print(dumps(pins,indent=2,sort_keys=True),file=stderr)
    else:
        assert pins==loads((HERE/'indices/external-receipts.json').read_bytes())


if __name__=='__main__':
    assert __debug__ and (len(argv)==2 or (len(argv)==3 and argv[2]=='--show-manifest'))
    main(Path(argv[1]),len(argv)==3)
