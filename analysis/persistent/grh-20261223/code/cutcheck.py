"""Here: python3 -I -B -S code/cutcheck.py
Check a positive subset of real coefficients against the exclusion from virtual boxes.
"""
import sys
from pathlib import Path
from random import Random
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cutmass import table,S,loss,missing,Tight,Edge,G,top
from intervalmass import R,fk,value
from intervalcheck import uend
def compare():
    A=[[] for _ in range(13)]
    for d in range(1,2**18,2):
        F=fk.factorize(d)
        if any(x>1 for x in F.values()):continue
        k=max(F,default=1)
        if k>=1<<12:continue
        v=2**200//prod((p-1)*(3 if p<=31 else 1) for p in F)
        A[k.bit_length()].append((d,k,v))
    n=0;cnt=0
    for h in range(6,13):
        rows=[z for r in A[:h+1] for z in r]
        for u in range(12,19):
            t=u-h
            for i in (2,3,4):
                for delta in ((i-1)*h,(i-1)*h+1,i*h-2):
                    if delta<=0:continue
                    x=w=m=0
                    for d,p,g in rows:
                        if d>=1<<u:continue
                        if d>=1<<t and d*p**i < 1<<(u+delta+1):
                            x+=g
                            if d%3==0:w+=g
                        if d<1<<t or d*p**i < 1<<(u+delta+1):m+=g*d
                    a,b,c=value(8*h,t,u)
                    z,y,e=missing(8*h,i,delta*8,u)
                    assert z>=y>=0 and m<=(c-e)<<(80+u)
                    assert x<=(a-z)<<80 and w<=(b-y)<<80
                    n+=1;cnt+=z>0
    print('joint virtual boxes',n,'nonzero exclusions',cnt,'PASS',flush=True)
def rows():
    V=Tight()
    rng=Random(1364)
    n=cnt=steps=0
    for i in range(4096):
        j=rng.randrange(224,768)
        l=rng.randrange(4*G,20*j-1815-60)
        h=l+30
        H1=j*G-l; H0=j*G-h
        v=min((H0-1)//(2*G),(j//2)-((3*h+G-1)//G)-10)
        if v<36:continue
        u=rng.randrange(max(36,v-6),v+1)
        b=rng.choice([0,18,22,24,26,28,32,36,40,44,48,56,64])
        k=rng.randrange(1,257)
        for r in [V,V.base]:
            p,q=Edge.one(r,H0,H1,u,b,k)
            a,c=r.one(H0,H1,u,b,k)
            assert a<=p and c<=q and 0<=c<=a
            n+=1;cnt+=a<p or c<q
        steps+=1
    assert table()[512][0][0]<256*S and loss>=2+2*2200*256
    print('parameters',steps,'columns',n,'improved',cnt,'PASS')
if __name__=='__main__':compare();rows()
