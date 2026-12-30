"""Here after PAIRFLOW §5: python3 -I -B -S code/pairmove.py"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import ceil
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radiallevels import fk
S=2**128
@cache
def primes(e):return tuple(fk.primes_upto((1<<e)-1))
def up(z,p):return (z+p-1)//p
@cache
def energy(x,y,e,mark=0,offset=0):
    M=x+(e-6)*y//12
    if mark:M=M*mark+offset
    # Under a faster policy, update the degree on EVERY success.
    a=[S]+[0]*M;tot=0
    for p in primes(e)[1:]:
        if p<=31:
            lo=int(p==3)
            T=16 if p==3 else 8 if p<11 else 4
            b=[0]*(M+1)
            for k in range(lo,T+1):
                t=F(4,3*p**k)*(1 if k==T else F(p-1,p)) if k else 1-F(4,3*p)
                d=(k+1-lo).bit_length()-1 if not mark else ((k+1-lo)**mark-1).bit_length()
                for m,v in enumerate(a):
                    b[min(M,m+d)]+=up(v*t.numerator,t.denominator)
            a=b
            continue
        t=x+(p.bit_length()-6)*y//12
        if mark:t=t*mark+offset
        b=[0]*(M+1)
        tot+=sum(a[t:])
        if mark:
            assert 1<=t<=M
            for m,v in enumerate(a):
                r=1+(m>=t)
                b[m]+=up(v*(p-r),p)
                if p<=251:
                    b[min(M,m+mark)]+=up(v*r*(p-1),p*p)
                    b[min(M,m+(3**mark-1).bit_length())]+=up(v*r,p*p)
                else:b[min(M,m+mark)]+=up(v*r,p)
            a=b
            continue
        assert 1<=t<=M
        # Upper numerator for the probability of each degree; no cancellation.
        b=[0]*(M+1)
        for m,v in enumerate(a):
            r=1+(m>=t)
            b[m]+=up(v*(p-r),p)
            b[min(M,m+1)]+=up(v*r,p)
        a=b
    assert 0<=sum(a)-up(4*S,9)<10000000
    return F(tot,4*S)
def read(kind,k,root):
    p=Path(root)/(kind+'_'+k+'.csv')
    h,*rows,end=p.read_text().splitlines()
    assert h.startswith(kind+','+k.replace('_',',')+',')
    J,u,H,*_ = map(int,k.split('_'))
    ps=primes(H)
    assert int(h.split(',')[-2])==len(ps)-25
    j=25;tot=0
    for row in rows:
        a,b,t,A,w,v=row.split(',')
        a,b,t=map(int,(a,b,t))
        A,w,v=map(lambda t:F(float.fromhex(t)),(A,w,v))
        assert j<len(ps) and ps[j]==a and a<=b and (a**u).bit_length()==(b**u).bit_length()==t+1
        old=j
        while j<len(ps) and ps[j]<=b:j+=1
        assert ps[j-1]==b and 0<w<=F(j-old,a*a)
        assert v>=tot and v<=tot+A*w
        tot=v
    assert j==len(ps)and end.startswith('end,')and tot==F(float.fromhex(end.split(',')[1]))
    return int(tot*10**18),len(rows)
def run(root,keys):
    print('static',*read('pairfloor','40_8_24',root))
    for k in keys:
        J,u,H,x,y,e=map(int,k.split('_'))
        o=energy(x,y,e)
        print(k,ceil(o*10**18),*read('pairmove',k,root))
if __name__=='__main__':
    if len(sys.argv)>1:run('.work',sys.argv[1:])
    else:run('code/receipts',['40_4_20_'+a for a in ['5_9_13','6_8_14','7_6_16','8_5_16','8_7_16','9_7_16','10_7_16']]+['40_8_24_6_8_14'])
