"""Here: python3 -I -B -S code/curveproof.py"""
from fractions import Fraction as F
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from curve import fk,mask,R
from allowold import phi,reward
rng=Random(303656)
Q=149;K=F(1,40000)
primes=[p for p in fk.primes_upto(Q) if p>97]
w0=F(5,4)
w={q:(F(2) if q<127 else w0) for q in primes}
curve={p:F(y,1000) for p,y in zip(primes,(1000,0,663,294,859,1000,0,0,0,985))}
labels=nodes=active=0
def sample(c):
    global labels,active
    ans=[]
    for _ in range(4):
        z=rng.randrange(R);Y=rng.randrange(90,160)
        a=F(rng.randrange(1,510),rng.choice((3,6,15,19)))
        rem=K;cost=0;beta=F(1)
        for p in reversed(primes):
            v=1-F(2,p)
            rem=v*rem+w[p]*int(not mask(z*p,c,R))/(w0*p*p)
            cost=v*cost+w[p]*curve[p]/(w0*p*p)
            beta=min(beta,rem/cost)
        labels+=1;active+=int(beta>0)
        ans.append((z,Y,a,beta))
    return ans
def step(i,c,tab):
    global nodes
    if i==len(primes):
        t=sum(v[2] for v in tab)
        return 0,0,K*t*min(w0*t,2*Q)
    nodes+=1
    p=primes[i];v=w[p]
    x=y=t=F(0)
    for z,Y,a,b in tab:
        if p>=Y:
            x+=a/p;y+=a*mask(z*p,c,R)/p;t+=curve[p]*b*a/p
    r=1+F(rng.randrange(7),6)
    h=1-1/r;B=F(rng.randrange(15),131);s=F(rng.randrange(6),5)
    P=r/p*rng.choice((1,F(4,5),F(1,3)))
    left=reward(y+B,v,s,h)
    right=reward(x+B,v,s,h)-(t*phi(v*x)/(v*x) if x else 0)
    a=step(i+1,c,tab);b=step(i+1,c,sample(c))
    return [d+(1-P)*m+P*n for d,m,n in zip((left,right,0),a,b)]
for c in (1,2,3):
    for i in range(4):
        x,y,z=step(0,c,sample(c))
        assert x<=y+z
print('trees rounds nodes labels beta>0',12,len(primes),nodes,labels,active,'PASS')
