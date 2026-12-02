"""Compute the dyadic cluster with linear Hensel steps and a norm determinant."""
from pathlib import Path

env={}
pin=Path("sources/2046/rank7_theta_trace_corestriction.py")
exec(pin.read_text().split("assert sha256")[0],env)
t,G,J=env["t"],env["G"],env["J"]
def ev(a,x):
    z=0
    for c in reversed(a): z=z*x+c
    return z

def divide(a,b,m):
    w=[n%m for n in a]+[0]*max(0,len(b)-1-len(a))
    d=len(b)-1
    q=[0]*(len(w)-d)
    for j in range(len(w)-1,d-1,-1):
        q[j-d]=u=w[j]%m
        for i,c in enumerate(b[:-1]):
            w[j-d+i]-=u*c
    return q,[n%m for n in w[:d]]

def mul(a,b):
    w=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): w[i+j]+=u*v
    return w

def profile(a):
    assert a
    v=(a&-a).bit_length()-1
    return (v,(a>>v)%8)

D,s=20,52
P=[0,2420,484,242,0,484,363,D]
P[0]=s*s-ev(P,t)
assert ev(P,t)==s*s and s==52
assert P[0]%121==11 and all(c%11==0 for c in P[1:-1]) and D%11
assert [c%4 for c in P]==[3,0,0,2,0,0,3,0]  # -(1+X^3)^2.
base=[1,0,1]
B=base[:]
for j in range(1,19):
    m=2**j
    Q,R=divide(P,B,2*m)
    assert all(r%m==0 for r in R)
    Q=divide(Q,base,2)[1]
    # Units of F_2[X]/((X+1)^2) are self-inverse.
    assert divide(mul(Q,Q),base,2)[1]==[1,0]
    E=divide(mul([x//m for x in R],Q),base,2)[1]
    for i in range(2): B[i]+=m*E[i]
    assert divide(P,B,2*m)[1]==[0,0]
assert B==[105429,48122,1] and [x%4 for x in B]==[1,2,1]
N=2**19
Jx=[0]
for a in reversed(J):
    Jx=mul(Jx,[-t,1])
    Jx[0]+=a
H=mul([t,-1],mul(G,Jx))
left=divide(H,B,N)[1]
right=divide([0]+left,B,N)[1]
det=(left[0]*right[1]-left[1]*right[0])%N
assert profile(det)==(8,3)
print("nonmonic numerator, cluster factor",B,"norm profile",profile(det))
xs=(t+3*2**6,t+3*2**8)
fields=[(profile((t-a)*ev(G,a)*ev(J,a-t)),a%4) for a in xs]
assert fields==[((8,1),1),((10,1),1)]
print("actual local ordinates",fields)
