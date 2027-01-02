"""Here: python3 -I -B -S code/primecut.py | cmp - code/receipts/primecut.txt"""
from bisect import bisect_right
from functools import cache,lru_cache
from fractions import Fraction as F
from collections import Counter
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shortedge import top,parts,table,missing,row,G,S,out
from charged import fk
from shortcheck import constants
pr=fk.primes_upto(17000)[1:]
assert pr[0]==3 and pr[-1]>2**14 and G==120 and S==1<<120
@cache
def smallest(u):
    t=1
    for k,p in enumerate(pr):
        t*=p
        if t>2**(2*u):return k
@cache
def prodbits(i):
    # Product of the i-1 primes strictly after p, measured in eighths of a bit.
    a=[]
    for k,p in enumerate(pr):
        if p>=2**14:break
        assert k+i<=len(pr)
        t=prod(pr[k+1:k+i])
        a.append((t**8).bit_length())
    assert sorted(a)==a
    return a
@lru_cache(180000)
def layer(u,i,delta):
    if i<=1:return 8*u
    h=top(delta,i-1)
    if h>112:return min(h,8*u)
    b=bisect_right(prodbits(i),delta)
    if b<=smallest(u):return 0
    p=pr[b-1]
    return min(h,(p**8).bit_length(),8*u)
@lru_cache(68000)
def short(H,u):
    A=B=E=0
    delta=top(8*(H-2*u*G),G)
    assert H>2*u*G and 22<=u<=44
    for i in range(100):
        h=layer(u,i,delta)
        if not h:break
        assert 42<=h<=352
        t=u-top(h,8)
        a,b,c,d,m=table()[h]
        x=a[t]-c[u];w=b[t]-d[u];z=m[u]
        if i>1 and i*h>delta+8:
            v,r,e=missing(h,i,delta,u)
            x-=v-r;w-=r;z-=e
        assert min(x,w,z)>=0
        A+=(x+w)<<max(1,i);B+=(x+2*w)<<max(1,i)
        E+=min(1000*z,269*S)<<max(1,i)
    else:raise AssertionError
    return A,B,E
def check():
    constants()
    a=prod(1-(1-F(p,3*(p-1)))/p for p in pr if p<=31)*F(31,60)
    for u in range(22,45):
        b=a+F(5,3)**10*F('1.36')*(1+F('0.693148')*u/2)/2**(u+1)
        assert b<F('.269')
        k=smallest(u)
        assert prod(pr[:k])<2**(2*u)<prod(pr[:k+1]) and k>=11
def single(j,k):
    l=j*G//6-1815+15*k
    h=l+15
    assert 226<=j<320 and 0<=k<80 and h<=G*j//6
    return row(j,l,h,44,floor=22,component=short)
def main():
    check()
    ctr=Counter()
    for j in range(226,320):
        a=[];b=[]
        for k in range(80):
            x,u=single(j,k)
            a.append(x);b.append(u);ctr[u]+=1
        print('price',j,*a,flush=True)
        print('depth',j,*b,flush=True)
    print('totals',sorted(ctr.items()))
if __name__=='__main__':main()
