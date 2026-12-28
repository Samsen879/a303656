"""Here: python3 -I -B -S code/jointcut.py
Exact checks of the complement selection and the joint endpoint constraint.
"""
import sys
from pathlib import Path
from itertools import combinations
from random import Random
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk

def check(p,u,H):
    # Strict bound prod(p)<2**H. p is squarefree; repeated factors may be ignored.
    a=1<<u
    P=prod(p)
    assert P<1<<H and 2*u<H
    v=P;k=0
    while v>a*a:
        v//=p[k];k+=1
    F=prod(4 if q<=31 else 2 for q in p)
    w0={1:1}
    for q in p[k:]:
        g=3 if q<=31 else 1
        w0={d*t:g0*(1 if t>1 else g) for d,g0 in w0.items() for t in (1,q)}
    seed=sum(g0*(1+(d*a<v)) for d,g0 in w0.items() if d<=a)
    assert seed*prod(4 if q<=31 else 2 for q in p[:k])>=F
    leaves={}
    def visit(d,i,price):
        if i and d*p[i-1]<=a:
            visit(d*p[i-1],i-1,price)
            visit(d,i-1,price*(3 if p[i-1]<=31 else 1))
            return
        assert d not in leaves
        leaves[d]=(i,price,prod(4 if q<=31 else 2 for q in p[:i]))
    for d,g0 in w0.items():
        if d<=a:visit(d,k,g0*(1+(d*a<v)))
    assert sum(x*y for i,x,y in leaves.values())>=F
    w={1:(1,1)}
    for q in reversed(p):
        w={d*t:(max(t,b),n*((3 if q<=31 else 1) if t==1 else 1))
           for d,(b,n) in w.items() for t in (1,q) if d*t<=a}
    z=y=links=saved=0
    for d,(b,n) in w.items():
        basic=2
        old=2
        for i in range(1,len(p)+1):
            if d*p[0]<=a:break
            if i>1 and (max(b**(i-1),a**(i-1)//d**(i-1))>=1<<(H-2*u)):break
            old+=1<<i
            if d*(b**i)*a<1<<H:basic+=1<<i
            else:saved+=1
            links+=1
        if d in leaves:
            i,f,h=leaves[d]
            assert basic*n>=f*h,(p,u,H,d,i,b,basic,n,f,h)
        z+=basic*n;y+=old*n
    assert F<=z<=y
    return len(leaves),links,saved,y-z

def family():
    P=fk.primes_upto(1024)[1:]
    for n in range(2,10):
        for p in combinations(P[:11],n):
            H=prod(p).bit_length()
            for u in {H//3,(H-1)//2}:
                yield sorted(p,reverse=True),u,H
    rng=Random(1361)
    for r in range(2048):
        n=rng.randint(5,14)
        p=sorted(rng.sample(P,n),reverse=True)
        H=prod(p).bit_length()+rng.randint(0,2)
        u=rng.randint(max(H//4,1),(H-1)//2)
        yield p,u,H
if __name__=='__main__':
    n=leaf=links=ignored=smaller=0
    for p,u,H in family():
        l,a,b,c=check(p,u,H)
        n+=1;leaf+=l;links+=a;ignored+=b;smaller+=c>0
    print('cases',n,'leaves',leaf,'supports',links,'removed',ignored,'improved cases',smaller,'PASS')
