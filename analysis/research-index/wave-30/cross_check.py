"""Recompute cross-chain arithmetic and run small original-data controls."""
from ast import literal_eval
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd,isqrt,lcm
from pathlib import Path
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
PRIME=11


def need(cond, context):
    if not cond:
        raise ValueError(context)


def data(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(data(path))


def digest(val):
    return sha256((json.dumps(val,separators=(',',':'))+'\n').encode()).hexdigest()


def transfer_counts():
    d=load('receipts/367-formula.json')
    masses=d['sums_by_slice']
    den=d['scale']*d['seed_mass_per_slice']
    col=[a[2] for a in masses]
    ceil=lambda a,b:-(-a//b)
    bounds=[ceil(10**18*sum(col),216*den),ceil(10**18*max(col),den)]
    need(len(col)==216 and [i for i,k in enumerate(col) if k==max(col)]==[23,131],'fixed slices')
    need(bounds==[224885250841757,227577731963248],'literal directional rounding')
    p=load('receipts/356-physical.json')['catalogue']
    need(p['covered']==p['rows']-len(set(p['gaps']))==348499 and p['rows']==348511,'physical denominator')
    need(p['inherited_prefix']+68==p['covered'] and 35*133+130+3==36*7*19==4788,'independent sums')
    return bounds, [p['covered'],p['rows']],4788


def fixed_seed():
    ledger=data('receipts/345-ledger.txt')
    metric=load('receipts/693-priority.json')
    rows=[literal_eval(line[7:]) for line in ledger.decode().splitlines()]
    need(len(rows)==121 and {(r[0],r[1]) for r in rows}==set(product(range(11),repeat=2)),'121 named parents')
    need({r[0] for r in rows if r[4]==11}=={4},'last q')
    need({r[5] for r in rows if r[4]==11}=={12*11**35},'last nonzero counts')
    need(Counter(r[4] for r in rows)=={6:33,7:44,8:11,10:22,11:11},'named ledger depth counts')
    need(digest(rows)==metric['digests']['plane'],'historical canonical input to #693')
    need(sum(metric['first_failure'].values())==11**7==metric['parents'] and metric['first_failure']['11']==11,
         'whole index-76 population sum')
    return dict(plane=digest(rows),parents=metric['parents'],first_empty_power=11)


def gram():
    name='sources/1049/k50_batch.out'
    lines=data(name).decode().splitlines()
    rows=sorted(literal_eval(line[4:]) for line in lines if line.startswith('C14 '))
    ancestry=Counter(a[-1] for a,*_ in rows)
    need(len(rows)==33 and len({(r[0],r[1]) for r in rows})==33,'distinct chart addresses')
    need(ancestry=={(10,4,0,0,0,0,0):11,(53,0,9,0,0,0,0):11,(24,0,4,0,0,0,0):11},'three ancestors')
    need((38,0,7,0,0,0,0) not in ancestry and all(row[-2]==11**12 for row in rows),'old ancestor excluded')
    subtotal=sum(row[-2]*11**23 for row in rows)
    need(subtotal==3*11**36 and int(lines[-1].split()[2])==subtotal,'new p14 counts')
    need(digest(rows)==lines[-1].split()[3]=='a4514ec08a1da382a80f71ed1ecaadad6a864ccda0d11d1c4450222f8609b528','K5 ledger digest')
    raw=subprocess.check_output([sys.executable,'-I','-S','-B','sources/1049/raw_k50_batch.py',name],cwd=ROOT,text=True).strip()
    k9=subprocess.check_output([sys.executable,'-I','-S','-B','k9_join.py'],cwd=ROOT/'receipts',text=True).strip()
    points=load('receipts/771-1040-controls.json')['controls1035']
    children=[p['children'] for p in points]
    need(children==[0,11**5] and 11*231*11**38==21*11**40 and str(21*11**40) in k9,'fixed K9 totals')
    return dict(k5_key_0_chart_total=44,k5_key_0_p14_subtotal=subtotal+11**36,k5_key_0_p13_charts_remaining=211-44,
                k5_p14_raw=raw,k9_p14=21*11**40,k9_p15_two_points=children)


def rank7():
    N=3**540+5**270+7986363-3**113-5**200
    C,r=divmod(N,441*39929)
    need(r==0 and C.bit_length()==832,'original rank7 C')
    n=N//441
    h=83
    m=5**(2*h)
    root,q=1,5
    while q<m:
        root,= (root+q*j for j in range(5) if ((root+q*j)**2-n)%(5*q)==0)
        q*=5
    exact_roots=[root,m-root]
    W=[(isqrt(n)-t)//m+1 for t in exact_roots]
    need(W==[296141150856,296141150855],'inclusive original address counts')
    txt=data('sources/1051/independent-replay.txt').decode().splitlines()
    roots=[int(line.split()[-1]) for line in txt if line.startswith('root ')]
    scans=[list(map(int,line.split()[:4])) for line in txt if line.startswith(('0 ','1 '))]
    need(roots==exact_roots and [v[1:] for v in scans]==[[W[0],1422746,0],[W[1],1421981,0]],'fixed exhaustive receipt')
    panel=[256,81,125,13,17,19,23,7,11,29,31,37,41,43,47,53,59,61]
    table={p:{x*x%p for x in range(p)} for p in panel}
    periods=[p//gcd(p,64) for p in panel]
    boundaries=(0,3,7,9,12,15,18)
    groups=[lcm(*periods[i:j]) for i,j in zip(boundaries,boundaries[1:])]
    need(groups==[40500,96577,77,33263,82861,190747] and sum(groups)==444025,'grouped period words')
    # Check the unit representatives, last endpoint and the first 8192 literal addresses per root.
    # This sample is a cross-check, not a substitute for the complete frozen scans.
    sample=[]
    for r,w in zip(exact_roots,W):
        need(r+m*(w-1)<=isqrt(n)<r+m*w and (n-r*r)%m==0,'literal endpoints')
        A=(n-r*r)//m
        values=[A-2*r*t-m*t*t for t in range(8192)]
        direct=[i for i,v in enumerate(values) if isqrt(v)**2==v]
        filtered=[i for i,v in enumerate(values) if all(v%p in table[p] for p in panel)]
        exact=[i for i in filtered if isqrt(values[i])**2==values[i]]
        need(direct==exact==[],'short literal vs screened sample')
        sample.append(len(filtered))
    x=root+110*m
    y=isqrt((n-x*x)//m)
    if y%5==0:
        y+=1
    positive=x*x+m*y*y
    need(positive!=n and y%5!=0 and all(y*y%v in table[v] for v in panel),'altered-input positive control')
    need((positive-root*root)//m-2*root*110-m*110**2==y*y,'positive literal substitution')
    return dict(depth=h,widths=W,total_addresses=sum(W),receipt_exact_checks=sum(v[2] for v in scans),
                receipt_solutions=0,group_periods=groups,local_sample_each=8192,local_sample_filtered=sample,altered_input_positive_t=110)


if __name__=='__main__':
    print(json.dumps(dict(transfer=transfer_counts(),fixed_seed=fixed_seed(),gram=gram(),rank7=rank7()),indent=2))
