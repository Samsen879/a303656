"""Check the original route table by direct square solutions and independent CRT lifts."""
from ast import literal_eval
from hashlib import sha256
from itertools import product
from json import loads
from math import gcd,prod
from pathlib import Path
from re import findall,search
from sys import argv
from zipfile import ZipFile

BASE=Path(__file__).resolve().parent/'sources/2851'

def sha(b):
    return sha256(b).hexdigest()

def crt(values,moduli):
    m=prod(moduli)
    return sum(r*(m//p)*pow(m//p,-1,p) for r,p in zip(values,moduli,strict=True))%m

def check(directory):
    pins=loads((BASE/'SOURCE-PINS.json').read_bytes())['raw']
    path=directory/pins['name']
    assert sha(path.read_bytes())==pins['sha256']
    data=(BASE/'NativeData.lean').read_text()
    with ZipFile(path) as z:
        inputs={p:z.read(p) for p in pins['members']}
    for p,b in inputs.items():
        assert sha(b)==pins['members'][p]
    rank=loads(inputs['rank.json'])
    plan=loads(inputs['evidence/main_plan.json'])
    stock=loads(inputs['evidence/main/stocks.json'])
    bs={key:int(value,16) for key,value in stock}
    assert tuple(bs)==(29,30,31,32,33,35)
    data_blocks=dict((int(i),int(v,16)) for i,v in findall(r'⟨(\d+), 0x([0-9a-f]+)⟩',data))
    assert bs==data_blocks
    orders={}
    for i,o,b,h in plan['stock_blocks']:
        assert b==bs[i].bit_length() and sha(f'{bs[i]:x}'.encode())==h
        orders[i]=o
    assert list(orders.items())==literal_eval(search(r'def orders .*? := (\[.*\])',data)[1])
    assert rank['phase']==plan['phase']==10
    row,=[r for r in rank['windows'] if r['key']==[1,1]]
    assert plan['whole_windows']==[row]
    a,b,n=row['native']
    L,U=row['physical']
    assert L<=a<L+b and a+b*(n-1)<=U<a+b*n
    assert (a,b,n,L,U)==tuple(int(search(r'def '+f+r' : Nat := (\d+)',data)[1]) for f in
                              ('firstU','stepU','nativeSize','lowU','highU'))
    floor=int(search(r'def primeFloor : Nat := (\d+)',data)[1])
    assert floor==296728550909
    cutoffs={i:next(x for x in range(floor,floor+o) if x%o==1) for i,o in orders.items()}
    routes=[((i,),o,cutoffs[i]) for i,o in orders.items()]
    routes.extend(((i,j),gcd(o,oo),cutoffs[i]*cutoffs[j])
                  for i,o in orders.items() for j,oo in orders.items() if i<=j)
    source_routes=[(tuple(literal_eval(s)),int(m),int(f))
                   for s,m,f in findall(r'⟨(\[[\d, ]+\]), (\d+), (\d+)⟩',data)]
    assert routes==source_routes and len(routes)==27
    allowed={}
    for row_text in findall(r'⟨(\d+, \d+, \d+, \d+, \d+, \[[\d, ]+\])⟩',data):
        p,c,d,left,right,inv=literal_eval('('+row_text+')')
        assert inv==[next(x for x in range(1,p) if x*u%p==1) for u in range(1,p)]
        uv=set()
        for u,iu in enumerate(inv,1):
            f=(c*iu-d*u)**2
            xs=[i for i in range(p) if (f+i*i-left)%p==0]
            ys=[j for j in range(p) if (f+j*j-right)%p==0]
            if xs and ys: uv.add(u)
        allowed[p]=sorted(uv)
    primes=(7,11,13,17,19)
    assert tuple(allowed)==primes
    assert list(allowed.values())==literal_eval(search(r'def expectedGates .*? := (\[.*\])',data)[1])
    # The 323 lanes are projected directly, while the early lifts are recovered by CRT.
    P=17*19
    assert prod(primes)==323323<n
    assert all(b*P%m==0 and f<L for _,m,f in routes)
    assert b%17 and b%19
    active={u for u in range(P) if all((a+b*u)%p in allowed[p] for p in primes[-2:])}
    projected=[[u for u in sorted(active) if (a+b*u-1)%m==0] for _,m,_ in routes]
    assert projected==literal_eval(search(r'def expectedIncidence .*? := (\[.*\])',data)[1])
    edges={indices for (indices,_,_),lanes in zip(routes,projected,strict=True) if lanes}
    assert edges=={(30,31),(31,33)}=={tuple(e) for e in row['cover']['edges']}
    live={k for xs in projected for k in xs}
    assert live=={11,49,68,125,163,220,239,277}
    early=[[(u-a)*pow(b,-1,p)%p for u in allowed[p]] for p in primes[:3]]
    witnesses={}
    for lane in sorted(live):
        x=min(crt(vals+(lane,),primes[:3]+(P,)) for vals in product(*early))
        assert x<n and all((a+b*x)%p in allowed[p] for p in primes)
        for (_,m,f),xs in zip(routes,projected,strict=True):
            if lane in xs:
                assert (a+b*x-1)%m==0 and a+b*x>=f
        witnesses[lane]=x
    assert list(witnesses.items())==literal_eval(search(r'def earlyWitnesses .*? := (\[.*\])',data)[1])
    deleted=list(projected)
    deleted[19]=[]
    assert deleted!=projected and {k for xs in deleted for k in xs}==live
    assert {e for (e,_,_),lanes in zip(routes,deleted,strict=True) if lanes}=={(30,31)}
    assert row['cover']['blocks']==[31] and bs[31].bit_length()==3635
    print('PASS #2851 original finite incidence: six stocks, 27 rules, two edges, eight CRT-recovered lifts')
    print('PASS #2851 complete lane union unchanged after removing [31,33]; truncated cover [30] rejected')
    print('PASS #2851 source scope: finite order-and-gate model, no terminal streams or primality inference')


if __name__=='__main__':
    assert __debug__ and len(argv)==2
    check(Path(argv[1]))
