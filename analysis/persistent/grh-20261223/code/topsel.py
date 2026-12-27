"""From here: python3 -I -B -S code/topsel.py 1024 check  # or price after both parts"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import csv,sys
from math import floor,ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
import selector
from front import priced,root,prefix

def check(n):
    f=Path(f'.work/selplus_{n}_3_13.rows.csv')
    if n==256:f=root/'sel.csv'
    else:assert sha256(f.read_bytes()).hexdigest()==(root/f'selplus_{n}.txt').read_text().splitlines()[0].split()[-1]
    count=Counter()
    sample=[]
    for x in csv.reader(open(f)):
        p,q,h,g=map(int,x)
        group=q,p>(1<<39)
        count[group]+=1
        if count[group]<=(6 if group[1] else 4) or (group[1] and count[group]%1543==0):
            assert selector.params(p)[1:4]==(q,h,g)
            sample.append(p)
    for rows in [sample,sorted([p for p in selector.fk.inert_primes(7,140)
                 if selector.fk.top_prime(p)<=31],key=lambda p:(selector.fk.top_prime(p),p))]:
        prog=f'.work/topsel_{n}_3_13'
        edges=selector.compare(rows,program=prog,top=True)
        zero=0;hit=0
        for (p,t),e in edges.items():
            prev=selector.formula(p,t)
            assert e[0]<=prev[0] and e[1:]==prev[1:] and (p!=t or e==prev)
            if p!=t:zero+=int(e[0]==0);hit+=int(e[0]<prev[0])
        print('strict, nested',hit,zero)

def improved(n):
    if n==256:
        before,_=prefix()
        selector.sizes=Counter(int(r[1]) for r in csv.reader(open(root/'sel.csv')))
    else:before=priced(n)
    new=[]
    for v in ('3_13','17_31'):
        f=root/f'topsel_{n}_{v}.csv'
        new.append(f)
        a=list(csv.reader(open(root/(f'sel_{v}.csv' if n==256 else f'selplus_{n}_{v}.csv'))))
        b=list(csv.reader(open(f)))
        assert len(a)==len(b)
        for u,w in zip(a,b):
            assert u[:7]==w[:7]
            for j in range(7,31,6):
                # The discrete dual can move in either direction, so retain the smaller price.
                assert u[j]==w[j] and all(int(w[i])<=int(u[i]) for i in (j+1,j+2,j+3))
    after=selector.price(new)
    print('sq1e18 c, old up, new up, improvement down, improvement up')
    for i,(x,y) in enumerate(zip(before,after)):
        print(i,ceil(x*10**18),ceil(y*10**18),floor((x-y)*10**18),ceil((x-y)*10**18))
    return list(map(min,before,after))

if __name__=='__main__':
    n=int(sys.argv[1])
    if sys.argv[2]=='check':check(n)
    elif sys.argv[2]=='price':improved(n)
    elif sys.argv[2]=='bands':
        from frontbands import batch
        batch(n,35 if n==256 else 8,smaller=improved(n))
    else:raise ValueError()
