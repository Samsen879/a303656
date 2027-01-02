"""Here: python3 -I -B -S code/joint_zeros.py"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from residue import S,tag,d,rng,fac,ds,mu,fk

def sgn(N):
    return (-1 if N%3==1 else 1,1 if N%5 in (1,4) else -1)

def test():
    nz=0
    for p in fk.inert_primes(7,250000):
        D=lcm(*fk.periods(p))
        assert all(pow(k,D,p)==a%p for k,a in zip((3,5),sgn(p)))
        nz+=1
    print('zero signs',nz)
    # All three arms and the signed Mobius inversion, with rational proxies.
    t={(5,3**3):F(2),(7,15):F(1,2),(13,7):F(1,2),(17,1):F(1,4),
        (19,1):F(1,5),(23,7):F(1,4),(3,1):F(1,5),(7,9):F(1,2)}
    assert rng(t)<1
    stats=Counter()
    out=defaultdict(list);P=Counter();model=Counter();R=Counter()
    split=defaultdict(dict);actual={}
    for M in range(17,512,2):
        N=2*M+1
        l=F((N**1024).bit_length()-1,1024)
        w={j:1-abs(l-j) for j in range(6,10) if abs(l-j)<1}
        L=F(33,25)*prod(F(p-1,p-2) for p in fac(M))
        if fk.is_prime(N):actual[M]=fk.periods(N)
        for u in ds(M):
            for v in ds(M):
                test=int(M in actual and pow(9,M//u,N)==pow(25,M//v,N)==1)
                noise=F((-1)**(u//3+v//5),N**6)
                Z=l*test-L/(u*v)
                Y=Z+noise
                assert round((Y+L/(u*v))/l)==test
                split[M][u,v]=Z,Y
                h=M//u;g=M//v;D=lcm(h,g)
                sig=gcd(M,3),gcd(u,3),gcd(v,3)
                z=L*prod((1-F(1,p)) for p in fac(h))*prod((1-F(1,p)) for p in fac(g))/(u*v)
                G=F(D,max(h,g))
                val=F()
                if 64<N<512 and D>1:val=d(D)*G*S(t,D)
                for j,f in w.items():
                    P[j,sig]+=f*z;model[j,sig]+=f*z*val/l
                    if actual.get(M)==(h,g):R[j,sig]+=l*f
                out[M].append((u,v,sig,w,l,z,val))
                stats['shapes']+=1
                if val:stats['positive']+=1
    B={k:model[k]/P[k] for k in P}
    print('shapes',dict(stats),'classes',len(B),'primes',len(actual))
    for c in fk.CLASSES:
        x=F();y=F();z=F();a=F();err=F();neg=pos=0
        for M,rows in out.items():
            N=2*M+1
            x1,x2=sgn(N)
            active=x1**c[0]*x2**c[1]==-1
            k=Counter()
            for u,v,sig,w,l,b,val in rows:
                h=M//u;g=M//v;D=lcm(h,g)
                # Toy removals and clipping; no early bridge prefix in this table.
                bcap=1 if active else F(1,1+D%5)
                found=min(val,5*d(D)*bcap) if val and N%7!=1 else F()
                W=found-l*sum(B[j,sig]*f for j,f in w.items())
                if actual.get(M)==(h,g):x+=found
                a+=b*(val-found)/l
                for s in ds(h):
                    if mu(s):
                        for r in ds(g):k[u*s,v*r]+=mu(s)*mu(r)*W/l
            neg+=sum(v<0 for v in k.values());pos+=sum(v>0 for v in k.values())
            for pair,w in k.items():
                U,V=split[M][pair]
                y+=w*U;z+=w*V;err+=abs(w)/N**6
        x-=sum(R[k]*B[k] for k in P)
        assert a>=0 and x==y-a and abs(x-z+a)<=err and neg and pos
        print('c',c,'positive/negative',pos,neg,'gap %.10g noise <= %.4g'%(float(a),float(err)))
if __name__=='__main__':test()
