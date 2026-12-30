"""Here: python3 -I -B -S code/pasttrace.py | cmp - code/receipts/pasttrace.txt"""
from collections import defaultdict
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loglo,loghi,ehi

def constants():
    def atan_lo(t,n):
        return sum((-1)**j*t**(2*j+1)/(2*j+1) for j in range(n))
    a=atan_lo(F(3,4),16)
    pl=4*(atan_lo(F(1,2),12)+atan_lo(F(1,3),12))
    ph=4*(atan_lo(F(1,2),13)+atan_lo(F(1,3),13))
    assert 3<pl<ph<F('3.142')
    assert 2*a/ph-F(160,1024)/pl>F('.35')
    assert ph/(128*(1-F(1,16*1024)))<F('.1')
    assert loglo(16)>F('2.5')
    assert 2*ehi(-3)<1
    assert (F(2,3)-F('.01'))/(2*ph)>F(1,16)
    assert 2*2*F(2,1024)**5/5<F('.01')
    # Bounds in (3082),(3083). Use U<=B, log(B K0)<=sqrt(L)/1024.
    L=1024**2
    assert 2*9*1024<2**15
    assert loghi(2**15)+1+loghi(L)<L/2
    assert (64*1024*(4*9+1)+1)<2**25
    assert loghi(32*1024)+1<L
    assert loghi(128*96*1024*3)+3+loghi(L)/2<3*L
    assert 4+loghi(15*101**2)<101
    assert F(2,3)+2<4
    tau_min=1024*2*(4+loglo(30))
    n_min=int(64*tau_min*(8+loglo(32*tau_min)))
    assert n_min>20_000_000 and 8*n_min**2>3*10**15
    print("N lower bound",n_min,"dense bytes >=",8*n_min**2)
    print("arc mass, tail, kernel and first-layer bounds PASS")

def spline(tau,k,x):
    n=2*k
    return sum((-1)**j*comb(n,j)*max(0,x+(n-2*j)*tau)**(n-1)
               for j in range(n+1))/((2*tau)**n*factorial(n-1))
def splines():
    checks=0
    for k in [3,4,7,13,32]:
        for tau in (1024,2**30):
            for i in range(17):
                a=F(i,8)
                v=spline(tau,k,a)
                assert v==spline(tau,k,-a) and (16*tau*v)**2*k>=1 and v<=F(1,tau)
                checks+=1
            assert spline(tau,k,F(2*tau*k))==0
            assert spline(tau,k,F(2*tau*k+1))==0
    print("exact kernel comparisons",checks,"PASS")

def add(*ls):
    z=defaultdict(F)
    for a in ls:
        for i,b in a.items():z[i]+=b
    return {i:b for i,b in z.items() if b}
def mul(*ls):
    v={0:F(1)}
    for a in ls:
        z=defaultdict(F)
        for i,b in v.items():
            for j,c in a.items():z[i+j]+=b*c
        v=z
    return dict(v)
def star(a):
    return {-i:b for i,b in a.items()}
def ct(*ls):
    return mul(*ls).get(0,0)
def fit(w,n):
    T=mul(w,w)
    m=[[T.get(j-i,F()) for i in range(1,n+1)]+[-T.get(j,F())] for j in range(1,n+1)]
    for i in range(n):
        r=m[i];a=r[i];assert a>0
        r[:]=[b/a for b in r]
        for j in range(n):
            if j==i:continue
            a=m[j][i]
            m[j]=[b-a*c for b,c in zip(m[j],r)]
    Q={0:F(1),**{j+1:v[-1] for j,v in enumerate(m)}}
    E=mul(T,Q)
    assert all(not E.get(j,0) for j in range(1,n+1))
    q=ct(E,star(Q))
    assert q>=min(w.get(0,F()),F(1,16**6))**2
    return Q,q

def toy():
    # Exact circle models for (3077)-(3079). V is a nonnegative
    # Laurent polynomial on the circle. They do not model an L function.
    solves=checks=improved=0
    P={0:F(7,13),1:F(12),3:F(4,5),33:F(5,21)}
    L={0:F(1),1:F(-1)}
    for k in (3,5,7):
        for a in (F(1,2),F(-1,4),F(4,5)):
            A=mul(*([{0:F(1),1:a}]*(k-1)))
            V=mul(A,star(A))
            U=128
            w=add(mul(V,L,star(L),{0:F(1,16*U)}),{0:F(1,16**(k-1))})
            last=None
            for n in (0,2,5,12):
                Q,v=fit(w,n);solves+=1
                assert v>=F(1,16**(2*k-2))
                if last is not None:
                    assert v<=last
                    improved+=int(v<last)
                last=v
                assert ct(L,L,Q,P)==P[0]
                for s in range(1,9):
                    S=mul(V,{s:F(1,2),-s:F(1,2)})
                    J=add(P,mul({0:-1},S))
                    pred=ct(L,L,Q,J)
                    assert (P[0]-pred)**2<=(16*U)**2*v
                    checks+=1
    print("synthetic Toeplitz systems",solves,"strict decreases",improved,
          "causal comparisons",checks,"PASS")
if __name__=='__main__':constants();splines();toy()
