"""Here: bash code/localninth.sh && cmp .work/localninth.txt code/receipts/localninth.txt"""
from math import isqrt,prod,ceil
from fractions import Fraction as F
from subprocess import check_output
N=1<<20
def primes():
    s=bytearray(N)
    for i in range(2,isqrt(N-1)+1):
        if not s[i]:s[i*i::i]=b'\1'*((N-1-i*i)//i+1)
    return [p for p in range(3,N,2) if not s[p]]
def r(n,a,k):
    # ceil of 2^n / a^(1/2^k)
    t=(1<<(n*(1<<k)))-1
    b=t//a
    for _ in range(k):b=isqrt(b)
    b+=1
    assert (b-1)**(1<<k)*a<=t<b**(1<<k)*a
    return b
def grid(pr,base):
    scale=1<<128
    x=scale
    for p in pr:
        v=r(80,p**(11 if base else 3),3 if base else 1)
        b=3**9 if p<=31 else 1
        a=4**9 if p<=31 else 512
        u=b*((1<<80)-v)
        x=(x*(u+a*v)+u-1)//u
    return F(x,scale)
def local(P,K):
    t=''.join(f'{p} {(p**K).bit_length()-1} {r(50,p**3,1)}\n' for p in P)
    out=check_output(['.work/localninth',str(K)],input=t,text=True).strip()
    k,n,last,T,M,i=map(int,out.split())
    assert (k,n,last)==(K,len(P),P[-1]) and 0<M<T and 0<i<=400*K
    print('dp K n last mass peak end',out)
    return F(M,1<<28)
def check():
    ps=primes()
    assert len(ps)==82024 and ps[9]==31
    A=ps[:10];B=[p for p in ps if 31<p<=4096];C=[p for p in ps if p>4096]
    assert len(B)==553 and A+B+C==ps
    # Whole residue blocks after the last multiple of 2310 below N.
    n=N//2310*2310
    e=F(512*480,1)*F(N,N-1)*(F(1,n*isqrt(n))+F(2,2310*isqrt(n)))
    assert e<1
    small,tail=grid(A,False),grid(C,False)/(1-e)
    high=grid(B,True)/(1<<50)
    print('small tail high up x1e6',*(ceil(y*10**6) for y in (small,tail,high)))
    for K in (512,1024):
        R=local(B,K)
        bound=small*(1+tail*(R+high)/512)
        assert bound<1<<28 and (K<1024 or bound<250000000)
        print('local up',ceil(bound),'ratio 2^28 up x1e9',ceil(bound*10**9/(1<<28)))
if __name__=='__main__':check()
