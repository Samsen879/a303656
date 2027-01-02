"""Here: python3 -I -B -S code/credit.py | cmp - code/receipts/credit.txt"""
from pathlib import Path
from fractions import Fraction as F
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from allowold import reward,phi
from pairedsift import fk,mask
rng=Random(303656)
Q=149
qq=[p for p in fk.primes_upto(Q) if p>97]
K=F(1,40000)
w1=F(3,2)
eta=F(3,5)
nodes=tests=without=nonzero=0
def sample(c):
    # Arbitrary records, lower bounds from exact minima on this shorter range.
    global tests,nonzero
    tab=[]
    for _ in range(4):
        z=rng.randrange(15015)
        Y=rng.randrange(80,172)
        a=F(rng.randrange(1,380),rng.choice([2,8,25,40]))
        rem=K;den=0;beta=F(1)
        for q in qq[::-1]:
            v=1-F(2,q)
            rem=v*rem+F(1-mask(z*q,c,15015),q*q)
            den=v*den+F(1,q*q)
            beta=min(beta,rem/den)
        gamma=max(eta,(2-F(7,16)-beta)/F(3,2))
        nonzero+=beta>0
        tests+=1
        tab.append((z,Y,a,beta,gamma))
    return tab
def branch(c,table,i):
    global nodes
    if i==len(qq):
        A=sum(t[2] for t in table)
        return F(0),F(0),K*A*min(w1*A,2*Q)
    q=qq[i]
    nodes+=1
    X=Z=T=Y=F(0)
    for z,b,a,t,g in table:
        if q>=b:
            X+=a/q;Z+=a*mask(z*q,c,15015)/q;T+=a*t/q;Y+=a*g/q
    w=1+F(i+1,2*len(qq))
    r=1+F(rng.randrange(5),4)
    h=1-1/r;s=F(rng.randrange(8),7);B=F(rng.randrange(13),119)
    jump=r/q*rng.choice((F(1),F(3,4)))
    left=reward(Z+B,w,s,h)
    right=reward(X+B,w,s,h)-(T*phi(w*X)/(w*X) if X else 0)
    assert right<=reward(Y+B/eta,w,s,h*eta)
    x,y,z=branch(c,table,i+1)
    p,t,u=branch(c,sample(c),i+1)
    return (left+(1-jump)*x+jump*p,right+(1-jump)*y+jump*t,(1-jump)*z+jump*u)
for i in range(9):
    c=i%3+1
    x,y,z=branch(c,sample(c),0)
    assert x<=y+z
    without+=x>y
print('trials rounds nodes records beta>0 terminal-needed',9,len(qq),nodes,tests,nonzero,without,'PASS')
# A label entering only in the last round, with no jumps.
z=9
assert mask(z*Q,2,15015)
rem=K;den=0;beta=F(1)
for q in qq[::-1]:
    rem=(1-F(2,q))*rem+F(1-mask(z*q,2,15015),q*q)
    den=(1-F(2,q))*den+F(1,q*q)
    beta=min(beta,rem/den)
u=F(1,Q*Q)
assert (1-beta)*u < u <= (1-beta)*u+K
print('last only Q,beta,K',Q,beta,K,'terminal needed PASS')
