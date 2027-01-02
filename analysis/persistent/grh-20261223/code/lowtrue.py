"""Here: python3 -I -B -S code/lowtrue.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,divisors,logbounds,expbounds,phi
from abovehalf import crt

def constants():
    a,b=logbounds(2)
    assert a>F('.69') and b<F('.694') and 2*a>F('1.38')
    assert 1-F(160,2**24)-F(1,10**6)>F('.9998')
    assert F('.9998')-F('1.012')*(F(1,9)+F(1,25))-F('.183')-F('.019')-F('.002')>F('.64')
    assert expbounds(1-a-F(1,6)-F(1,20))[1]<F('1.10')
    A=F('.50001')/F('.155');A0=F('.49999')/F('.155')
    assert logbounds(A)[1]<F('1.19')
    h=(A-2)/4096;z=10**12
    # Ceiling before summing keeps the certificate small.
    total=0
    for k in range(4096):
        t=1+k*h
        total+=ceil(z*logbounds(A-t,13)[1]/t)
    T=1-logbounds(A0)[0]+h*total/(2*z)
    assert T<F('.03035')
    assert 5/F('.49999')+3/F('.155')+1<80
    assert F('1.2')*(F(1,10**6)/F('.15499')+F(1,10**13))<F(9,10**6)
    assert F('.0311')+4*F('0.00001')<F('.032')
    assert F('.032')*F('1.10')+F(12,10**6)<F('.036')
    assert F(2)/F('.499')**2<F('8.04')
    S=(2*F('8.04')*F('.036')*F('.694')/4+F(1,10**6))/F('.499')**2
    assert S<F('.404') and F('.64')*F('1.38')/2-F('.001')-S>F('.03')
    assert F('.152')+F('.84501')<F('.999')
    nu=F(1,10**8);d=10*nu
    assert 2*(F('.5')-F('.076')-2*F('.155')+nu)<F('.076')+F('.155')-nu
    assert d+2*nu<F(1,10**6)
    print('4096 upper numerator',total,'smooth upper x1e10',ceil(T*10**10),
          'sieve loss upper x1e10',ceil(S*10**10),'PASS')

def scaled(j):
    X=1<<j;L=1<<(j//2-2)
    c=Counter();check=Counter()
    for ell in fk.primes_upto(2*L):
        if ell<=max(5,L):continue
        for v in range(1,X//(15*ell)+1,2):
            D=15*v;M=D*ell;p=2*M+1
            if not X<p<=2*X or not fk.is_inert(p):continue
            c['start']+=1;check[v%2]+=1
            h,g=[fk.order(t,p) for t in (9,25)]
            if lcm(h,g)!=M or 15%(M//h) or 15%(M//g):continue
            c['orders']+=1
            q=max(fac(D));r=D//q
            if q>=ell or q<=5:continue
            c['top']+=1
            if q**200<=X**31:continue
            c['cut']+=1
            if max(fac(r))**1000*X>q**1000:continue
            c['gap']+=1
            if min(h,g)**2>p*ell**2:c['axes']+=1
    assert check[1]==c['start'] and c['gap']>0
    if j<=20:
        allp=sum(sum(L<s<=2*L for s in fac(p//2)) for p in fk.inert_primes(X+1,2*X) if p//2%15==0)
        assert allp==c['start']
    print('scaled',j,*(c[k] for k in ('start','orders','top','cut','gap','axes')))

def pick(q,r,n,used):
    # A low equation of the form 3 x = 5 c y (mod r), c a unit mod r/15.
    bag=defaultdict(list)
    D=q*r
    for ell in fk.primes_upto(400000):
        if ell<=q or ell in used:continue
        M=D*ell;p=2*M+1
        if not fk.is_inert(p):continue
        if pow(9,M//3,p)!=1 or pow(25,M//5,p)!=1:continue
        if (fk.order(9,p),fk.order(25,p))!=(M//3,M//5):continue
        c,=[c for c in range(1,r//15) if pow(9,5*c*(M//r),p)==pow(25,3*(M//r),p)]
        assert gcd(c,r)==1
        bag[c].append((p,ell))
        if len(bag[c])==n:
            used.update(l for _,l in bag[c])
            return c,bag[c]
    raise ValueError((q,r,n))

def checkfield(q,r,t,c,p,ell,Z):
    D=q*r;M=D*ell
    A=pow(3,crt(1,2*D,0,ell),p)
    B=pow(5,crt(1,2*r,0,q*ell),p)*pow(3,crt(0,2*r*ell,t,q),p)%p
    for old,new,d in zip((3,5),(A,B),(3,5)):
        assert pow(old,M,p)==pow(new,M,p)
        assert pow(old,M//r,p)==pow(new,M//r,p)
        assert fk.order(new**2%p,p)==D//d
    assert pow(3,M//q,p)==pow(A,M//q,p)
    Z['changed5']+=int(pow(5,M//q,p)!=pow(B,M//q,p))
    assert pow(A,t*(2*M//q),p)==pow(B,2*M//q,p)
    assert pow(A,M,p)==p-1
    # Directly evaluate all D solutions of the congruences and one neighbour each.
    path=set()
    for i in range(D):
        x=crt(5*c*i,r,t*i,q)
        y=crt(3*i,r,i,q)
        x=x%D;y=y%D
        path.add((x,y))
        x=crt(x,D,1,2);y=crt(y,D,0,2)
        val=pow(A,x,p)
        assert (val+pow(B,y,p))%p==0 and (val+pow(B,y+2,p))%p!=0
    assert len(path)==D
    Z['hits']+=D;Z['labels']+=1
    for u,v in product(range(-12,13),repeat=2):
        if gcd(u,v)!=1:continue
        e=r//gcd(r,3*u+5*c*v)*(q//gcd(q,u+t*v))
        assert fk.order(pow(A,2*u,p)*pow(B,2*v,p)%p,p)==e
        Z['mixed']+=1
        Z['missq']+=int(e%q!=0)

def lattice():
    grids=checks=ties=0
    for r in (9,15,25,45,75,225,315,675,1125):
        for a,b in ((1,0),(0,1),(1,1),(1,4),(3,5),(3,10),(5,-6)):
            if gcd(a,b,r)!=1:continue
            for m in divisors(r):
                grids+=1
                sums=[0]*29
                for x,y in product(range(-28,29),repeat=2):
                    if gcd(x,y)==1 and (a*x+b*y)%m==0:sums[max(abs(x),abs(y))]+=1
                count=0
                for T in range(1,29):
                    count+=sums[T]
                    assert (count-4)*m<=8*T*T
                    ties+=int((count-4)*m==8*T*T)
                    checks+=1
    print('direction lattices',grids,checks,ties,'PASS')

def panel():
    used=set();Z=Counter()
    for q in (7,11):
        tabs=[]
        for r,n in ((225,4),(675,3),(1125,3)):
            c,places=pick(q,r,n,used)
            print('group',q,r,c,'ell',*(l for p,l in places))
            for t,(p,ell) in enumerate(places,1):checkfield(q,r,t,c,p,ell,Z)
            tabs.append((r,c,n))
        R=lcm(*(r for r,c,n in tabs))
        sets=[]
        for r,c,n in tabs:
            B={((5*c*i)%r+x,(3*i)%r+y) for i in range(r)
               for x,y in product(range(0,R,r),repeat=2)}
            assert len(B)*r==R*R
            for B2,(r2,_,_) in zip(sets,tabs):
                assert len(B & B2)*lcm(r,r2)<=R*R
                Z['pairs']+=1
            sets.append(B)
        counts=Counter(tuple(i for i,B in enumerate(sets) if z in B) for z in set.union(*sets))
        tops=[{(t*y%q,y) for y in range(q)} for t in range(1,q)]
        for left in product(*(range(n+1) for _,_,n in tabs)):
            val=0
            for pattern,size in counts.items():
                U=set()
                for i in pattern:
                    for t in range(left[i]):U.update(tops[t])
                val+=size*len(U)**2
            actual=F(val,R**2*q**4)
            lower=sum(F(n*n,4*q*q*r)*(1-2*F(n-left[i],n)-
                     sum(F(gcd(r,r2),r2) for k,(r2,_,_) in enumerate(tabs) if i!=k and left[k]))
                     for i,(r,c,n) in enumerate(tabs) if left[i])
            assert actual>=lower
            Z['panels']+=1;Z['positive']+=int(lower>0)
    assert Z['positive'] and Z['missq']
    print('panel and heights',*sorted(Z.items()),'PASS')

if __name__=='__main__':
    constants()
    for j in range(18,27,2):scaled(j)
    lattice()
    panel()
