"""Here: python3 -I -B -S code/primeindex.py"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd,lcm,prod,isqrt
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,expbounds,logbounds
@lru_cache(None)
def phi(v):
    return prod((p-1)*p**(a-1) for p,a in fac(v).items())
@lru_cache(None)
def mu(v):
    return (-1)**len(fac(v)) if all(a==1 for a in fac(v).values()) else 0

def constants():
    lo,hi=logbounds(2)
    assert F('.69')<lo<hi<F('.70')
    a,b,h,d=map(F,('.326','.1739','.477','.00001'))
    assert a+b==F('.4999') and 1-a-b-h==F('.0231')
    assert 2*a-F('.5')==F('.152') and 3*a-F('.5')-h==F('.001')
    assert a<F('.328') and F('.001')-2*d>F('.0009')
    assert 1-F('.25')-F('.328')+3*d<F('.495')
    assert 2/F('.499')**2<F('8.04')
    assert F('.002')*10**6>4*logbounds(10**6)[1]+logbounds(100)[1]
    primes=[s for s in fk.primes_upto(97) if s>=5]
    C=prod(1+F(1,p*(p-1)) for p in primes)*expbounds(F(1,97))[1]
    assert C<F('1.13')
    assert F('16.1')*F('1.13')*(F(1,10**6)+F('.0231')/2)/F('.4769')**2<F('.93')
    assert F('.99')-F('.01')-F('.93')>F(1,32)
    assert 100*10**6<d*2**128
    assert 2/d==200000 and 10**6+1<d*2**128/2
    assert F('.9')**2/4>=F(1,5) and F('1.1')**2*F(4,9)<F('0.6')
    print('constants, odd Euler factors',len(primes),'PASS')

def sieve():
    cases=terms=residues=0
    for b,z in product((2,6,10,30,42,54,210,2310),(3,5,8,13,21,31,40)):
        ds=[n for n in range(1,z+1) if mu(n)]
        def rho(n):return prod(1 if b%p==0 else 2 for p in fac(n))
        def g(n):return F(rho(n),n)
        H={e:prod((F(rho(p),p-rho(p)) for p in fac(e)),start=F(1)) for e in ds}
        G=sum(H.values())
        W={d:sum(H[e]*mu(e//d)*mu(e) for e in ds if e%d==0)/g(d)/G for d in ds}
        assert W[1]==1 and max(map(abs,W.values()))<=1
        assert G*sum(W[d]*W[e]*g(lcm(d,e)) for d in ds for e in ds)==1
        harm=sum(F(1,i*k) for i in range(1,z+1) for k in range(1,z//i+1) if gcd(k,b)==1)
        assert G>=harm>=F(phi(b),2*b)*logbounds(z)[1]**2
        for r in set(lcm(d,e) for d in ds for e in ds):
            assert rho(r)==sum(t*(b*t+1)%r==0 for t in range(r))
            residues+=1
        Y=121
        test=sum(sum(W[d] for d in ds if t*(b*t+1)%d==0)**2 for t in range(Y,2*Y))
        assert sum(fk.is_prime(t) and fk.is_prime(b*t+1) for t in range(Y,2*Y))<=test
        assert abs(test-F(Y)/G)<=sum(rho(lcm(d,e)) for d in ds for e in ds)
        cases+=1;terms+=len(ds)**2
    print('sieve systems, ordered terms, root checks',cases,terms,residues,'PASS')

def marginal():
    cases=rows=adjust=0
    for m in range(27,400,2):
        ds=divisors(m)
        weights={d:F(phi(m//d),m) for d in ds}
        for T0 in (1,3,isqrt(isqrt(m)),isqrt(m)//2):
            T1=m//3
            z={d:sum((weights[u] for u in ds if T1<u and u%d==0),start=F(0)) for d in ds}
            new={g:(weights[g] if g<=T1 else 0)+sum(mu(d//g)*z[d] for d in ds if d<=T0 and d%g==0) for g in ds}
            assert sum(new.values())==1 and min(new.values())>=0
            assert all(new[d]==0 for d in ds if d>T1)
            adjust+=sum(new[d]!=weights[d] for d in ds)
            for t in ds:
                if t>T0:continue
                cells=Counter()
                for y in range(m):
                    g=gcd(y,m)
                    cells[y%t]+=F(new[g],phi(m//g))
                assert set(cells.values())=={F(1,t)} and len(cells)==t
                rows+=1
            cases+=1
    print('one-coordinate laws, modified entries, full projections',cases,adjust,rows,'PASS')

def subgroups():
    cnt=points=0
    for t in range(1,40,2):
        ds=divisors(t)
        # Image size a on second coordinate, kernel size b.
        groups=[]
        for a,b in product(ds,repeat=2):
            for c in range(t//b):
                if c*a%(t//b):continue
                H=frozenset(((c*i+k*(t//b))%t,i*t//a) for i in range(a) for k in range(b))
                assert len(H)==a*b
                groups.append((H,c,a,b))
        assert len({h[0] for h in groups})==len(groups)
        assert sum(F(1,len(h[0])) for h in groups)<=len(ds)**2
        for x,y in product(range(t),repeat=2):
            if gcd(x,y,t)>1:continue
            lines=[H for H,c,a,b in groups if x%b==0 and (x*c+y*(t//a))%t==0]
            assert len(lines)==len(ds)
            for H in lines:assert all((x*i+y*k)%t==0 for i,k in H)
            points+=1
        cnt+=len(groups)
    print('subgroup columns, primitive vectors',cnt,points,'PASS')

def kernel(A,n):
    # A right null vector over Q, free coordinate set to 1.
    p=0;cols=[]
    a=[[F(z) for z in row] for row in A]
    for j in range(n):
        i=next((r for r in range(p,len(a)) if a[r][j]),None)
        if i is None:continue
        a[i],a[p]=a[p],a[i]
        v=a[p][j]
        a[p]=[x/v for x in a[p]]
        for i in range(len(a)):
            if i==p or not a[i][j]:continue
            a[i]=[x-a[i][j]*y for x,y in zip(a[i],a[p])]
        p+=1;cols.append(j)
    assert p<n
    k=next(i for i in range(n) if i not in cols)
    out=[F(i==k) for i in range(n)]
    for i,j in enumerate(cols):out[j]=-a[i][k]
    assert any(out) and all(sum(x*y for x,y in zip(r,out))==0 for r in A)
    return out

def rounding():
    cases=steps=protected=reversed_steps=0
    for m,k in product((4,7,10,13),(2,3,4)):
        S=list(product(range(m),range(k)))
        # dyadically ordered signed columns, plus sparse rows
        A=[[F(1+(i+j)%5,5) if (i+2*j)%3==0 else F(-1) for i,j in S]]
        for h in (2,4,8):
            for y in range(h):
                A.append([F(1+j%3,3) if (3*i+j)%h==y else F(0) for i,j in S])
        B=max(sum(abs(row[t]) for row in A) for t in range(len(S)))
        x=[F(2*(j+1),k*(k+1)) for i,j in S]
        def sums():
            return [sum(v*w for v,w in zip(row,x)) for row in A]
        initial=sums()
        weights=[F((7*i+2*j+3)%9,1+i+j) for i,j in S]
        def score():
            return sum(a*b for a,b in zip(x,weights))
        start=score()
        while True:
            U=[i for i,y in enumerate(x) if 0<y<1]
            if not U:break
            rows=[[int(S[i][0]==z) for i in U] for z in set(S[i][0] for i in U)]
            heavy=[t for t,row in enumerate(A) if sum(abs(row[i]) for i in U)>2*B]
            old=sums()
            basis=kernel(rows+[[A[t][i] for i in U] for t in heavy],len(U))
            obj=score()
            if sum(weights[i]*a for i,a in zip(U,basis))<0:
                basis=[-a for a in basis];reversed_steps+=1
            h=min(((1-x[i]) if a>0 else -x[i])/a for i,a in zip(U,basis) if a)
            assert h>0
            for i,a in zip(U,basis):x[i]+=h*a
            assert all(0<=z<=1 for z in x)
            assert all(sum(x[i*k:(i+1)*k])==1 for i in range(m))
            assert score()>=obj
            cur=sums()
            assert all(old[t]==cur[t] for t in heavy)
            steps+=1;protected+=len(heavy)
        assert score()>=start
        assert max(abs(a-b) for a,b in zip(initial,sums()))<=2*B
        cases+=1
    assert protected and reversed_steps
    print('rounding tables, steps, preserved active rows, reversals',cases,steps,protected,reversed_steps,'PASS')

def short():
    tests=units=bad=raw=0
    for d in range(3,320,2):
        for t in sorted(set([1,max(1,isqrt(isqrt(d))),max(1,isqrt(d)//2)])):
            slopes=[s for s in range(1,d) if gcd(s,d)==1]
            hits=Counter()
            for b in range(1,t+1):
                for s in slopes:
                    if min(b*s%d,-b*s%d)<=t:
                        hits[s]+=1
            cap=sum(gcd(b,d)*(2*t+1) for b in range(1,t+1))
            assert len(hits)<=sum(hits.values())<=cap<=6*t*t*len(divisors(d))
            tests+=1;units+=len(slopes);bad+=len(hits);raw+=sum(hits.values())
    print('short relation tables, directions, bad, hits',tests,units,bad,raw,'PASS')

def panel():
    # Two active rounds. Within each round take low moduli 3,9 and top
    # powers q,q^2. The complete parity-10 test uses the new local values.
    seen=set();labels=hits=cells=inter=0;total=F(0)
    for q in (5,7):
        tab=[]
        for Q,r in product((q,q*q),(3,9)):
            d=r*Q
            low=2 if r==3 else 4
            n=2 if Q==q else 3
            slopes=[i for i in range(Q) if i%q][:n]
            slots=[]
            for ell in fk.primes_upto(2000):
                if ell<=q or d%ell==0:continue
                p=2*d*ell+1
                if p not in seen and fk.is_inert(p):
                    slots.append((p,ell));seen.add(p)
                    if len(slots)==n:break
            assert len(slots)==n
            for (p,ell),s in zip(slots,slopes):
                base=next(z for z in range(2,p) if all(pow(z,(p-1)//v,p)!=1 for v in fac(p-1)))
                theta=low+r*((s-low)*pow(r,-1,Q)%Q)
                u=ell;v=ell*theta
                if pow(5,p//2,p)!=pow(base,v*(p//2),p):v+=p//2
                a=pow(base,u,p);b=pow(base,v,p)
                assert pow(a,p//2,p)==pow(3,p//2,p)==p-1
                assert pow(b,p//2,p)==pow(5,p//2,p)
                assert fk.order(a*a%p,p)==fk.order(b*b%p,p)==d
                left=[pow(a,1+2*i,p) for i in range(d)]
                right=[pow(b,2*i,p) for i in range(d)]
                for i,x in enumerate(left):
                    for k,y in enumerate(right):
                        assert ((x+y)%p==0)==((1+2*i-2*k*theta)%d==0)
                        hits+=int((x+y)%p==0);cells+=1
                labels+=1
            tab.append((Q,r,low,slopes))
        A=sum(F(len(v)**2,4*r*Q**2) for Q,r,t,v in tab)
        mean=second=F(0);B=F(0)
        for x,y in product(range(9),repeat=2):
            active=[(Q,r,t,v) for Q,r,t,v in tab if (x+t*y)%r==0]
            flags=Counter()
            for xq,yq in product(range(q*q),repeat=2):
                covered=any((xq+s*yq)%Q==0 for Q,r,t,v in active for s in v)
                flags[covered]+=1
            alpha=F(flags[True],q**4)
            # For the first round check normalization at each low point,
            # so the next round sees exactly the same uniform 3-part.
            c=F(1,4)
            if alpha==1:
                norm=F(1)
            elif alpha<=c:
                norm=(1-alpha)/(1-alpha)
            else:
                norm=(1-alpha)/(1-c)+(alpha-c)/(1-c)
            assert norm==1
            assert all(alpha>=F(len(v),2*Q) for Q,r,t,v in active)
            f=sum((F(len(v),2*Q) for Q,r,t,v in active),start=F(0))
            mean+=alpha*f/81;second+=f*f/81;B+=alpha*alpha/81
            inter+=q**4
        assert mean>=A and B*second>=mean**2
        for Q,r,t,v in tab:
            cov=sum(sum((x+t*y)%r==0 and (x+t1*y)%r1==0 for x,y in product(range(9),repeat=2)) for Q1,r1,t1,v1 in tab)
            assert F(cov,81)<=sum(F(gcd(r,r1),r*r1) for _,r1,_,_ in tab)
        print('round, cost before kappa, A, inner product, second',q,B,A,mean,second)
        total+=F(4,3)*B
    print('panel labels, fibre cells, hits, union cells, toy cost',labels,cells,hits,inter,total,'PASS')
if __name__=='__main__':
    constants();sieve();marginal();subgroups();rounding();short();panel()
