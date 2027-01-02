"""Here: bash code/dyadic.sh"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from center_tables import load,fk
from complement import ehi
J=112
S=2**224
def div(a,b):return (a+b-1)//b

def verify():
    # Python reconstruction with a literal sum over the shifts in the
    # large blocks, and no lookup tables for powers of two.
    h,rows=load('.work/dyadic_small.csv')
    Q,u,L,ct,scale,x,K,y,m=h
    assert (Q,u,L,ct,scale,K,m)==(65536,3,9,6541,S,32,J)
    a=[S]+[0]*(2*u*L);tot=[0]*(L+1);large=tot.copy()
    for p in fk.primes_upto(Q):
        if p==2:continue
        b=(p**u).bit_length()
        def H(t,b):
            w=[div(t[0],p-1)]
            for i in range(1,len(t)):
                w.append(div(t[max(0,i-b)]+w[max(0,i-b)],p))
            return w
        v=H(a,b);w=H(v,b)
        for l in range(L+1):
            tot[l]+=(4 if p<=31 else 3)*w[l*2*u]
        g=H([x+2*z for x,z in zip(a,v)],2*b)
        a=[x+(div((2*z+m)*4,3) if p<=31 else (2*z+m)*2) for x,z,m in zip(a,v,g)]
    assert a[0]==x
    a=a[::u]
    for k in range(16,K):
        z=F((1000,841,708,595)[k%4],1000*2**(k//4))
        coeff=[0]
        exp=[S]
        for j in range(1,J+1):
            s=sum(div(S,2**(k*(max(j-r,r)-1))) for r in range(j+1))
            coeff.append(ceil(2*(1+F('1.62')*z)*s/k))
            exp.append(div(sum(i*coeff[i]*exp[j-i] for i in range(1,j+1)),j*S))
        a=[div(sum(x*a[max(0,i-(k+1)*j)] for j,x in enumerate(exp)),S)+div(32*a[0],4**(J+1))
                for i in range(len(a))]
        p=2**k
        def prim(t):
            w=[div(p*t[0],p-1)]
            for i in range(1,len(t)):w.append(t[i]+div(w[max(0,i-k-1)],p))
            return w
        t=prim(prim(a))
        for l in range(L+1):
            large[l]+=ceil(3*t[max(0,2*l-2*(k+1))]*(F('.722')+F('1.53')*z)/(k*p))
    assert a[0]==y and [list(r) for r in zip(tot,large)]==rows
    print("independent small grid and 16 blocks",ct,"odd primes PASS")
def constants():
    for i,x in enumerate((1000,841,708,595)):
        assert F(x,1000)**4*2**i>=1
    H=2**16
    def raw(w):
        # 2*sum_{a,b >=0, a+b>0} w^(a+b)/H^(max(a,b)-1)
        return 2*H*((1+F(2*w,H-w))/(1-F(w*w,H))-1)
    assert ehi(raw(4)*(1+F('1.62')/16)/16)<32
    assert raw(1)*(1+F('1.62')/16)<7
    assert (F('.722')+F('1.53')/16)/(1-F(1,H))**2<1
    for K in (32,96,240):
        r=F(1,2)*(1+F(1,K))**7
        assert r<1 and (F(K,K-1)**7)/(1-r)<4
    print("block activation, exp tail, final geometric factor PASS")
def bounds():
    h,rows=load("code/receipts/dyadic.csv")
    Q,u,L,ct,scale,x,K,y,m=h
    assert (Q,u,L,ct,scale,K,m)==(262144,16,800,22999,S,240,J)
    t=F(4*y,S*K*2**K)
    return [F(v+w,3*S)+t for v,w in rows]
if __name__=='__main__':
    constants();verify()
    s=bounds()
    assert all(x>=y for x,y in zip(s,s[1:]))
    for l,v in ((37,".884927"),(80,".085862"),(120,".009979"),(160,".001079"),
            (200,".00010922"),(240,".00001119"),(300,"3.948e-7"),
            (400,"1.889e-9"),(600,"9.616e-14"),(800,"1.157e-17")):
        assert s[l]<F(v)
    for l in (37,80,100,120,140,160,180,200,220,240,280,300,320,360,400,440,480,520,560,600,640,680,720,760,800):
        print(l,float(s[l]))
