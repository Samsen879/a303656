"""Here: python3 -I -B -S code/raytrace.py | cmp - code/receipts/raytrace.txt"""
from itertools import product
from math import gcd,lcm,prod
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors

@lru_cache(None)
def phi(n):
    return prod((l-1)*l**(a-1) for l,a in fac(n).items())

def mu(n):
    return 0 if any(a>1 for a in fac(n).values()) else (-1)**len(fac(n))

def auxiliary():
    pp=fk.primes_upto(1<<17)
    total=graphs=nontr=0
    for m in [3,5,7,9,11,13,25,27,49]:
        sample={}
        for r in pp:
            if (r-1)%m or r in (17,19):continue
            h=pow(17,(r-1)//m,r)
            if any(pow(h,m//q,r)==1 for q in fac(m)):continue
            for f in (1,2):
                t=pow(19,f*((r-1)//m),r)
                candidates=[k for k in range(m)if pow(h,k,r)==t]
                assert len(candidates)==1
                sample.setdefault((f,candidates[0]),r)
            if len(sample)==2*m:break
        assert len(sample)==2*m
        total+=len(sample)
        print('degree',m,'max auxiliary prime',max(sample.values()))
        for b in range(m):
            # Subgroup over the cyclotomic component. Its vertical kernel must be trivial.
            both={(b*x%m,x)for x in range(m)}
            assert len(both)==len({y for x,y in both})==m
            r=sum(x==0 for x,y in both)
            assert r==gcd(b,m)
            if r>1:
                assert r*r>r and (0,m//r)in both
                nontr+=1
            else:
                assert {x for x,y in both}==set(range(m))
            graphs+=1
    print('pair witnesses, graphs, graphs excluded',total,graphs,nontr)

def complete_power(l,a):
    if a==0:return [(1,0,1)] # one vector
    if l==2 and a>=2:
        return [(l**a,[(-1)%l**a,5%l**a],[2,2**(a-2)])]
    mod=l**a
    # Only the tiny unit groups in this test are used.
    d=phi(mod)
    gen=next(x for x in range(2,mod) if gcd(x,l)==1 and
             all(pow(x,d//q,mod)!=1 for q in fac(d)))
    return [(mod,[gen],[d])]

def cycles(n):
    # Explicit coordinates of every unit by a product of cyclic groups.
    parts=[complete_power(l,a)[0] for l,a in fac(n).items()]
    ds=tuple(d for q,g,u in parts for d in u)
    tab={}
    for vec in product(*(range(d)for d in ds)):
        x=0;i=0
        for q,g,dd in parts:
            rem=prod(pow(t,e,q)for t,e in zip(g,vec[i:i+len(dd)],strict=True))%q
            x+=rem*(n//q)*pow(n//q,-1,q)
            i+=len(dd)
        x%=n
        assert x not in tab
        tab[x]=vec
    assert len(tab)==phi(n)
    return ds,tab

def ram(n,x):
    return sum(mu(n//e)*e for e in divisors(n) if x%e==0)

def char_check():
    ns=tests=cond=axes=0
    for n in range(1,129):
        if n%4==2:continue
        ds,tab=cycles(n);ns+=1
        den=lcm(*ds)
        def pairing(a,b):return sum(x*y*(den//d)for x,y,d in zip(a,b,ds,strict=True))%den
        for t in divisors(n):
            if t%2==0:continue
            kernel={x:v for x,v in tab.items()if (x-1)%t==0}
            ann={u:sum(mu(n//v)*phi(v) for v in divisors(n)if v%t==0 and (u-1)%v==0) for u in kernel}
            if n%4==0:
                # At the first even step 4 has predecessor 1.
                def mob(u):
                    if u%4==2:return 0
                    h=mu((n//u)//(2 if n%8==4 and u%2 else 1))
                    return h
                ann={u:sum(mob(v)*phi(v)for v in divisors(n)if v%t==0 and (u-1)%v==0) for u in kernel}
            D={}
            for a in tab.values():
                cs=tuple(pairing(a,v)for v in kernel.values())
                if cs in D:continue
                pr=all(any((x-1)%d==0 and c for x,c in zip(kernel,cs,strict=True))
                       for d in divisors(n) if d!=n and d%4!=2 and d%t==0)
                D[cs]=pr
            assert len(D)==len(kernel)
            cond+=sum(D.values())
            for j,u in enumerate(kernel):
                # Average over all simultaneous unit powers instead of complex rounding.
                value=sum(ram(den,c[j])for c in D if D[c])*phi(t)
                assert value==ann[u]*phi(den)
                tests+=1
        for a in divisors(n):
            if a%2==0:continue
            for b in divisors(n):
                if b%2==0:continue
                t=lcm(a,b)
                assert phi(a)*phi(b)%phi(t)==0
                axes+=1
    print('canonical, tests, surviving characters, root pairs',ns,tests,cond,axes)

if __name__=='__main__':
    auxiliary();char_check()
    print('PASS')
