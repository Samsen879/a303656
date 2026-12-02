"""Independent exact fold of the supplied native receipt boxes. Uses no native engines."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import groupby
from json import dumps, loads
from math import gcd, prod, isqrt
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO,StringIO
from types import SimpleNamespace
from contextlib import redirect_stdout
from unittest.mock import patch

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'sources'
OLD=SRC/'index-355'/'sources'
F=44207255603145529268429377537
L=6052340913597920775225260228174851431103096879347420921089
H=6182504721181719864649965336131991909024182184542026695705
ARCHIVES={
 '2815':('D13_fixed_U_qp3_j10_s17_sign17_raw.zip','ea8df6a1fcd45cc920f10ed9d5859a35789f5e2eac66c6268c34b0c69c8912f1'),
 '2818':('D13_fixed_U_qp3_j10_s1_first_raw.zip','507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27'),
 '2823':('D13_fixed_U_qp3_j10_s1_next_raw.zip','2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e'),
}
FORMATS={'2815':((17,17),((0,1232),(1232,2469)),(0,1231,1232,2468)),
 '2818':((1,1),((0,480),(480,960)),(0,137,479,480,719,959)),
 '2823':((1,1),((960,2400),(2400,3840)),(960,2399,2400,3839))}
SAMPLE='08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850'
PRIOR1=OLD/'2811/evidence/fold/result.json'
RANK=OLD/'2785/exact.json'
PLANS={}


def sha(b):
    return sha256(b).hexdigest()


def canon(obj):
    return (dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()


def decode(raw):
    data=loads(raw)
    assert raw==canon(data)
    return data


def intervals(nums):
    result=[]
    for _,seq in groupby(enumerate(nums),key=lambda z:z[1]-z[0]):
        group=[i for _,i in seq]
        result.append([group[0],group[-1]+1])
    return result


def bounds(row,i,j=None):
    if j is None: j=i+1
    n0,step,n=row['native']
    width=row['clip_width']
    ix=[i*width,min(j*width,n)-1]
    uv=[n0+step*x for x in ix]
    ev=[F*row['key'][0]*u for u in uv]
    assert 0<=ix[0]<=ix[1]<n and L<=ev[0]<=ev[1]<=H and all(e%96==row['key'][1] for e in ev)
    return ix,uv,ev


def native_cover(rows):
    path=OLD/'2757'
    code=(path/'verify_qp3_j12_full.py').read_text()
    imports=code[code.index('from itertools'):code.index('begin=perf_counter()')]
    data=code[code.index('def pinned('):code.index('def parts(')]
    hook='\ncheck_signed_controls()\n'
    assert data.count(hook)==1
    namespace={'args':SimpleNamespace(inputs=path/'inputs')}
    with redirect_stdout(StringIO()), patch("sys.argv", ["read-native-constants", "/dev/null", "/dev/null"]):
        exec(compile(imports+data.replace(hook,'\n'),str(path/'verify_qp3_j12_full.py'),'exec'),namespace)
    assert (namespace['F'],namespace['EL'],namespace['EU'])==(F,L,H)
    g,N,H0,sigma,A=(namespace[k] for k in ('g','N','H','sigma','A'))
    orders=namespace['orders']
    floors=namespace['minprime']
    source=[((k,),orders[k],floors[k]) for k in sorted(orders)]
    source += [((i,j),gcd(orders[i],orders[j]),floors[i]*floors[j])
               for i in sorted(orders) for j in sorted(orders) if j>=i]
    assert len(source)==27 and sorted(orders)==[29,30,31,32,33,35]
    stocks=dict(decode((SRC/'2815/evidence/fold/stocks.json').read_bytes()))
    assert {i:int(x,16) for i,x in stocks.items()}==namespace['mods']
    for key in ((17,17),(1,1)):
        row=rows[key]
        s,sign=key
        E=F*s
        a,b,n=row['native']
        assert (a,b,n)==next(tuple(t[1:]) for t in namespace['limbs'](10,E) if t[0]==sign)
        assert all(floor<row['physical'][0] and b*323%order==0 for _,order,floor in source)
        def square_at(p,u):
            assert u%p
            squares={x*x%p for x in range(p)}
            if p==17 and E%17==0:
                mod=17**3
                assert E%289 and N%17==0
                t=(g*(N//17)*pow((E//17)*u,-1,mod)-13*H0*E*u)%mod
                x,y=(sigma-t*t)%mod,(sigma+52*A-t*t)%mod
                assert y%289==0
                return x%17 in squares and y//289 in squares
            t=(g*N*pow(E*u,-1,p)-13*H0*E*u)%p
            return (sigma-t*t)%p in squares and (sigma+52*A-t*t)%p in squares
        edges=set()
        for i in range(323):
            u=a+b*i
            if all(u%p and square_at(p,u) for p in (17,19)):
                edges.update(edge for edge,order,_ in source if (u-1)%order==0)
        assert sorted(map(list,edges))==row['cover']['edges'] and all(31 in e for e in edges)
    print('PASS 27 literal original support routes reconstruct exact block-31 edges for both signs')


def stock_and_shape(z,row,plan,role):
    key,spans,pack=FORMATS[role]
    n0,step,n=row['native']
    factor=F*key[0]
    lo,hi=(L+factor-1)//factor,H//factor
    assert row['physical']==[lo,hi]
    assert step==32*3**21 and n0-step<lo<=n0<=n0+step*(n-1)<=hi<n0+step*n
    assert (n+row['clip_width']-1)//row['clip_width']==row['clips']
    assert row['cover']['native_mod9']==n0%9 and row['cover']['blocks']==[31]
    edges=row['cover']['edges']
    assert all(31 in e for e in edges)
    if key==(17,17): assert [31] in edges
    else: assert edges==[[30,31],[31,33]]
    assert plan['rank_sha256']==sha(RANK.read_bytes())
    assert plan['phase']==10 and plan['whole_windows']==[row] and not plan['reference_only']
    assert plan['native_engines']==['scan_only_six','standard_eight']
    assert plan['clip_ranges']==[list(v) for v in spans] and tuple(plan['packed_reference_clips'])==pack
    assert plan['sampled_harness_sha256']==sha(z.read('sampled_harness.zip'))==SAMPLE
    assert plan['stock_blocks']==loads((OLD/'2764/exact.json').read_bytes())['residual_blocks']
    b=z.read('evidence/worker-0/stocks.json')
    assert b==z.read('evidence/worker-1/stocks.json')==(SRC/'2815/evidence/fold/stocks.json').read_bytes()
    stock=dict(decode(b))
    full=prod(int(h,16) for h in stock.values())
    assert full.bit_length()==35505 and list(stock)==[29,30,31,32,33,35]
    for k,order,width,digest in plan['stock_blocks']:
        value=int(stock[k],16)
        assert (value.bit_length(),sha(stock[k].encode()),gcd(value,full//value),pow(3,order,value))==(width,digest,1,1)
        for p in range(2,order+1):
            if order%p==0 and all(p%d for d in range(2,isqrt(p)+1)):
                assert gcd(pow(3,order//p,value)-1,value)==1
    mod=int(stock[31],16)
    assert mod.bit_length()==row['cover']['modulus_bits']==3635
    if key==(1,1):
        alt=int(stock[30],16)*int(stock[33],16)
        assert alt>mod
    return mod


def validate(raw,i,row,ctx,packed,mod,prior_samples):
    box=decode(raw)
    r=box['receipt']
    assert set(box)=={'receipt','sha256'} and box['sha256']==sha(canon(r))
    assert [r[k] for k in ('key','role','clip','plan_sha256','cover','modulus_bits')]==[
        row['key'],'whole',i,ctx,[31],3635]
    assert tuple(r[k] for k in ('index','u','e'))==bounds(row,i)
    sh0,sh1=r['stream_hashes']
    assert sh0==sh1 and len(bytes.fromhex(sh0))==len(bytes.fromhex(r['physical_u_tag_sha256']))==32
    atom=r['atoms']
    assert r['atom_hashes']==[sha(canon(atom))]*2
    allowed={v[0] for v in row['masks']}
    assert [v[0] for v in atom]==sorted(set(v[0] for v in atom)) and all(v[0] in allowed for v in atom)
    terms={}
    for tag,num,h in atom:
        value=int(h,16)
        assert num>0 and 0<=value<mod and h==f'{value:x}'
        terms[tag]=(num,value)
    count=sum(t[0] for t in terms.values())
    p=prod(t[1] for t in terms.values())%mod
    assert [r[k] for k in ('terminal','terminal_bytes','product','gcd')]==[count,9*count,f'{p:x}',f'{gcd(p,mod):x}']
    a,b,c,d=r['visits']
    x,y,z,w=r['eight_work']
    assert 0<=count<=c<=b<=a<=1<<32 and d>=0 and x>=0 and y==z and w==0
    detail=dict(stream_sha256=sh0,atom_sha256=sha(canon(atom)),prime_words=d,terminal=count)
    assert r['packed_reference']==(detail if packed else None)
    if i in prior_samples:
        item=prior_samples[i]
        assert all(r[k]==item[k] for k in ('index','u','e','atoms','physical_u_tag_sha256','terminal','product'))
        assert sh0==item['stream_sha256']
    return r,terms,p,[i,sha(raw),sh0]


def archive(role,path,rows):
    assert sha(path.read_bytes())==ARCHIVES[role][1],role
    key,spans,packed=FORMATS[role]
    row=rows[key]
    parsed={}
    manifest={}
    with ZipFile(path) as z:
        names=z.namelist()
        assert len(names)==len(set(names))
        manifest={name.removeprefix('./'):h for h,name in map(str.split,z.read('SHA256SUMS').decode().splitlines())}
        assert set(names)-{'SHA256SUMS'}==manifest.keys()
        def raw(name):
            b=z.read(name)
            assert sha(b)==manifest[name],name
            return b
        referenced={
          '2815':('compact.json','evidence/plan.json','evidence/fold/result.json','evidence/omission1232/result.json','evidence/omission1232/compact.json'),
          '2818':('compact.json','evidence/plan.json','evidence/fold/result.json','evidence/preflight.json','evidence/omission480/result.json'),
          '2823':('range_certificate.json','evidence/plan.json','evidence/omission2400.json')}
        for name in referenced[role]:
            assert raw(name)==(SRC/role/name).read_bytes()
        assert raw('rank.json')==RANK.read_bytes()
        plan=decode(raw('evidence/plan.json'))
        pin=manifest['evidence/plan.json']
        PLANS[role]=(plan,pin)
        modulus=stock_and_shape(z,row,plan,role)
        sroot=(OLD/'2808/evidence/exact.json').read_bytes()
        with ZipFile(BytesIO(raw('sampled_harness.zip'))) as sample:
            assert sample.read('evidence/exact.json')==sroot
        samples={}
        if role=='2815':
            assert raw('prior_sign1.json')==PRIOR1.read_bytes()
            assert plan['prior_sign1_sha256']==sha(PRIOR1.read_bytes())
            assert plan['sampled_exact_sha256']==sha(sroot)
            samples={r['clip']:r for r in decode(sroot)['samples'] if r['key']==list(key)}
            assert len(samples)==11
        elif role=='2818':
            assert raw('prior_sign1.json')==PRIOR1.read_bytes()
            assert raw('prior_sign17.json')==(SRC/'2815/evidence/fold/result.json').read_bytes()
        else:
            assert plan['predecessor_sha256']==ARCHIVES['2818'][1]
            assert plan['predecessor_certificate_sha256']==sha((SRC/'2818/compact.json').read_bytes())
            assert plan['prior_sign1_sha256']==sha(PRIOR1.read_bytes())
            assert plan['prior_sign17_sha256']==sha((SRC/'2815/evidence/fold/result.json').read_bytes())
        used={}
        for lane,(left,right) in enumerate(spans):
            for i in range(left,right):
                name=f'evidence/worker-{lane}/whole-{key[0]}-{key[1]}-{i:05d}.json'
                b=raw(name)
                used[name]=[len(b),manifest[name]]
                parsed[i]=validate(b,i,row,pin,i in packed,modulus,samples)
        assert used.keys()=={n for n in names if '/whole-' in n}
        for n in manifest.keys()-used.keys():
            raw(n)
    return row,modulus,parsed,dict(archive=ARCHIVES[role][0],sha256=ARCHIVES[role][1],files=used),samples


def add(entries,m):
    v=1
    counts=Counter()
    by_tag=defaultdict(lambda:1)
    visits=[0]*4
    commitments=[]
    for r,terms,p,commit in entries:
        v=v*p%m
        for tag,(n,z) in terms.items():
            counts[tag]+=n
            by_tag[tag]=by_tag[tag]*z%m
        visits=[a+b for a,b in zip(visits,r['visits'],strict=True)]
        commitments.append(commit)
    assert v==prod(by_tag.values())%m
    masks=[[tag,counts[tag],f'{by_tag[tag]:x}'] for tag in sorted(counts)]
    return v,visits,masks,commitments


def seams(entries,row):
    step=row['native'][1]
    a=F*row['key'][0]
    for left,right in zip(sorted(entries),sorted(entries)[1:]):
        if right!=left+1: continue
        x=entries[left][0]; y=entries[right][0]
        assert all(x[k][1]+d==y[k][0] for k,d in (('index',1),('u',step),('e',a*step)))


def interval(row,parsed,range_,packed,m,omit=None,*,style,samples=()):
    left,right=range_
    indices=[i for i in range(left,right) if i in parsed and i!=omit]
    missing=sorted(set(range(left,right))-set(indices))
    p,work,masks,commit=add([parsed[i] for i in indices],m)
    index,_,e=bounds(row,left,right)
    common=dict(assigned_clips=[left,right],verified_clips=len(indices),
        missing_ranges=intervals(missing),terminal=sum(n for _,n,_ in masks),
        interval_gcd=None if missing else f'{gcd(p,m):x}',
        packed_reference_clips=[i for i in indices if i in packed],commitment_sha256=sha(canon(commit)))
    if style=='whole':
        common.update(assigned_index_bounds=index,assigned_e_bounds=e,completed_ranges=intervals(indices),
          cover=[31],covered_mask_counts=[p[:2] for p in masks],product=f'{p:x}',
          matching_prior_sample_clips=[i for i in indices if i in samples])
    else:
        common.update(sealed_ranges=intervals(indices),visits=work,per_mask_products=masks,
          covered_product=f'{p:x}',e_bounds=e)
    return common


def whole(doc):
    row,m,parsed,_,samples=doc
    _,ranges,packed=FORMATS['2815']
    seams(parsed,row)
    lo,hi=tuple(part for part in ranges)
    assert (lo[0],lo[1],hi[0],hi[1])==(0,1232,1232,2469)
    _,ctx=PLANS['2815']
    for omit in (None,1232):
        present=[i for i in sorted(parsed) if i!=omit]
        p,visits,masks,commit=add([parsed[i] for i in present],m)
        missing=sorted(set(range(row['clips']))-set(present))
        v=gcd(p,m)
        parts=[interval(row,parsed,r,packed,m,omit,style='whole',samples=samples) for r in ranges]
        assert p==prod(int(part['product'],16) for part in parts)%m
        count=sum(n for _,n,_ in masks)
        status='open' if missing else 'excluded' if v==1 else 'nonunit_requires_localization'
        summary=dict(key=row['key'],clips=len(present),expected_clips=row['clips'],missing=missing,
            status=status,gcd=None if missing else f'{v:x}')
        if not missing:
            assert visits==row['visits'] and [d[:2] for d in masks]==[[x[0],x[-1]] for x in row['masks']]
            assert count==row['terminal']==473174391
            assert [r['terminal'] for r in parts]==[236193071,236981320]
            summary.update(product=f'{p:x}',terminal=count,visits=visits,atom_counts=[x[:2] for x in masks],
                 cover=[31],modulus_bits=3635,e_bounds=bounds(row,0,row['clips'])[-1],
                 clip_commitment_sha256=sha(canon(commit)))
        result=canon(dict(phase=10,plan_sha256=ctx,reference_only=[],whole_windows=[summary],whole_excluded=int(status=='excluded')))
        compact=canon(dict(phase=10,key=row['key'],plan_sha256=ctx,whole_fold_sha256=sha(result),
          status=status,whole_gcd=summary['gcd'],declared_clips=row['clips'],verified_clips=len(present),
          missing_ranges=intervals(missing),verified_terminal=count,clip_commitment_sha256=sha(canon(commit)),
          intervals=parts,packed_reference_clips=[i for i in present if i in packed],sample_archive_sha256=SAMPLE,
          prior_sign1_sha256=sha(PRIOR1.read_bytes()),untouched_keys=[[1,1],[1,17]]))
        cert=SRC/'2815'/'evidence'/('fold' if omit is None else 'omission1232')
        assert result==(cert/'result.json').read_bytes()
        assert compact==((SRC/'2815' if omit is None else cert)/'compact.json').read_bytes()
        print('PASS #2815',len(present),count,status,summary['gcd'],'missing',intervals(missing),sha(result),sha(compact))
    print('PASS #2815 exact quotient denominator',F*17,'bounds',bounds(row,0,2469),'positions',row['native'][2])


def continuation(first,new):
    row,m,earlier,_,_=first
    likewise,mod,added,_,_=new
    assert likewise==row and mod==m and not earlier.keys()&added.keys()
    parsed={**earlier,**added}
    assert sorted(parsed)==list(range(3840))
    seams(parsed,row)
    p0,_,masks0,_=add([earlier[i] for i in sorted(earlier)],m)
    old=decode((SRC/'2818/compact.json').read_bytes())
    assert old['covered_product']==f'{p0:x}' and old['verified_terminal']==sum(c for _,c,_ in masks0)==167871523
    assert old['whole_gcd'] is None and old['whole_missing_ranges']==[[960,16001]]
    for omit in (None,2400):
        indices=[i for i in sorted(parsed) if i!=omit]
        p,_,masks,_=add([parsed[i] for i in indices],m)
        missing=intervals(sorted(set(range(row['clips']))-set(indices)))
        parts=[interval(row,added,r,FORMATS['2823'][2],m,omit,style='range') for r in FORMATS['2823'][1]]
        for part in parts:
            assert part['interval_gcd'] in ('1',None)
        assert p==(p0*prod(int(part['covered_product'],16) for part in parts))%m
        n=sum(v[1] for v in masks)
        ctx,ctx_hash=PLANS['2823']
        output=canon(dict(key=[1,1],phase=10,plan_sha256=ctx_hash,
          predecessor_sha256=ctx['predecessor_sha256'],predecessor_certificate_sha256=ctx['predecessor_certificate_sha256'],
          cover=row['cover'],sealed_ranges=intervals(indices),whole_missing_ranges=missing,
          whole_status='open',whole_gcd=None,whole_clips=row['clips'],verified_clips=len(indices),
          verified_terminal=n,covered_product=f'{p:x}',covered_product_gcd=f'{gcd(p,m):x}',per_mask_products=masks,
          next_block_status='complete' if omit is None else 'open',next_ranges=parts,
          next_verified_clips=len(indices)-960,next_verified_terminal=n-167871523,
          untouched_key=[1,17],omitted_control_clip=omit))
        name='range_certificate.json' if omit is None else 'evidence/omission2400.json'
        assert output==(SRC/'2823'/name).read_bytes()
        expected=[[3840,16001]] if omit is None else [[2400,2401],[3840,16001]]
        assert row['clips']==16001 and missing==expected
        print('PASS #2823',len(indices),n,'covered gcd',gcd(p,m),'whole gcd null','missing',missing,sha(output))
    print('PASS #2823 exact quotient denominator',F,'covered bounds',bounds(row,0,3840),
          'whole bounds',bounds(row,0,16001),'positions',row['native'][2])


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('archive_directory',type=Path)
    p.add_argument('--show-manifest',action='store_true')
    a=p.parse_args()
    assert __debug__
    r=decode(RANK.read_bytes())
    rows={tuple(w['key']):w for w in r['windows']}
    assert len(rows)==74 and sum(1 for w in rows.values() if w['terminal']==0)==5
    native_cover(rows)
    read={k:archive(k,a.archive_directory/v[0],rows) for k,v in ARCHIVES.items()}
    assert len({v[1] for v in read.values()})==1
    whole(read['2815'])
    continuation(read['2818'],read['2823'])
    pins={k:v[3] for k,v in read.items()}
    if a.show_manifest: print(dumps(pins,sort_keys=True,indent=2))
    else: assert pins==loads((ROOT/'indices/external-receipts.json').read_bytes())


if __name__=='__main__':
    main()

