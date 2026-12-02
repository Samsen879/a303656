"""Portable exact receipt checks and independent original-equation controls."""
from ast import literal_eval
from collections import Counter
from hashlib import sha1, sha256
from itertools import product
from math import isqrt
from pathlib import Path
import base64
import json
import re
import runpy
import subprocess
import sys
import zlib

HERE = Path(__file__).resolve().parent
H81 = HERE / 'sources/1070'
K51 = HERE / 'sources/1074'


def require(test, label):
    if not test:
        raise ValueError(label)


def digest(data):
    return sha256((json.dumps(data, separators=(',', ':'))+'\n').encode()).hexdigest()


def report(label, data):
    print(label, json.dumps(data, sort_keys=True))


def residues():
    N = 3**540+5**270+7986363-3**113-5**200
    n, remainder = divmod(N,441)
    C, remainder_C = divmod(n,39929)
    require(remainder == remainder_C == 0 and C.bit_length() == 832, 'original N normalization')
    roots = [i for i in range(5) if (i*i-n)%5 == 0]
    m = 5
    for _ in range(1,162):
        roots = [r+i*m for r in roots for i in range(5) if ((r+i*m)**2-n)%(5*m)==0]
        require(len(roots)==2, 'both unit roots at every power of 5')
        m *= 5
    require(m==5**162 and sum(roots)==m, 'two complementary Hensel roots')
    return n,m,roots


def shards():
    n,m,roots = residues()
    R = isqrt(n)
    totals = dict(orig_addresses=0,CRT_visits=0,final_exact_squares=0,roots=0,
                  scanned_full_classes=len(roots),completed_shards=0)
    all_entries = []
    for root,r in enumerate(roots):
        stop = (R-r)//m+1
        require((r+m*(stop-1))**2<=n<(r+m*stop)**2, 'literal radius and last address')
        edge = 0
        for shard in range(4):
            log = (H81/f'root{root}_shard{shard}.out').read_text().splitlines()
            require(len(log)==2, 'frozen count plus scan receipt')
            pre,run = [line.split() for line in log]
            require(len(pre)==len(run)==9 and pre[0]=='count' and run[0]=='scan', 'receipt structure')
            lo,hi,queries,visits,squares,hits = map(int,run[1:7])
            require((lo,hi)==(edge,stop*(shard+1)//4-1) and lo==stop*shard//4,
                    'gapless non-overlapping closed shard intervals')
            require(tuple(map(int,pre[1:7]))==(lo,hi,queries,visits,0,0), 'count and scan connect')
            require(hits==0 and 0<squares<=visits<=hi-lo+1 and queries>0, 'shard counters')
            edge = hi+1
            totals['orig_addresses'] += hi-lo+1
            totals['CRT_visits'] += visits
            totals['final_exact_squares'] += squares
            totals['completed_shards'] += 1
            all_entries.append(dict(root=root,shard=shard,lo=lo,hi=hi,queries=queries,
                                    visits=visits,squares=squares,hits=hits))
        require(edge==stop, 'root coverage through the closed endpoint')
    require(totals==json.loads((H81/'total.json').read_text()), 'frozen aggregate')
    report('h81 ledger',dict(roots_in_receipt_order=roots,modulus=m,**totals))
    report('h81 rows',all_entries)

    # True independent scan of 65,537 addresses on both original root classes.
    # Derive each modular screen from literal integer polynomial values.
    qs = (64,27,5,7,11,13,17,19,23,29,31,37,41)
    sq = [{d*d%q for d in range(q)} for q in qs]
    tails=[]
    for r in roots:
        hi=(R-r)//m
        visits=0
        hits=[]
        for t in range(hi-65536,hi+1):
            v,rem=divmod(n-(r+m*t)**2,m)
            require(rem==0 and v>=0, 'original row')
            visits += all(v%q in s for q,s in zip(qs,sq))
            if isqrt(v)**2==v:
                hits.append(t)
        require(not hits, 'literal true square scan, without screening')
        tails.append(visits)
    require(tails[1]==14, 'published root1 endpoint control')
    report('h81 independent tail windows',dict(addresses=2*65537,crt_visits=tails,exact_hits=[0,0]))


def ledger():
    output=(K51/'k51_full.out').read_text().splitlines()
    payload, = [s[9:] for s in output if s.startswith('LEDGER64 ')]
    rows=json.loads(zlib.decompress(base64.b64decode(payload,validate=True)))
    rows.sort()
    center=(551,292,53,10,5)
    key=(1,6,9,10,5)
    raw_api=runpy.run_path(str(HERE/'inputs/raw-stack/cross.py'))
    raw, F, closure, env=raw_api['chart'](14)
    alpha=(1,47,9,0)
    anchor=raw_api['head'](alpha,closure,env,14)
    require(tuple(x%11 for x in center)==key, 'literal center residue')
    addr=set()
    shapes=Counter()
    ancestors=Counter()
    exception=((551,292,53,10,5),(0,0),(77,42,7,0,0),
               (61,8,0,0,0,0),(8,0,0,0),(15,0,0,7,0,0,0))
    for anc,q,old,sg,hist,weight,new in rows:
        family=tuple(map(tuple,anc))
        address=family,tuple(q)
        require(address not in addr and family[0]==center and len(q)==9, 'original chart identity')
        addr.add(address)
        ancestors[(family,sg[-1])]+=1
        require(re.fullmatch('[0-9a-f]{64}',old) and re.fullmatch('[0-9a-f]{64}',new),'gate digests')
        cnt=sg[-1]
        passed=(121 if cnt==1331 or family==exception else 11)
        require((sg[:5]==[0,1,0,12,4] if cnt==1331 else sg[:5]==[0,1,0,11,2])
                and cnt in (11,121,1331), 'old chart shape')
        norm=[[0,cnt-passed],[11**11,passed]] if cnt>passed else [[11**11,passed]]
        require(hist==norm and weight==passed*11**11, 'per-chart histogram and field volume')
        shapes[(cnt,passed)]+=1
    require(shapes=={(121,11):165,(121,121):11,(11,11):33,(1331,121):2},
            'exact new partition')
    siblings=[count for (anc,b),count in ancestors.items()
              if anc[-1]==exception[-1] and anc[2][0]==91 and b==121]
    require(ancestors[(exception,121)]==11 and siblings==[11], 'same last address, different ancestor')

    require(Counter(ancestors.values())=={11:19,1:2}, 'old live lineage counts')
    groups=Counter()
    mass=Counter()
    for row in rows:
        ancestor,_,_,shape,*_=row
        part={11:4,1331:5}.get(shape[-1], ancestor[-1][0]%4)
        groups[part]+=1
        mass[part]+=row[-2]
    require(list(groups[i] for i in range(6))==[44,22,55,55,33,2]
            and [mass[i]//11**13 for i in range(6)]==[4,2,5,15,3,2]
            and all(m%11**13==0 for m in mass.values()), 'six pinned subgroup counts')
    old_classes=Counter()
    for s in (HERE/'inputs/p13-classes.out').read_text().splitlines():
        header=f'CLASS {key} '
        if s.startswith(header):
            row,c=s[len(header):].rsplit(' ',1)
            signature=literal_eval(row)
            require(signature[-1]==11**23,'parent normalization')
            old_classes[signature[-2]]+=int(c)
    require(old_classes=={():1010,((8,121),):176,((9,11),):33,((8,1331),):2},
            'fixed #972 full parent classes')
    old_mass=sum(((11**11) if b==1331 else (11**10)) for (_,b),num in ancestors.items()
                 for _ in range(num))*11**23
    total13, = [s.split()[-5:-1] for s in (HERE/'inputs/p13-classes.out').read_text().splitlines()
                if s.startswith(f'TOTAL {key} ')]
    require(list(map(int,total13))==[1221,211,11**33,old_mass], 'old p12 and p13 masses')
    old_sha,new_sha=digest([r[:3] for r in rows]),digest(rows)
    n=sum(r[-2] for r in rows)*11**23
    require(len(addr)==211 and n==31*11**36
            and old_sha=='7e02e2fa4cebfed496ee41f6a351ac3e957cc10097a17c506c6d29f400859bd3'
            and new_sha=='5acde32afc4a4951187c82c4b71994a508e7b6a687b86b1817a0a31988315855',
            'both canonical 211-chart digests')
    report('K51 joined',dict(p13_total=sum(old_classes.values()),p13_nonempty=len(addr),
         p13_count=old_mass,p14_count=n,group_sizes=[groups[i] for i in range(6)],old_identity_sha256=old_sha,p14_sha256=new_sha,
         shape_counts=sorted((old,ok,n) for (old,ok),n in shapes.items())))

    controls=[]
    for v,expected in [((8044709146,160217294,29884633,5877904,12072),((14,8),(15,9))),
                       ((40952805271676,9875676102,1841790905,362426184,714840),())]:
        x,y=raw_api['probe'](raw,F,alpha,v,14,(0,1),expected)
        require(x[0]==1 and raw_api['key_from_physical'](x,anchor,closure['fc'])==key,
                'literal physical key and gauge')
        controls.append(y)
    report('K51 independent original controls',controls)
    partial=(HERE/'receipts/k51-group5-attempt.stdout').read_text().splitlines()
    require(partial[0]=='CACHE14 126 88412b15ec84c54fba1af2cd5cb30bbfd5743be353d748fd62a553f60a2f3f28'
            and len(partial)==3, 'bounded genuine batch: completed cache and emitted only two points')
    attempted=[]
    for row, kind, expected in zip(partial[1:],('False','True'),(((14,10),(15,10),(28,10)),())):
        require(row.startswith(f'RAW90 {kind} '), 'two partial-run negative and positive fixtures')
        q,t,v,h,tail,x=re.findall(r'\([^()]*\)|[0-9a-f]{64}',row)
        x_read,y=raw_api['probe'](raw,F,alpha,literal_eval(v),14,(0,1),expected,h)
        require(x_read==literal_eval(x) and raw_api['key_from_physical'](x_read,anchor,closure['fc'])==key,
                'physical readback of newly generated partial-run points')
        attempted.append(y)
    report('K51 group5 partial raw controls',attempted)
    # Tiny independent test of the sufficient joint-kernel condition.
    field = list(product(range(11), repeat=3))
    ok=[(x,y,z) for x,y,z in field if y==4 and (x*x+y*y+z)%11==0]
    without_slope=[(x,y,z) for x,y,z in field if y==4 and (x*x+y*y)%11==0]
    require(len(ok)==11 and not without_slope
            and len({x for x,y,z in ok})==11, 'common tangent positive and missing-slope countercontrol')
    report('K51 tangent controls',dict(affine_rank=1,variables=3,with_radical_slope=len(ok),
                                       without_radical_slope=len(without_slope)))



def main():
    for meta in json.loads((HERE/'source-map.json').read_text()):
        b=(HERE/meta['file']).read_bytes()
        require(sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==meta['blob'],meta['file'])
    for f,h in json.loads((HERE/'manifest.json').read_text()).items():
        require(sha256((HERE/f).read_bytes()).hexdigest()==h, f)
    shards()
    ledger()

if __name__=='__main__':
    main()
