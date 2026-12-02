"""Offline arithmetic audit of Wave 355. No native binaries are invoked."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, groupby, product
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from struct import iter_unpack
from types import SimpleNamespace
from zipfile import ZipFile
from contextlib import redirect_stdout
from io import StringIO

HERE = Path(__file__).resolve().parent
SRC = HERE / 'sources'
SAMPLE = 'd71eb58d99e7a2869b49f6107cd48e953cf60ffdd228f9b323fa30869e67f2e8'
WHOLE = '89905cbb9e05eb2af90c747aaca2a70f5358e8598626001aabb80d8e8b05fb32'
SAMPLE_COMPACT = '08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850'
RANK = '0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52'
PLAN = '21dae81f4c84f40b68145a42c6dfe5baeab0f2618362849fde15aeee0bda080b'
F = 44207255603145529268429377537
LOW = 6052340913597920775225260228174851431103096879347420921089
HIGH = 6182504721181719864649965336131991909024182184542026695705
CLIPS = (0, 1, 137, 617, 987, 1234, 1679, 1852, 2311, 2467, 2468)
PACKED = (0, 1231, 1232, 2468)
RANGES = ((0, 1232), (1232, 2469))
KEY = (17, 1)
SIGNED = (KEY, (17, 17))
LANE = 323323


def sha(raw):
    return sha256(raw).hexdigest()


def encode(value):
    return (dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode()


def canon(raw):
    data = loads(raw)
    assert raw == encode(data)
    return data


def read(rel):
    return (SRC / rel).read_bytes()


def rows(values):
    values = list(values)
    table = {tuple(r['key']): r for r in values}
    assert len(table) == len(values)
    return table


def endpoints(row, i, stop=None):
    u0, step, size = row['native']
    width = row['clip_width']
    stop = i + 1 if stop is None else stop
    index = [i*width, min(stop*width, size)-1]
    u = [u0+step*x for x in index]
    e = [F*row['key'][0]*x for x in u]
    assert 0 <= index[0] <= index[1] < size
    assert LOW <= e[0] <= e[1] <= HIGH
    assert all(x % 96 == row['key'][1] for x in e)
    return index, u, e


def models(table):
    """Read native constants without invoking the pinned ranker or emitter."""
    path = SRC / '2757'
    code = (path / 'verify_qp3_j12_full.py').read_text()
    imports = code[code.index('from itertools'):code.index('begin=perf_counter()')]
    data = code[code.index('def pinned('):code.index('def parts(')]
    assert data.count('\ncheck_signed_controls()\n')==1
    data=data.replace('\ncheck_signed_controls()\n','\n')
    namespace = {'args': SimpleNamespace(inputs=path/'inputs')}
    with redirect_stdout(StringIO()):
        exec(compile(imports+data, str(path/'verify_qp3_j12_full.py'), 'exec'), namespace)
    assert (namespace['EL'], namespace['EU'], namespace['F']) == (LOW, HIGH, F)
    g,N,H,A,sigma = (namespace[k] for k in ('g','N','H','A','sigma'))
    orders, mods = namespace['orders'], namespace['mods']
    floor = namespace['minprime']
    source = tuple(((i,), order, floor[i]) for i,order in orders.items())
    source += tuple(((i,j), gcd(orders[i],orders[j]), floor[i]*floor[j])
                    for i,j in product(orders, repeat=2) if i<=j)
    selectors = [(k,orders[k],floor[k]) for k in (29,30,31)]
    selectors += [((i,j),gcd(orders[i],orders[j]),floor[i]*floor[j])
                  for i,j in combinations((29,30,31),2)]
    for _,M,L in source:
        assert any(M % m == 0 and L >= l for _,m,l in selectors)
    assert len(source)==27 and len(selectors)==6 and LANE==17*19*7*11*13

    answer = {}
    for key in SIGNED:
        row = table[key]
        signed,sign = key
        denominator = F*signed
        lo,hi = ((LOW+denominator-1)//denominator, HIGH//denominator)
        a,b,size = row['native']
        assert a == next(limb[1] for limb in namespace['limbs'](10,denominator) if limb[0] == sign)
        assert (lo,hi) == tuple(row['physical']) and b == 32*3**21
        assert a-b < lo <= a <= a+b*(size-1) <= hi < a+b*size
        assert row['clip_width']==209640693262 and size==517429804303190
        assert (size+row['clip_width']-1)//row['clip_width']==row['clips']==2469
        assert size-(row['clips']-1)*row['clip_width']==36573332574

        all_primes = (7,11,13,17,19,23,31,37,41,47,61,79,89)
        unit_by_p = {}
        for p in all_primes:
            squares = {j*j % p for j in range(p)}
            unit_by_p[p] = set()
            for u in range(1,p):
                if p == 17:
                    mod = 17**3
                    assert denominator%17==0 and denominator%289!=0 and N%17==0
                    t = (g*(N//17)*pow((denominator//17)*u,-1,mod)-13*H*denominator*u) % mod
                    q0,q1 = (sigma-t*t)%mod,(sigma+52*A-t*t)%mod
                    assert q1%289==0
                    values = (q0%17, q1//289)
                else:
                    t = (g*N*pow(denominator*u,-1,p)-13*H*denominator*u)%p
                    values = ((sigma-t*t)%p,(sigma+52*A-t*t)%p)
                if all(v in squares for v in values) and (p!=41 or all(values)):
                    unit_by_p[p].add(u)
        tags = {}
        edges = set()
        for r in range(323):
            u = a+b*r
            if not all(u%p in unit_by_p[p] for p in (17,19)):
                continue
            assert all(height<lo and (b*323)%m==0 for _,m,height in source)
            live = [edge for edge,m,_ in source if u%m==1]
            if not live:
                continue
            tag = sum(1<<i for i,(_,m,_) in enumerate(selectors) if u%m==1)
            assert tag
            tags[r] = tag
            edges.update(live)
        assert sorted(map(list,edges))==row['cover']['edges'] and (31,) in edges
        assert all(31 in edge for edge in edges)
        answer[key] = (tags,unit_by_p)
    return answer, mods


def quartic():
    labels = [(28,2),(28,3),(2,1),(8,4),(10,2)]
    patterns = Counter()
    for slots in product(labels,repeat=4):
        sig = tuple(sorted(Counter(x for x,_ in slots).values(), reverse=True))
        patterns[sig] += prod(w for _,w in slots)
    values = [patterns[p] for p in [(4,),(3,1),(2,2),(2,1,1),(1,1,1,1)]]
    assert values == [898,5912,3654,9312,960] and sum(values)==12**4
    weighted = Counter()
    for label,w in labels: weighted[label]+=w
    assert 12*weighted[28]**2*weighted[2]*weighted[8]==1200
    assert 12*weighted[8]**2*weighted[2]*weighted[28]==960
    assert 6*sum(weighted[a]**2*weighted[b]**2 for a,b in product(weighted, repeat=2) if a!=b)==7308
    # Independent native labelled fixture on both integer cuts, including duplicate shift 28.
    # Power labels for 0<=a<4, 0<=b<3.
    shifts = [3**i+5**j for i in range(4) for j in range(3)]
    def r2(n):
        if n < 0: return 0
        t = isqrt(n)
        return sum(i*i+j*j==n for i,j in product(range(-t,t+1),repeat=2))
    windows = []
    for l,r in ((0,26),(26,53)):
        count = Counter()
        for n in range(l+1,r+1):
            data = [(s,r2(n-s)) for s in shifts if n>=s and r2(n-s)]
            for item in product(data,repeat=4):
                sig=tuple(sorted(Counter(s for s,_ in item).values(), reverse=True))
                count[sig]+=prod(w for _,w in item)
        windows.append([count[p] for p in [(4,),(3,1),(2,2),(2,1,1),(1,1,1,1)]])
    assert windows==[[108295,648448,427392,1150272,142848],[1105683,7688256,4727616,21614208,6753792]]
    assert shifts.count(28)==2 and r2(0)==1
    print('PASS #2810 independent ordered occurrence enumeration',values,'repeat 1200 / 960; pair control 7308')
    print('PASS #2810 auxiliary native 12-label cuts',windows)


def bind(z, key, src):
    assert z.read(key)==read(src), key


def audit_sample(path, table, gate_by_key, stock):
    assert sha(path.read_bytes())==SAMPLE
    ext = {}
    with ZipFile(path) as z:
        manifest = {p:h for h,p in map(str.split,z.read('SHA256SUMS').decode().splitlines())}
        assert len(z.namelist())==len(set(z.namelist()))
        assert set(z.namelist())-{'SHA256SUMS'}==set(manifest)
        assert all(sha(z.read(p))==h for p,h in manifest.items())
        for p in ('plan','exact','metrics','projection'):
            bind(z,f'evidence/{p}.json',f'2808/evidence/{p}.json')
        bind(z,'rank.json','2785/exact.json')
        exact=canon(z.read('evidence/exact.json'))
        plan=canon(z.read('evidence/plan.json'))
        assert exact['plan_sha256']==sha(z.read('evidence/plan.json'))
        assert exact['status']=='sample_only' and exact['whole_gcd'] is None
        assert {k:int(v,16) for k,v in exact['stock']}==stock
        assert plan['rows']==[table[k] for k in SIGNED]
        assert plan['samples']==list(CLIPS)
        assert [(tuple(r['key']),r['clip']) for r in exact['samples']]==list(product(SIGNED,CLIPS))
        totals = Counter()
        modulus = stock[31]
        for r in exact['samples']:
            key=tuple(r['key'])
            i=r['clip']
            row=table[key]
            idx,u,e=endpoints(row,i)
            assert (r['index'],r['u'],r['e'])==(idx,u,e) and r['cover']==[31]
            name=f'evidence/streams/17-{key[1]}-{i:04d}.bin'
            raw=z.read(name)
            assert sha(raw)==r['stream_sha256'] and len(raw)==9*r['terminal']
            ext[name]=[len(raw),sha(raw)]
            tags, gates=gate_by_key[key]
            a,b,_=row['native']
            gate=tuple((p,tuple(j in allowed for j in range(p))) for p,allowed in gates.items())
            x_to_tag=tuple(tags.get(i) for i in range(323))
            last={}
            number=Counter()
            mp=defaultdict(lambda:1)
            digest=sha256()
            for x,t in iter_unpack('<QB',raw):
                lane=x%LANE
                assert idx[0]<=x<=idx[1] and x>last.get(lane,-1) and t==x_to_tag[x%323]
                last[lane]=x
                physical=a+b*x
                assert all(allowed[physical%p] for p,allowed in gate)
                digest.update(physical.to_bytes(16,'little')+bytes([t]))
                number[t]+=1
                mp[t]=mp[t]*physical%modulus
            assert digest.hexdigest()==r['physical_u_tag_sha256']
            assert [[k,number[k],f'{mp[k]:x}'] for k in sorted(number)]==r['atoms']
            p=prod(mp.values())%modulus
            assert (sum(number.values()), f'{p:x}', f'{gcd(p,modulus):x}')==(r['terminal'],r['product'],r['sample_gcd'])
            totals[key[1]]+=r['terminal']
        assert totals=={1:1948753,17:1950131}
        assert set(ext)=={p for p in manifest if p.endswith('.bin')}
        print('PASS #2808 22 signed receipts / 3898884 addresses, 13 local reads, tags, physical hashes and modular atoms')
    return ext


def runs(ids):
    result=[]
    for _,group in groupby(enumerate(ids),key=lambda v:v[1]-v[0]):
        end=[x for _,x in group]
        result.append([end[0],end[-1]+1])
    return result


def parse_whole(raw,i,row,modulus,samples):
    box=canon(raw)
    r=box['receipt']
    assert box['sha256']==sha(encode(r))
    assert (r['key'],r['role'],r['clip'],r['plan_sha256'])==([17,1],'whole',i,PLAN)
    assert (r['index'],r['u'],r['e'])==endpoints(row,i)
    assert r['cover']==[31] and r['modulus_bits']==3635
    stream,other=r['stream_hashes']
    assert stream==other and len(bytes.fromhex(stream))==32
    assert len(bytes.fromhex(r['physical_u_tag_sha256']))==32
    atoms=r['atoms']
    assert sha(encode(atoms))==r['atom_hashes'][0]==r['atom_hashes'][1]
    tags=[t for t,_,_ in atoms]
    assert tags==sorted(set(tags)) and all(t in (16,32,52) for t in tags)
    counts={}
    values={}
    for t,n,h in atoms:
        x=int(h,16)
        assert n>0 and 0<=x<modulus and h==f'{x:x}'
        counts[t]=n
        values[t]=x
    p=prod(values.values())%modulus
    total=sum(counts.values())
    assert [r['terminal'],r['terminal_bytes'],r['product'],r['gcd']]==[total,9*total,f'{p:x}',f'{gcd(p,modulus):x}']
    assert len(r['visits'])==4 and all(x>=0 for x in r['visits'])
    work=r['eight_work']
    assert len(work)==4 and work[1]==work[2] and work[3]==0
    if i in PACKED:
        assert r['packed_reference']==dict(stream_sha256=stream,atom_sha256=r['atom_hashes'][0],
              prime_words=r['visits'][3],terminal=total)
    else:
        assert r['packed_reference'] is None
    known=samples.get(i)
    if known is not None:
        for name in ('physical_u_tag_sha256','atoms','index','u','e','terminal','product'):
            assert r[name]==known[name], (i,name)
        assert known['stream_sha256']==stream
    return r,counts,values,p,[i,sha(raw),stream]


def fold(parsed,row,modulus,samples,omit=None):
    intervals=[]
    total_counts=Counter()
    total_visits=Counter()
    commitments=[]
    whole_product=1
    for left,right in RANGES:
        subset={i:parsed[i] for i in range(left,right) if i in parsed and i!=omit}
        present=sorted(subset)
        absent=sorted(set(range(left,right))-subset.keys())
        counts=Counter()
        mask_products=defaultdict(lambda:1)
        group_product=1
        group_commit=[]
        for i in present:
            r,c,v,p,commit=subset[i]
            counts.update(c)
            total_visits.update(dict(enumerate(r['visits'])))
            for k,value in v.items(): mask_products[k]=mask_products[k]*value%modulus
            group_product=group_product*p%modulus
            group_commit.append(commit)
        assert group_product==prod(mask_products.values())%modulus
        total_counts.update(counts)
        whole_product=whole_product*group_product%modulus
        commitments+=group_commit
        idx,_,end=endpoints(row,left,right)
        intervals.append(dict(assigned_clips=[left,right],verified_clips=len(present),
            completed_ranges=runs(present),missing_ranges=runs(absent),assigned_index_bounds=idx,
            assigned_e_bounds=end,terminal=sum(counts.values()),covered_mask_counts=sorted(counts.items()),
            cover=[31],product=f'{group_product:x}',interval_gcd=None if absent else f'{gcd(group_product,modulus):x}',
            packed_reference_clips=[i for i in present if i in PACKED],
            matching_prior_sample_clips=[i for i in present if i in samples],
            commitment_sha256=sha(encode(group_commit))))
    present=[c[0] for c in commitments]
    missing=sorted(set(range(row['clips']))-set(present))
    whole_gcd=None if missing else f'{gcd(whole_product,modulus):x}'
    status='open' if missing else 'excluded' if whole_gcd=='1' else 'nonunit_requires_localization'
    summary=dict(key=list(KEY),clips=len(present),expected_clips=row['clips'],missing=missing,status=status,gcd=whole_gcd)
    digest=sha(encode(commitments))
    if not missing:
        visits=[total_visits[i] for i in range(4)]
        assert visits==row['visits']
        assert total_counts==Counter({mask:count for mask,*_,count in row['masks']})
        assert sum(total_counts.values())==row['terminal']==473179263
        summary.update(product=f'{whole_product:x}',terminal=sum(total_counts.values()),visits=visits,
             atom_counts=sorted(total_counts.items()),cover=[31],modulus_bits=3635,
             e_bounds=[intervals[0]['assigned_e_bounds'][0],intervals[1]['assigned_e_bounds'][-1]],
             clip_commitment_sha256=digest)
    result=encode(dict(phase=10,plan_sha256=PLAN,reference_only=[],whole_windows=[summary],
                        whole_excluded=int(status=='excluded')))
    compact=encode(dict(phase=10,key=list(KEY),plan_sha256=PLAN,whole_fold_sha256=sha(result),status=status,
        whole_gcd=whole_gcd,declared_clips=2469,verified_clips=len(present),missing_ranges=runs(missing),
        verified_terminal=sum(total_counts.values()),clip_commitment_sha256=digest,intervals=intervals,
        packed_reference_clips=[i for i in present if i in PACKED],sample_archive_sha256=SAMPLE_COMPACT,
        untouched_keys=[[17,17],[1,1],[1,17]]))
    return result,compact


def raw_fold(path,row,rank,stock):
    assert sha(path.read_bytes())==WHOLE
    plan_raw=read('2811/evidence/plan.json')
    assert sha(plan_raw)==PLAN
    plan=canon(plan_raw)
    assert plan['whole_windows']==[row] and plan['phase']==10 and plan['clip_ranges']==list(map(list,RANGES))
    assert plan['native_engines']==['scan_only_six','standard_eight']
    assert plan['reference_only']==[] and plan['packed_reference_clips']==list(PACKED)
    assert plan['sampled_harness_sha256']==SAMPLE_COMPACT and plan['rank_sha256']==RANK
    assert plan['stock_blocks']==loads(read('2764/exact.json'))['residual_blocks']
    assert [plan[k] for k in ('anchors','literal_control')]==[rank[k] for k in ('anchors','literal_control')]
    samples={r['clip']:r for r in canon(read('2808/evidence/exact.json'))['samples'] if r['key']==list(KEY)}
    assert tuple(samples)==CLIPS
    entries={}
    parsed={}
    modulus=stock[31]
    with ZipFile(path) as z:
        bind(z,'rank.json','2785/exact.json')
        bind(z,'evidence/plan.json','2811/evidence/plan.json')
        bind(z,'compact.json','2811/compact.json')
        bind(z,'evidence/fold/result.json','2811/evidence/fold/result.json')
        bind(z,'evidence/omission1232/result.json','2811/evidence/omission1232/result.json')
        bind(z,'evidence/omission1232/compact.json','2811/evidence/omission1232/compact.json')
        assert sha(z.read('sampled_harness.zip'))==SAMPLE_COMPACT
        manifest={p:h for h,p in map(str.split,z.read('SHA256SUMS').decode().splitlines())}
        seen=z.namelist()
        assert len(seen)==len(set(seen)) and set(seen)-{'SHA256SUMS'}==set(manifest)
        for name in set(manifest)-{n for n in seen if '/whole-17-1-' in n}:
            assert sha(z.read(name))==manifest[name],name
        for w,(left,right) in enumerate(RANGES):
            prefix=f'evidence/worker-{w}/'
            assert z.read(prefix+'stocks.json')==read('2811/evidence/fold/stocks.json')
            for i in range(left,right):
                name=prefix+f'whole-17-1-{i:05}.json'
                raw=z.read(name)
                h=sha(raw)
                assert h==manifest[name]
                entries[name]=[len(raw),h]
                parsed[i]=parse_whole(raw,i,row,modulus,samples)
        assert set(entries)=={p for p in manifest if '/whole-17-1-' in p}
    step=row['native'][1]
    for i in range(1,len(parsed)):
        prev=parsed[i-1][0]; curr=parsed[i][0]
        assert all(curr[name][0]==prev[name][-1]+offset
                   for name,offset in (('index',1),('u',step),('e',F*17*step)))
    for omit,expected in ((None,'evidence/fold/'),(1232,'evidence/omission1232/')):
        result,compact=fold(parsed,row,modulus,samples,omit)
        assert result==read('2811/'+expected+'result.json')
        assert compact==read('2811/'+('compact.json' if omit is None else expected+'compact.json'))
        c=canon(compact)
        print('PASS #2811 fold', c['verified_clips'],c['verified_terminal'],c['whole_gcd'],c['missing_ranges'],sha(result))
    assert [canon(read('2811/compact.json'))['intervals'][i]['terminal'] for i in range(2)]==[236186563,236992700]
    index,u,e=endpoints(row,0,2469)
    assert index==[0,517429804303189] and (u[1]-u[0])//step+1==517429804303190
    assert (e[1]-e[0])//(F*17*step)+1==517429804303190
    print('PASS #2811 exact denominator',F*17,'index/u/e bounds',index,u,e,
          'index denominator',index[-1]+1,'affine span (u,E)',u[1]-u[0],e[1]-e[0])
    return entries


def ledger(rank):
    table=rows(rank['windows'])
    assert len(table)==74
    known=set()
    for path,count in (('2787/evidence/result.json',8),('2795/evidence/result.json',52),
                        ('2799/evidence/fold/result.json',3),('2804/evidence/fold/result.json',1),
                        ('2811/evidence/fold/result.json',1),('2815/evidence/fold/result.json',1)):
        data=canon(read(path))
        new=rows(data['whole_windows'])
        assert data['phase']==10 and data['whole_excluded']==count==len(new)
        assert not known & new.keys() and new.keys()<=table.keys()
        assert all(r['status']=='excluded' and r['gcd']=='1' and not r['missing'] and r['clips']==table[k]['clips']
                   and r['terminal']==table[k]['terminal'] for k,r in new.items())
        known.update(new)
    only=rows(r for r in rank['controls'] if r['complete']) if isinstance(rank['controls'],list) else None
    assert only is not None and list(only)==[(1326817,17)] and only[(1326817,17)]['gcd']=='1'
    assert not known & only.keys()
    known.update(only)
    empty={k for k,r in table.items() if r['terminal']==0}
    remaining=sorted(table.keys()-known-empty)
    assert len(known)==67 and len(empty)==5 and not known & empty and remaining==[(1,1),(1,17)]
    assert all(table[k]['clips']==16001 for k in remaining)
    first=canon(read('2818/compact.json'))
    assert first['block_range']==[0,960] and first['block_status']=='complete' and first['block_gcd']=='1'
    assert first['whole_gcd'] is None and first['whole_missing_ranges']==[[960,16001]]
    whole,=canon(read('2818/evidence/fold/result.json'))['whole_windows']
    assert whole['key']==[1,1] and whole['status']=='open' and whole['gcd'] is None
    print('PASS signed cover ledger 67 excluded / 5 empty / 2 open; #2818 only [0,960) of (1,1)')
    return {'excluded':len(known),'empty':sorted(empty),'open':remaining}


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('--sample',type=Path)
    p.add_argument('--whole',type=Path)
    p.add_argument('--print-pins',action='store_true')
    a=p.parse_args()
    assert __debug__
    rank_raw=read('2785/exact.json')
    assert sha(rank_raw)==RANK
    rank=canon(rank_raw)
    table=rows(rank['windows'])
    quartic()
    ledger(rank)
    if not (a.sample or a.whole):
        return
    source,stock=models(table)
    stock_hex=dict(canon(read('2811/evidence/fold/stocks.json')))
    assert stock=={i:int(h,16) for i,h in stock_hex.items()}
    full=prod(stock.values())
    assert full.bit_length()==35505 and stock[31].bit_length()==3635
    for i,order,bits,dig in loads(read('2764/exact.json'))['residual_blocks']:
        m=stock[i]
        assert sha(stock_hex[i].encode())==dig and m.bit_length()==bits and gcd(m,full//m)==1
        assert pow(3,order,m)==1
        for q in range(2,order+1):
            if order%q==0 and all(q%j for j in range(2,isqrt(q)+1)):
                assert gcd(pow(3,order//q,m)-1,m)==1
    print('PASS both signs exact finite denominators, bounds, 27-rule cover and stock orders')
    extern={}
    if a.sample: extern['2808']=dict(archive=a.sample.name,sha256=SAMPLE,files=audit_sample(a.sample,table,source,stock))
    if a.whole: extern['2811']=dict(archive=a.whole.name,sha256=WHOLE,files=raw_fold(a.whole,table[KEY],rank,stock))
    if a.print_pins:
        print(dumps(extern,sort_keys=True,indent=2))
    else:
        frozen=loads((HERE/'indices/external-receipts.json').read_bytes())
        assert all(v['sha256']==frozen[k]['sha256'] and v['files']==frozen[k]['files'] for k,v in extern.items())


if __name__=='__main__':
    main()

