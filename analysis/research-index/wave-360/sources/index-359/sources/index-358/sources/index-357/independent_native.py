"""Independently refold all 5312 supplied clip boxes under their original plans."""
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
from json import dumps,loads
from math import ceil,gcd,prod
from pathlib import Path
from sys import argv
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
BASE=HERE/'sources/index-356'
SRC=HERE/'sources/2827'
STOCK=(BASE/'sources/2815/evidence/fold/stocks.json').read_bytes()
RANK=(BASE/'sources/index-355/sources/2785/exact.json').read_bytes()
SAMPLE='08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850'
ROLES=('first','next','third')
HASHES=('507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27',
        '2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e',
        'e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf')
SPANS=(((0,480),(480,960)),((960,2400),(2400,3840)),((3840,5280),(5280,5312)))
DECLARED=(*SPANS[:2],((3840,5280),(5280,6720)))
PACKED=((0,137,479,480,719,959),(960,2399,2400,3839),(3840,5279,5280,6719))
CONTEXT=('3530803d33b912012df181786f50bd94d718ae0399d644a0a3d33412d174f0a5',
         '1e03bf54904b0b9cb49fc45e2f3699b67f818b7e0d28f0d7543e607f9acbdeb6',
         'ef5ea1cff8f1b908919aeac1d19a2e3d8c77b6686f303b38f3d3c7664c1ba0b8')
spec=spec_from_file_location('wave356_native',BASE/'independent_native.py')
core=module_from_spec(spec)
spec.loader.exec_module(core)

def sha(data): return sha256(data).hexdigest()

def read(z,name): return core.decode(z.read(name))

def calibration(z):
    values=[]
    for lane,first,remaining in ((0,3840,1408),(1,5280,1408)):
        name=f'evidence/worker-{lane}/calibration-000.json'
        c=read(z,name)
        assert c['after_new_clips']==c['first_32_verified']==32
        assert c['through_clip']==first+31 and len(c['batch_us'])==4
        assert c['remaining_projected_us']==max(c['batch_us'])*(remaining//8)
        forecast=c['elapsed_us']+c['remaining_projected_us']
        assert not c['fits_840'] and forecast>=840_000_000
        values.append(dict(lane=lane,sha256=sha(z.read(name)),projected_us=forecast))
    assert [v['projected_us'] for v in values]==[953576699,855194744]
    before,after=(read(z,f'evidence/wave-00{i}.json') for i in (0,1))
    assert before['lanes']==[0,1] and after['lanes']==[0]
    assert before['return_codes']==[0,0] and after['return_codes']==[0]
    reserve=ceil(before['elapsed_s'])+1
    assert reserve==after['prior_wave_budget_seconds']==30 and 900-reserve==after['remaining_guard_seconds']==870
    assert after['elapsed_s']<870
    name='evidence/worker-0/calibration-001.json'
    c=read(z,name)
    assert c['calibration_range']==[3872,3904] and c['through_clip']==3903
    assert c['after_new_clips']==c['first_32_verified']==32
    assert c['mode']=='serial_fallback' and c['prior_wave_budget_seconds']==reserve
    assert c['remaining_projected_us']==max(c['batch_us'])*(1376//8)
    projected=c['elapsed_us']+c['remaining_projected_us']
    assert c['fits_840'] and projected==764379371<840_000_000
    return dict(calibrations=values,both_under_840=False,probe_scope=[[3840,3872],[5280,5312]]),dict(
        paired_wave_elapsed_s=before['elapsed_s'],reserved_previous_seconds=reserve,
        elapsed_s=after['elapsed_s'],remaining_guard_seconds=870,calibration_sha256=sha(z.read(name)),
        projected_us=projected,fits_840=True)

def archives(parent):
    rank=core.decode(RANK)
    row,=[x for x in rank['windows'] if x['key']==[1,1]]
    assert row['clips']==16001 and row['cover']['edges']==[[30,31],[31,33]]
    start,step,total=row['native']
    low,high=row['physical']
    assert [low,high]==[(core.L+core.F-1)//core.F,core.H//core.F]
    assert step==32*3**21 and total==8796306673154233 and start-step<low<=start
    assert start+step*(total-1)<=high<start+step*total
    assert (total+row['clip_width']-1)//row['clip_width']==16001
    stock=dict(core.decode(STOCK))
    modulus=int(stock[31],16)
    assert modulus.bit_length()==row['cover']['modulus_bits']==3635
    order_plan=core.decode((BASE/'sources/index-355/sources/2764/exact.json').read_bytes())['residual_blocks']
    full=prod(int(v,16) for v in stock.values())
    for k,order,bits,digest in order_plan:
        n=int(stock[k],16)
        assert n.bit_length()==bits and sha(stock[k].encode())==digest and gcd(n,full//n)==1 and pow(3,order,n)==1
        for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
            if order%p==0:
                assert gcd(pow(3,order//p,n)-1,n)==1
    parsed=[]
    fingerprints={}
    admission=None
    for j,role in enumerate(ROLES):
        name=f'D13_fixed_U_qp3_j10_s1_{role}_raw.zip'
        archive=parent/name
        assert sha(archive.read_bytes())==HASHES[j]
        with ZipFile(archive) as z:
            names=z.namelist()
            manifest={n.removeprefix('./'):h for h,n in map(str.split,z.read('SHA256SUMS').decode().splitlines())}
            assert len(set(names))==len(names) and set(names)-{'SHA256SUMS'}==manifest.keys()
            def audited(n):
                b=z.read(n)
                assert sha(b)==manifest[n],n
                return b
            assert audited('rank.json')==RANK and sha(audited('sampled_harness.zip'))==SAMPLE
            plan=core.decode(audited('evidence/plan.json'))
            assert manifest['evidence/plan.json']==CONTEXT[j]
            assert plan['rank_sha256']==sha(RANK) and plan['whole_windows']==[row]
            assert plan['clip_ranges']==[list(v) for v in DECLARED[j]] and tuple(plan['packed_reference_clips'])==PACKED[j]
            assert plan['stock_blocks']==order_plan and plan['phase']==10 and plan['reference_only']==[]
            assert plan['native_engines']==['scan_only_six','standard_eight']
            if j==0:
                assert audited('compact.json')==(BASE/'sources/2818/compact.json').read_bytes()
                assert audited('evidence/plan.json')==(BASE/'sources/2818/evidence/plan.json').read_bytes()
            if j==1:
                assert audited('range_certificate.json')==(BASE/'sources/2823/range_certificate.json').read_bytes()
                assert audited('evidence/plan.json')==(BASE/'sources/2823/evidence/plan.json').read_bytes()
            if j==2:
                for p in ('evidence/plan.json','range_certificate.json','evidence/omission5280.json'):
                    assert audited(p)==(SRC/p).read_bytes()
                assert plan['joint_gate_for_lane_1'] and plan['calibration_clips']==32
                assert plan['predecessor_sha256']==HASHES[1]
                assert read(z,'range_certificate.json')['first_raw_sha256']==HASHES[0]
                assert core.decode((BASE/'sources/2823/range_certificate.json').read_bytes())['predecessor_sha256']==HASHES[0]
                assert plan['predecessor_certificate_sha256']==sha((BASE/'sources/2823/range_certificate.json').read_bytes())
                admission=calibration(z)
            pins={}
            entries={}
            for lane,(lo,hi) in enumerate(SPANS[j]):
                assert audited(f'evidence/worker-{lane}/stocks.json')==STOCK
                for i in range(lo,hi):
                    p=f'evidence/worker-{lane}/whole-1-1-{i:05d}.json'
                    b=audited(p)
                    pins[p]=[len(b),manifest[p]]
                    entries[i]=core.validate(b,i,row,CONTEXT[j],i in PACKED[j],modulus,{})
            assert pins.keys()=={p for p in names if '/whole-' in p}
            for p in manifest.keys()-pins.keys():
                audited(p)
            fingerprints[role]=dict(archive=name,sha256=HASHES[j],files=pins)
            parsed.append(entries)
    return row,modulus,parsed,fingerprints,admission

def audits(row,m,parsed,admission):
    joined={}
    for v in parsed:
        assert not joined.keys()&v.keys()
        joined.update(v)
    assert sorted(joined)==list(range(5312))
    core.seams(joined,row)
    for end,p,name,target in ((960,'sources/2818/compact.json','verified_terminal',167871523),
                              (3840,'sources/2823/range_certificate.json','verified_terminal',671483653)):
        q,_,atoms,_=core.add([joined[i] for i in range(end)],m)
        cert=core.decode((BASE/p).read_bytes())
        assert cert[name]==sum(c for _,c,_ in atoms)==target
        assert cert['covered_product']==f'{q:x}' and cert['whole_gcd'] is None
    paired,serial=admission
    for omit in (None,5280):
        present=[i for i in range(5312) if i!=omit]
        q,_,atoms,_=core.add([joined[i] for i in present],m)
        count=sum(a[1] for a in atoms)
        assert count==(928882898 if omit is None else 928708125)
        parts=[core.interval(row,parsed[2],span,PACKED[2],m,omit,style='range') for span in DECLARED[2]]
        assert parts[0]['terminal']==251803475 and parts[0]['interval_gcd']=='1'
        assert parts[1]['interval_gcd'] is None and parts[1]['missing_ranges']
        assert [v for part in parts for v in part['packed_reference_clips']]==([3840,5279,5280] if omit is None else [3840,5279])
        new=len(present)-3840
        missing=core.intervals(sorted(set(range(16001))-set(present)))
        assert missing==([[5312,16001]] if omit is None else [[5280,5281],[5312,16001]])
        cert=dict(key=[1,1],phase=10,plan_sha256=CONTEXT[2],first_raw_sha256=HASHES[0],
            predecessor_sha256=HASHES[1],predecessor_certificate_sha256=sha((BASE/'sources/2823/range_certificate.json').read_bytes()),
            paired_calibration=paired,joint_admission=None,serial_fallback=serial,
            cover=row['cover'],sealed_ranges=core.intervals(present),whole_missing_ranges=missing,
            whole_status='open',whole_gcd=None,whole_clips=16001,verified_clips=len(present),
            verified_terminal=count,covered_product=f'{q:x}',covered_product_gcd=f'{gcd(q,m):x}',
            per_mask_products=atoms,next_block_status='open',next_ranges=parts,next_verified_clips=new,
            next_verified_terminal=count-671483653,untouched_key=[1,17],omitted_control_clip=omit)
        b=core.canon(cert)
        assert b==(SRC/('range_certificate.json' if omit is None else 'evidence/omission5280.json')).read_bytes()
        print('PASS #2827',len(present),count,'covered gcd',gcd(q,m),'whole gcd null',missing,sha(b))
    print('PASS #2827 planned right lane remained 32 clips; forecasts 953576699 / 855194744; admitted serial forecast 764379371 us')
    print('PASS #2827 exact covered/whole physical cuts',core.bounds(row,0,5312),core.bounds(row,0,16001))

if __name__=='__main__':
    assert __debug__ and len(argv) in (2,3)
    row,m,entries,pins,gate=archives(Path(argv[1]))
    audits(row,m,entries,gate)
    if len(argv)==3:
        assert argv[2]=='--show-manifest'
        print(dumps(pins,sort_keys=True,indent=2))
    else:
        assert pins==loads((HERE/'indices/external-receipts.json').read_bytes())

