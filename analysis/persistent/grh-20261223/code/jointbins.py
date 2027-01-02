"""Here: python3 -I -B -S code/jointbins.py | cmp - code/receipts/jointbins.txt"""
from fractions import Fraction as R
from math import ceil,prod
from itertools import combinations_with_replacement,product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from productsieve import characters

def charges():
    step=R(1,10000)
    S=R('.028')
    assert step*280==S
    eta=R(1,10**6)
    assert 32*R(1,2**18*200)<R('0.000001')
    assert (1+30*eta)*(1+5*eta)/R('.24999')<R('4.001')
    assert (1+eta)*(1+R('1e-6'))**2<R("1.0001")
    assert 1/(1-eta/2)<1+eta
    assert 1+2*eta<1+5*eta
    assert R("48.3")*eta**2*2/R(".416")**2<eta
    assert 1-R('.49991')-4*S>R('.3191')
    assert 280*step*4<R('.1808')
    assert R('.0549')+R('.445')==R('.4999')
    # Total mass for q< X^.25 is never discarded after the T restriction.
    assert R('.25')+R('.191')<R('.4448')
    assert R('.4448')-R('.0001')-R('.0001')-R('.00001')>R('.4445')
    assert R('.191')-R('.0001')-R('.00001')>R('.19')
    assert R("6.31")*R("1.5")*4/10**5<R('.001')
    assert R("6.31")*R(".0000000011")/R('.0001')<R('.0001')
    W=R('6.31')*R('.02801')**4/prod(R('.19')-i*S for i in range(4))
    assert W<R('.009')
    # Ceil at each node.  For the integral sum use separate upward grid.
    D=10**18
    F=[D]*4446
    for dep in range(5):
        B=0
        for i in range(2500,5001):
            d=max(0,4445-i-1)
            B+=ceil(R(4001*F[d],1000*i))
        print("depth",dep,"x1e18",B)
        if dep==4:
            assert B<959*D//1000
            break
        G=[D]*len(F)
        w=280*D
        for d in range(281,len(F)):
            G[d]=min(D,ceil(R(10001*w,10000*d)))
            w+=F[d]-F[d-280]
        F=G
    assert (1-eta)*(1-3*eta)-R('.96')-R('.012')*(1+eta)>R('.027')
    assert R('.027')/19>R('.001')
    print("smooth x1e18",ceil(W*D),"survival >.027 PASS")

def enumerate_bounds():
    # On small instances compute the full ordered tree with *distinct* labels.
    steps=cases=active=0
    def rec(x,u,d,h):
        nonlocal steps
        steps+=1
        if not h or d<=5:return R(1)
        v=sum(R(s,d)*rec(x[:i]+x[i+1:],u[:i]+u[i+1:],d-u[i],h-1)
              for i,s in enumerate(x))
        if sum(x)>d:assert v>=1
        return v
    for r in range(1,7):
        for bins in combinations_with_replacement(range(1,6),r):
            x=[R(4*z-((i+z)%4),4) for i,z in enumerate(bins)]
            for d in set([1,6,8,11,15,19,22,sum(bins)-1]):
                v=rec(x,list(bins),d,4)
                cases+=1
                active+=sum(x)>d
                if sum(x)>d:assert v>=1
    print("tree",cases,steps,active,"PASS")
def boxes():
    # Character expansion for 4 to 8 coordinates with an odd last variable.
    counts=0;hits=0;box=0
    for m in [5,7,11,13,17,19]:
        for k in range(5):
            xs=([3,5,7],[11,13],[17,19,23],*([[5,7]]*k),[9,11,13])
            y=list(product(*xs))
            for a in [1,2,3]:
                v=sum((6*a*prod(r)+1)%m==0 for r in y)
                scaled=([a*z for z in xs[0]],*xs[1:])
                counts+=characters(m,scaled,v)
                hits+=v
            box+=len(y)
    print("boxes",box,counts,hits,"PASS")
if __name__=="__main__":
    charges()
    enumerate_bounds()
    boxes()
