"""Here: python3 -I -B -S code/stopcheck.py
Independently test stopped paths, ramp integrals and two-coordinate pricing.
"""
import sys
from pathlib import Path
from math import prod
from bisect import bisect_right
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jointcut import family
from stopping import fk,box,credit,top,S
from gapcost import shape,apply,holes,table
def paths():
    total=cnt=last=drop=0
    for p,u,H in family():
        R=prod(p);Y=1<<u
        k=0
        while R>Y*Y:
            R//=p[k];k+=1
        start=[1]
        for v in p[k:]:start+=[w*v for w in start if w*v<=Y]
        pref=[1]
        for v in p[:k]:pref.append(pref[-1]*v)
        stack=[(w,k,1+int(w*Y<R)) for w in start]
        while stack:
            d,m,a=stack.pop()
            if m and p[m-1]*d<=Y:
                stack.extend([(d,m-1,a),(d*p[m-1],m-1,a)])
                continue
            total+=1
            z=2
            for i in range(1,m+1):
                if i==k and a==1:
                    drop+=1
                    continue
                assert p[i-1]*d>Y and d*pref[i]*Y<1<<H
                assert d%p[i-1] and (p[i-1]**i)*d*Y<1<<H
                cnt+=1;last+=i==k;z+=1<<i
            assert z>=a*(1<<m)
    assert min(last,drop)>0
    print('leaves',total,'witnesses',cnt,'final used',last,'final not required',drop,'PASS',flush=True)
def intervals():
    P=fk.primes_upto(1<<18)
    p8=[p**8 for p in P]
    mass=[0];lg=[0];mix=[0]
    for p in P:
        v=top(S,p-1)
        k=(p**128).bit_length()-1
        mass.append(mass[-1]+v);lg.append(lg[-1]+k);mix.append(mix[-1]+k*v)
    n=0;w=0
    for y in range(4,18):
        for a in (1<<y,5<<(y-2),(1<<(y+1))-1):
            i=bisect_right(P,a);l=(a**128).bit_length()
            for c in range(1,8*(17-y)+1):
                t=bisect_right(p8,(a**8)<<c)
                x,b,z,d=box(y,c)
                q=F('3.15')+F('.027')*F(c,8)
                assert mass[t]-mass[i]<=x and q*(t-i)*S<=b*a
                assert (mass[t]-mass[i])*(16*c+l)-mix[t]+mix[i]<=128*z
                assert q*S*((t-i)*(16*c+l)-lg[t]+lg[i])<=128*d*a
                n+=1;w+=t-i
    print('box and integrated box',n,'prime appearances',w,'PASS',flush=True)
def costs():
    rows=[]
    for d in range(3,2**16,2):
        F=fk.factorize(d)
        if max(F)>=1<<12 or any(v>1 for v in F.values()):continue
        rows.append((d,max(F),2**200//prod((p-1)*(3 if p<=31 else 1) for p in F)))
    n=hits=saved=0
    for b in range(6,13):
        for u in range(13,17):
            for i in range(1,5):
                for delta in sorted({max(1,(i-1)*b),i*b-2,i*b+1}):
                    h=8*b;t=u-b;K=8
                    A,B,L,R,M=table()[h]
                    p,r=apply(b,i,8*delta,u,K,h)
                    # Apply full exclusion and discounts directly to a positive real subset.
                    a=top(19*S,20);c=top(19*S,40)
                    val=[];steps=iter(shape(b,i,delta,K,h))
                    nxt=next(steps,None)
                    for y in range(b):
                        v,w=credit(b,i,8*delta,y,K)
                        a=min(a,v);c=min(c,w)
                        val.append((a,c))
                        if nxt and y==nxt[0]:nxt=next(steps,None)
                    assert not nxt
                    x=z=0
                    for d,P,g in rows:
                        if not ((1<<t)<d<(1<<u) and P<1<<b and d*P**i<1<<(u+delta)):continue
                        v,w=val[u-d.bit_length()]
                        x+=g*v;z+=g*(w if d%3 else v)
                    err=min(top(848*S,1000*K),top(315*M[u],100*K))
                    assert x<=(p-err)<<200 and z<=(r-err)<<200
                    hits+=bool(i>=2 and holes(h,i,delta*8,u))
                    saved+=a<top(19*S,20)
                    n+=1
    print('two-coordinate prices',n,'nonempty exclusions',hits,'discounts',saved,'PASS')
if __name__=='__main__':
    paths();intervals();costs()
