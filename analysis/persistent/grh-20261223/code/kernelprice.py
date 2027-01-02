"""From here: python3 -I -B -S code/kernelprice.py table"""
from fractions import Fraction as F
from math import isqrt,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds

H=80
S=1<<H
# t=m/128. The complete list is used in the finite union.
ms=(10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,32,36,40,44,48,56,64,72,80,96,112,128)
P=fk.primes_upto(65536)[1:]
assert len(P)==6541 and P[0]==3
def up(a,b):
    return (a+b-1)//b
def mul(a,b):
    return up(a*b,S)
def sqr(a):
    return isqrt(a*S-1)+1
def power(a,b):
    y=S
    while b:
        if b&1:y=mul(y,a)
        a=mul(a,a)
        b>>=1
    return y
def seed(p):
    a=up(S,p)
    half=sqr(a)
    for _ in range(7):
        a=sqr(a)
    assert (a**128)*p>=S**128 and half**2*p>=S*S
    return (p,half,a)
def K0(p):
    return 24 if p<101 else 8 if p<1024 else 3
def local(p,h,root,m,K=0):
    # B is an upper bound for S*p^(-m/128).
    B=power(root,m)
    assert 0<B<S and B*p>=S
    I=up(4*S,3) if p<=31 else 2*S
    if not K:K=K0(p)
    D=[I]
    for _ in range(K):
        D.append(mul(D[-1],B))
    L=up(D[-1]*(S+h),S-h)
    c=mul(mul(I,I),power(B,2*K-1))*S*S
    div=p*B
    M=p*S-B
    ds=D[K-1:0:-1]
    def check(lam):
        if lam<=L:return False
        z=up(c,M*(lam-L))
        for d in ds:
            rem=lam-d-z
            if rem<=0:return False
            z=up(S*(lam*z+d*(z+d)),div*rem)
        return lam>=S+z
    lo=1<<28
    hi=lo+1
    # Absolute resolution 2^-28.
    while not check(hi<<(H-28)):
        lo,hi=hi,(1<<28)+2*(hi-(1<<28))
        assert hi<=16<<28
    while lo+1<hi:
        mid=(lo+hi)//2
        if check(mid<<(H-28)):hi=mid
        else:lo=mid
    v=hi<<(H-28)
    assert check(v)
    return v
def tail(m):
    # (121) on each interval [2^e, 2^(e+1)], then geometric.
    _,y,z=seed(2)
    w=sqr(y)
    v=power(z,m)
    assert v<S
    d=e=g=S
    result=0
    for b in range(1,1025):
        d=mul(d,y);e=mul(e,w);g=mul(g,v)
        if b<16:continue
        l=up(2*g*(S+d),S-d)
        assert l<S
        a=up(4*32769*g*(100*S+162*e),32768*100*b*(S-l))
        result+=a if b<1024 else up(a*S,S-v)
    return result
def table():
    assert len(ms)==len(set(ms))==32
    print('m,product_up_log2_x256,tail_up_log2_x256,cost_log2_x256')
    V=[seed(p) for p in P]
    for m in ms:
        T=S
        for a in V:
            T=mul(T,local(*a,m))
        b=(T**256).bit_length()-256*H
        e=up(256*tail(m)*10**8,69314718*S)
        assert logbounds(2)[0]>F(69314718,10**8)
        print(m,b,e,b+e,sep=',',flush=True)
if __name__=='__main__':
    assert sys.argv[1:]==['table']
    table()
