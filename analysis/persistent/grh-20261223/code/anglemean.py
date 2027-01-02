"""Here: python3 -I -B -S code/anglemean.py"""
from math import gcd,lcm,prod,isqrt
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,logbounds,expbounds
ln2,hi2=logbounds(2)
def constants():
    assert F('.69')<ln2<hi2<F('.694')
    assert 39*ln2>27 and 3/(2*ln2)<F('2.2')
    assert F('1.415')**2>2
    assert F('2.415')*(F('2.02')*(3+logbounds(30)[1]/27)+F('.70')/27)<16
    a=F(1);c=0
    for p in fk.primes_upto(149)[1:]:
        a*=F(p,p-1)
        assert a<=2*logbounds(p)[0]
        c+=1
    assert expbounds(F(5))[1]<149 and expbounds(F('1.25'))[1]<4
    assert (F(1,16)+F('3.2')/(8*ln2))*logbounds(7)[1]<F('1.3')
    assert 2*(F(5,4)+F('2.6')+4)<24*ln2
    assert 1+F('.61')/logbounds(3)[0]<2
    assert 1+6/ln2<12 and 3*6+12<2*2**6
    assert F(40,3)*F('1.36')*(F(1,27)+F(1,2))<10
    assert F('1.4')/2**20<F('.00000134')
    assert F(40*96,3)/(25*F('.69')*2**30)<F('.00000007')
    assert F('.199991944954742')+F('.00000141')==F('.199993354954742')
    print('constants and base Euler product up to 149, odd primes',c,'PASS')
@lru_cache(None)
def phi(v):
    return prod((p-1)*p**(a-1) for p,a in fac(v).items())
def sieve():
    rows=cells=rough=0
    for n in (1,3,5,9,15,35,105,11*13*17,3**4*5**2*29):
        for Y in (2,3,4,7,10,14,31,55):
            S=[v for v in range(1,Y+1,2) if all(a==1 for a in fac(v).values())]
            def g(a):return F(phi(n),phi(n*a))
            h={v:prod((g(p)/(1-g(p)) for p in fac(v)),start=F(1)) for v in S}
            H=sum(h.values())
            w={a:(-1)**len(fac(a))*sum(b for v,b in h.items() if v%a==0)/(g(a)*H) for a in S}
            assert w[1]==1 and max(map(abs,w.values()))<=1
            assert H>=sum(F(1,v) for v in range(1,Y+1,2))
            assert sum(w[a]*w[b]*g(lcm(a,b)) for a in S for b in S)*H==1
            for k in range(1,1000,2):
                if all(p>Y for p in fac(k)):
                    assert sum(w[a] for a in S if k%a==0)**2==1
                    rough+=1
            rows+=1;cells+=len(S)**2
    print('sieve rows, ordered terms, rough samples',rows,cells,rough,'PASS')

def subgroups():
    count=total=0
    for e in range(1,38,2):
        for d in divisors(e):
            pts=[(a,b) for a in range(e) if d*a%e==0 for b in range(e) if d*b%e==0]
            assert len(pts)==d*d
            for x in range(e):
                for y in range(e):
                    assert sum((a*x+b*y)%e==0 for a,b in pts)==d*gcd(d,x,y)
                    count+=1;total+=len(pts)
    print('subgroups, point checks',count,total,'PASS')
def projections():
    labels=indices=cells=fixed=high=0
    for p in fk.inert_primes(6,10000):
        h,g=fk.periods(p)
        D=lcm(h,g); M=(p-1)//2; C=M//D
        gen=next(x for x in range(2,p) if pow(x,M,p)==1 and all(pow(x,M//a,p)!=1 for a in fac(M)))
        # Enumerate the finite square group in order, without assuming either base generates it.
        x=1
        for i in range(M):
            if x==9%p:r=i
            if x==25%p:s=i
            x=x*gen%p
        assert x==1 and C==gcd(r,s,M)
        labels+=1
        for u in divisors(C):
            indices+=1;n=M//u
            e=1
            for ell,a in [(1,0)]+sorted(fac(n).items()):
                e*=ell**a
                assert gcd(e,n//e)==1
                d=e//gcd(e,r//u,s//u)
                assert d==gcd(e,D)
                # Test all the exponents by direct modular exponentiation.
                assert pow(9,2*M*d//(e*u),p)==1==pow(25,2*M*d//(e*u),p)
                for t in fac(d):
                    assert pow(9,2*M*d//(e*u*t),p)!=1 or pow(25,2*M*d//(e*u*t),p)!=1
                cells+=1;high+=a>1
                if p<=307:
                    for c in ((0,0),(0,1),(1,0),(1,1)):
                        for i,j in fk.fibre(p,c,0):
                            assert (r//u*(2*i+c[0])-s//u*(2*j+c[1]))%e==0
                            fixed+=1
    print('primes, u, initial pieces, high powers, fibrekit hits',labels,indices,cells,high,fixed,'PASS')
def distortions():
    rows=active=charges=0
    for p in fk.inert_primes(6,310):
        h,g=fk.periods(p);D=lcm(h,g)
        if D<=1:continue
        blocks=[a**b for a,b in sorted(fac(D).items())]
        for c in ((0,0),(0,1),(1,0),(1,1)):
            zeros=set(fk.fibre(p,c,0))
            lines={(i,j) for i in range(D) for j in range(D) if (i%h,j%g) in zeros}
            assert len(lines) in (0,D)
            if not lines:continue
            active+=1
            def law(i,j,Q,stopped):
                # Each block has sum of density factors 4*b^2 for each fixed past.
                a=0;t=1
                for b in blocks:
                    if b>Q or Q%b:break
                    z=((i%b)*b+(j%b)+a)%(b*b)
                    t*=4 if stopped and b==blocks[-1] else 4+int(z<b*b//2)-int(z>b*b//2)
                    a=(a+3*i%b+7*j%b)**2
                return t
            cost=sum(law(i,j,D,True) for i,j in lines)
            for k in range(len(blocks)+1):
                d=prod(blocks[:k]);q=D//d
                pr={(i%d,j%d) for i,j in lines}
                assert len(pr)==d
                pay=sum(law(i,j,d,d==D) for i,j in pr)
                assert cost*d<=D*2**(len(blocks)-k)*pay*4**(len(blocks)-k)
                assert sum(law(i,j,d,d==D) for i in range(d) for j in range(d))==4**k*d*d
                rows+=1;charges+=len(pr)
    print('distorted examples, nonempty fibres, projected points',rows,active,charges,'PASS')

def bands():
    # H=log(N). Small artificial A,h0 exercise the cutoff, independently of (478).
    runs=late=power=0
    for N,A,k0 in ((6561,4,2),(19683,3,3),(4096,3,2),(625,4,2)):
        Y=next(y for y in range(1,30) if y**A==N)
        for n in range(1,N+1,2):
            f=fac(n);h=k0
            while True:
                e=prod(p**a for p,a in f.items() if p**h<=N)
                if e<=Y:break
                h+=1
            w=e
            if h>k0:
                late+=1
                for p in sorted(f):
                    if p**h>N and p**(h-1)<=N:
                        for _ in range(f[p]):
                            if w*p>Y:break
                            w*=p
                        if w*p>Y:break
                assert w**(h-1)*N>Y**(h-1)
                assert all(p**(h-1)<=N for p in fac(w))
                power+=gcd(w//e,n//w)>1
            assert n%w==0 and w<=Y and all(p**h>N for p in fac(n//w))
            assert prod(p**a for p,a in fac(w).items() if p**h<=N)==e
            runs+=1
    print('cutoffs, later h, repeated boundary primes',runs,late,power,'PASS')
def shape():
    # Abstract moving-divisor implication. Check the two alternatives by
    # searching all admissible divisors, with integer thresholds.
    hits=heavy=near=total=0
    for n in range(3,18001,2):
        D=divisors(n)
        a=max(d for d in D if d*d<=n);b=n//a
        for Z in (3,7):
            s=prod(p**e for p,e in fac(n).items() if p<=Z)
            for T in (2,5,13):
                U=isqrt(n*T)*Z*T+Z*T
                total+=1
                if any(u<=U and u*u>=T*n for u in D):hits+=1;continue
                if b<=U:
                    assert b<a*T and s<T
                    near+=1
                else:
                    assert b>1 and min(fac(b))*a>=b
                    m=sum(fac(b).values())
                    assert U**(2*m-1)<n**m
                    heavy+=1
    print('factor shapes, paid, near, large',total,hits,near,heavy,'PASS')

def cl(n):return (n-1).bit_length()
def table():
    print('L,A,R, lambda up, delta at full up, b_A down, m=1, m<=2, m<=3, full down x1e6')
    for L in (33,34,35,36,40,44,48,50,54,60,64,72,80,96,128,224,256,512,1024,4096):
        A=L-10-cl(L);R=L-2*cl(L);J=2**L
        assert A>=6 and R>=2 and F(5,6)*F('.69')*J>=2*A*A
        nu=F(2*A+1,A*A)
        a=(F(1,2)-nu-F(2*L,J))/(3-nu)
        w=F(20+2*A*A+30*2**A+2*cl(A)+L+2*cl(L+1),J)
        b=F(R*(31+3*L+2*cl(R))+(2**R-1)*L,J*(R-1));v=F(1,R-1)
        assert w<=b+v/5
        top=min((2*a-b)/(1+v),(F(1,2)-b-F(3,2)*w-F(1,A**2))/(F(3,2)+v))
        cells=[]
        for m in (2,3,4,None):
            c=top if m is None else min(top,(F(2*m-1,2)-(2*m-1)*b)/(3*m-1+(2*m-1)*v))
            c=F(int(c*10**6),10**6);h=b+v*c
            assert c>=F(1,5) and c+h<=2*a<F(1,3)
            assert F(1,2)-F(3,2)*c-h-w/2>=F(1,A**2)+w
            if m:assert F(1,2)-c-h<=m*(1-3*c-2*h)
            cells.append(int(c*10**6))
        print(L,A,R,-int((-w*10**6)//1),-int((-(b+top*v)*10**6)//1),int(a*10**6),*cells)

if __name__=='__main__':
    constants();sieve();subgroups();projections();distortions();bands();shape();table()
