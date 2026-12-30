"""Here after bash code/radialpush.sh 1, 2, 3:
python3 -I -B -S code/radialpush.py check | cmp - code/receipts/radialpush_check.txt
python3 -I -B -S code/radialpush.py price | cmp - code/receipts/radialpush_price.txt"""
import sys,io,contextlib
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import ceil,gcd,prod,lcm
from itertools import product
from collections import Counter,defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialdegree import norm,mass,fac,invI,low,fk,pivot,active,ds,price
from radialgrid import hi,cut,read
from center_tables import tail
S=2**36
@cache
def d(l,a):
    m=mass(l,a)
    return m/(1-m/(l*l*mass(l,a+1)))
@cache
def upper(l,a):
    if not a:return d(l,a)
    return mass(l,a)*F(l,l-1)
def check():
    n=0
    for l in fk.primes_upto(509)[1:]:
        for a in range(13):
            m=mass(l,a)
            assert m<=d(l,a)<=upper(l,a)
            t=F(1,l-1)
            i=1/invI(l)
            assert upper(l,a)==(m/(1-m/(l*i*(2+t))) if not a else i*(a+1+t)*(1+t)/l**a)
            z=sum((m/d(l,b)/l**(2*(b-a))for b in range(a,a+14)),F())
            assert z+m/mass(l,a+14)/l**28==1
            n+=1
    print('local prices and telescoping',n)
    # Check the sharp scalar maximum over all assignments in a finite product.
    n=0
    for dims in ((3,3),(5,2),(3,2,5,1),(11,1,13,1),(3,1,5,1,7,1)):
        L=dims[::2];N=prod(l**a for l,a in zip(L,dims[1::2]));Y=ds(N)
        m={x:prod(mass(l,fac(x).get(l,0))for l in L)for x in Y}
        b={x:prod(d(l,fac(x).get(l,0))for l in L)for x in Y}
        for xs in product(*[ds(y)for y in Y]):
            G=Counter();D=Counter()
            for x,y in zip(xs,Y):G[x]+=F(x,y);D[x]+=b[y]
            for x,z in G.items():assert m[x]*z*z<=D[x]
            n+=1
    print("assignments to divisors",n)
    # For each top, include every admissible M exactly once. An artificial alternative
    # changes the low exponents to divisors, leaving the high selection independent of d.
    rows=defaultdict(list)
    for p in fk.inert_primes(257,35000):
        M=p//2;q=fk.top_prime(p)
        if q>47 or q<11 or max(fac(M))!=q:continue
        h,g=fk.periods(p);r=lcm(h,g);u=M
        while r%q==0:r//=q
        while u%q==0:u//=q
        assert u%r==0
        rows[q].append((M,u,r))
    n=pairs=0
    for q,A in rows.items():
        L=fk.primes_upto(q-1)[1:]
        for T,mode in product((2,4,8,16),(0,1,2)):
            lhs=rhs=F();prices=Counter()
            for M,u,r in A:
                rhs+=F(u,M*(q-1))*prod((d if mode else mass)(l,fac(u).get(l,0))for l in L)
                for w in ds(r)[1:]:
                    v=pivot(w,T)
                    if not v or min(fac(w))!=min(fac(v)):continue
                    l=min(fac(v));y=low(l,u);t=low(l,r)
                    x=t if mode==1 or (mode==2 and M%5==0) else y
                    prices[w,x]+=F(x*invI(x),M*invI(r))
                    pairs+=1
            for (w,x),g in prices.items():
                l=min(fac(w))
                lhs+=price(w)*g*g*prod(mass(t,fac(x).get(t,0))for t in L if t<l)
            assert 0<=lhs<=rhs
            n+=1
    print("genuine labels, configurations, grouped endpoints",sum(map(len,rows.values())),n,pairs)
    direct()
    print("positive bounds PASS")
def load(s,z,small):
    path=Path('.work' if small else 'code/receipts')/(f'radialpush_{s}.{z}.'+('small'if small else 'csv'))
    a=path.read_text().splitlines()
    h=list(map(int,a[0].split()[1:]))
    assert h[0]==s and h[4:7]==[15015,S,z]
    assert h[1:4]==([137,3,9] if small else [2**24,10,40])
    assert h[7:]==([13,17,23,31] if small else [500,14000,240000,1700000])
    assert a[1]=='q,count,used,ops,numerator,terminal'
    vals=[tuple(map(int,row.split(',')))for row in a[2:]]
    q,n,j,ops,num,t=vals[-1]
    assert (q,n,j,ops)==((138,32,8,1462770)if small else (16777217,1077870,1077846,2256335493))
    assert all(i[4]<=j[4]for i,j in zip(vals,vals[1:]))
    assert all(0<=v[-1]<2**60 for v in vals)
    return vals
def direct():
    ap=Counter();count=0;entries=0
    L=fk.primes_upto(137)[1:]
    for M in range(513,65536,2):
        q=max(fac(M))
        if not 97<q<=137 or gcd(2*M+1,15015)!=1:continue
        u=M
        while u%q==0:u//=q
        count+=1
        for z in (0,1):
            x=F(u,M*(q-1))*prod((upper if z else mass)(l,fac(u).get(l,0)) for l in L if l<q)
            for s in (1,2,3):
                if active(s,M):ap[s,z,q]+=x;entries+=1
    for s,z in product((1,2,3),(0,1)):
        rows=load(s,z,True);v=F()
        assert [w[0]for w in rows[:-1]]==L
        for q,n,j,ops,num,t in rows[:-1]:
            v+=ap[s,z,q]
            assert v<=F(num,S**2)
        assert 0<v
        print(s,z,'explicit small lower and certified upper x1e12',int(v*10**12),ceil(F(rows[-1][4],S**2)*10**12))
    print("partial small-period enumerations, strata",count,entries)
def costs():
    print("s push finite terminal sum x1e18; contributions for k=8,10,12,14,16,18,20 x1e18")
    for s,z in product((1,2,3),(1,0)):
        row=load(s,z,False)[-1]
        a=F(row[4],S**2)
        b=tail(F(row[5],S),2**24,7 if z else 6,F(2),0)
        print(s,z,*(ceil(u*10**18) for u in [a,b,a+b,*[(a+b)/2**k for k in range(8,21,2)]]))
        with contextlib.redirect_stdout(io.StringIO()):B=read(s)
        R=F([0,483639456032706,630413999980905,549283309270499][s],10**18)
        for n,j,i in ((28,160,6),(32,192,7)):
            ext,_,_,end=cut(B,n,96,96,j)
            c=R+ext+sum(B['J',40][1:i+1])/2**(n//2-1)
            H=(a+b)/2**16
            print("Q",n,"j",j,"A,E16 x1e18 end and sample norm x1e15",ceil(c*10**18),ceil(H*10**18),
                  ceil(hi(end)*10**15),ceil(hi(c+(hi(H+F(1,2500))+hi(end))**2)*10**15))
    print("price PASS")
if __name__=='__main__':{'check':check,'price':costs}[sys.argv[1]]()
