# python3 -I -B -S code/skew_powers.py
"""Rational specialization, full cosets at small powers, and uniform packet costs."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rank_lift import vector,syl,rank_int,direct,act,mul,raised,val,norm
from square_lift import moments
from skew import basis,dot,dirs,divisors,fk
C=Counter()

def Q(u):return F(9)**u[0]*F(25)**u[1]

def basic(P,x):
    a=vector(mul(P,act(P,2)),x)
    q=lcm(*(v.denominator for v in a));a=[int(v*q) for v in a]
    r=rank_int(syl(a))
    if max(map(abs,a)).bit_length()<=128:assert r==len(a)-2+direct(a)
    return r

def drop():
    # Specializations with an actual shared X root and independent vertical loss.
    for d,u in ((1,0),(3,2),(5,3),(9,2),(15,4),(21,8)):
        w,v=basis(1,u,d)
        x,y=Q(v),Q(w)  # rank_lift eliminates Y
        for j in (1,2,3,5):
            a,b=x**j,y**j
            A=a*a-a;B=b*b-b
            v0=[B,-A,b*A-a*B];q=lcm(*(t.denominator for t in v0))
            r,s,t=[int(q*i) for i in v0]
            G={(1,0):r,(0,1):s,(0,0):t}
            assert val(G,a,b)==val(G,a*a,b*b)==0 and val(G,a**4,b**4)
            P=G
            assert basic(P,a)<basic(P,x**(10*j))
            C['rank drops']+=1
            # Contents depending only on the specialized axis.
            T={(0,0):1}
            for h in range(1,j+1):
                z=x**h;T=mul(T,{(1,0):z.denominator,(0,0):-z.numerator})
            h=max(x.numerator,x.denominator)
            assert all(not val(T,x**i,0) for i in range(1,j+1))
            assert val(T,x**(j+1),0) and norm(T)>=h**(j*(j+1)//2)
            C['height sums']+=1

def full():
    # True kernels and artificial high powers. Mixed sign exponents are retained.
    packets=defaultdict(list)
    for p in fk.inert_primes(7,30000):
        D=lcm(*fk.periods(p))
        if D>77:continue
        a,b=next((a,b) for a,b in dirs(D) if pow(9,b,p)==pow(25,a,p))
        for d in divisors(D):
            u,v=next((u,v) for u,v in dirs(d) if (a*v-b*u)%d==0)
            A,B=basis(u,v,d)
            S,T=dot(A,(a,b)),dot(B,(a,b))
            assert gcd(S,T,D)==d
            e=D//d
            if e>19:continue
            x,y=Q(A),Q(B)
            for f in (1,2):
                if f==2 and e*p>240:continue
                n=e*p**(f-1);q=p**f
                # A single short basis binomial, artificially scaled for f>1.
                h,k=basis(S//d,T//d,e)[0]
                h*=p**(f-1);k*=p**(f-1)
                assert (S*h+T*k)%(d*n)==0
                assert (x**h*y**k-1).numerator%q==0
                Z={(max(h,0),max(k,0)):1,(max(-h,0),max(-k,0)):-1}
                for m in (1,2,3):
                    P=raised(Z,m)
                    for j in set((1,2,3,5,n)):
                        for r in (1,2):
                            F0=act(P,r)
                            moments(F0,m,lambda i,l: ((i*S+l*T)//d)%n)
                            if n<=20:
                                W=val(F0,x**j,y**j)
                                assert W and W.numerator%q**m==0
                            mod=q**m
                            X=pow(x.numerator*pow(x.denominator,-1,mod),j,mod)
                            Y=pow(y.numerator*pow(y.denominator,-1,mod),j,mod)
                            assert val(F0,X,Y)%mod==0
                            C['rational powers']+=1
                            C['nonunit j']+=int(gcd(j,n)>1)
                            C['prime powers']+=int(f>1)
            packets[d,u,v].append((p,e))
    for (d,u,v),group in packets.items():
        for Z in range(3):
            weights=[1+(p+Z)%3 for p,n in group]
            V=sum(n*m*m for m,(p,n) in zip(weights,group))
            assert prod(p**m for m,(p,n) in zip(weights,group)) < 2**(1000*isqrt(d*V))
            C['families']+=1
            C['mixed']+=int(len(group)>1)

def bounds():
    for N in (1,3,7,20,2203,10**12,2**500-1):
        l=(16*N-1).bit_length()
        assert l<=4*N
        for M in set((1,isqrt(N))):
            for r in (1,2,17,N,10**30):
                for s in (r,r*N,2*r*N,r*N//2):
                    if s<r:continue
                    d=(r*s+1)//2
                    if s>=r*N:
                        assert (6*r*N)**2<=72*d*N
                        C['axis']+=1
                        continue
                    A=isqrt(64*N*s//r);B=isqrt(64*N*r//s)
                    V=(A+1)*(B+1)
                    assert 64*N<V<=81*N and 8<=B<=A<=8*N
                    assert 1+2*(V-1).bit_length()+M*l<=6*M*l
                    assert 8*A*(5+2*l+12*M*l)<=200*A*M*l
                    # j-1 and uniform height bounds raised to integer powers.
                    J=isqrt(200*A*M*l//s)
                    assert s*(J+1)*(J+2)>200*A*M*l
                    assert J**4*d<=50**4*M*M*l*l*N
                    assert (12*(A*r+B*s)+6*(A+B))**2<=600**2*N*d
                    assert (6*M*l)**4<=12**4*M*M*l*l*d*N**3
                    C['rectangles']+=1
    for H in (10**6,10**15,10**36):
        L=12040*H.bit_length()+4
        for d in (1,isqrt(H),H,H**2):
            for q in (1,3,11,H,3*H*H):
                y=F(q*d,8*H*L)
                X=4*10**10*d/y**2+16*10**20*d*(5*L)**2/y**4
                assert X*y**2<=10**26*d*(1+F(H*H*L**4,d*d))
                C['weak estimates']+=1

if __name__=='__main__':
    drop();full();bounds();print(C)
