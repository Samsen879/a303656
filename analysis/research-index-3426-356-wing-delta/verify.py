#!/usr/bin/env python3
"""Exact frozen-period and frontier controls for the #239 -> #356 handoff."""
from ast import Assign, Name, literal_eval, parse
from hashlib import sha1
from math import isqrt, lcm, prod
from pathlib import Path
import json
import sys

PINS = {
    "scope.json": "4718551148af962e13109d518466c05e8936218b",
    "support.py": "db61e51d8921dc0e15c2a1ebabf70244533aa815",
    "frontier.py": "e8d3fafe8003cef51f9deb2be6321adaced17204",
}

def checked(root, name):
    data = (root/name).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == PINS[name], name
    return data

def factors(n):
    out = {}
    d = 2
    while d*d <= n:
        while n%d == 0:
            out[d] = out.get(d,0)+1
            n //= d
        d += 1
    if n>1:
        out[n] = 1
    return out

def order(b, m, k):
    for q in factors(k):
        while k%q == 0 and pow(b,k//q,m) == 1:
            k //= q
    assert pow(b,k,m) == 1
    assert all(pow(b,k//q,m)!=1 for q in factors(k))
    return k

def row(p):
    assert p>=5 and all(p%d for d in range(2,isqrt(p)+1))
    m = p if p%4==3 else p*p
    phi = (p-1)*(m//p)
    ax = order(9,m,phi)
    by = 1 if p==5 else order(5**18,m,phi)
    joint = factors(lcm(ax,by))
    q = max(joint, default=1)
    return (m,ax,by,q,joint.get(q,0))

def h(q, Y):
    e = 1
    while 2*q**(e+1)<=Y:
        e += 1
    return e

def smooth(n, bound):
    for d in range(2,bound+1):
        while n%d==0:
            n //= d
    return n==1

def literal(m, x, y):
    return (pow(9,x,m)+pow(5,18*y,m))%m

def main(root):
    scope=json.loads(checked(root,"scope.json"))
    support=checked(root,"support.py").decode()
    checked(root,"frontier.py")
    names={"Y","P0","Q0"}
    env={node.targets[0].id:literal_eval(node.value) for node in parse(support).body
         if isinstance(node,Assign) and len(node.targets)==1
         and isinstance(node.targets[0],Name) and node.targets[0].id in names}
    P,Q,Y=(env[k] for k in ("P0","Q0","Y"))
    assert Y==5_000_000 and smooth(P,101) and smooth(Q,101)
    panel=scope["physical_rows"]["fixed_panel"]
    assert len(panel)==len(set(panel))==68
    assert scope["physical_rows"]["covered"]==348499
    assert scope["finite_wings"]["qualifier"]["condition"]=="q > 101 and p < 2*q^(e+1)"
    reads={p:row(p) for p in panel}
    assert all(P%a==Q%b==0 for _,a,b,_,_ in reads.values())
    assert {p:r[1:3] for p,r in reads.items() if r[1]%2==0 or r[2]%2==0}=={
        53:(1378,1378),89:(3916,1958),101:(5050,2525)}
    odd_P=P
    while odd_P%2==0:
        odd_P //= 2
    assert literal(89**2,0,Q)==literal(89**2,P,Q)==2
    odd_only=literal(89**2,odd_P,Q)
    assert odd_only!=2
    assert max(r[3] for r in reads.values())==101
    assert reads[223]==(223,111,37,37,1)
    for p,expected in ((5,(25,10,1,5,1)),(29,(841,406,203,29,1))):
        actual=row(p)
        assert actual==expected and P%actual[1]==Q%actual[2]==0
    assert pow(5,18,25)==0

    q=163
    retained,old,wing=54443,478243,6854803
    R,A,B=map(row,(retained,old,wing))
    assert (R,A,B)==((54443,27221,27221,167,1),
                    (478243,26569,26569,163,2),
                    (6854803,3427401,1142467,163,2))
    assert h(q,Y)==h(R[3],Y)==2
    assert R[3]**2<=retained<=Y and q*q<=old<=Y
    assert R[4]<h(R[3],Y) and A[4]>=h(q,Y)
    assert Y<wing<2*q**(B[4]+1) and B[3]>101
    assert all(p==1+2*t*q*q for p,t in ((old,9),(wing,129)))
    assert 2*R[3]*q<=Y<2*R[3]*q*q

    # Preserve the actual frozen parent, retained example and all
    # lower coordinates in the two depth-two rows.
    sx=lcm(P,R[1],A[1]//q,B[1]//q)
    sy=lcm(Q,R[2],A[2]//q,B[2]//q)
    assert sx//P==sy//Q==27221
    assert sx%q==sy%q==0 and sx%(q*q)!=0 and sy%(q*q)!=0
    assert pow(9,q*sx,A[0])==pow(9,q*sx,B[0])==1
    assert pow(9,sx,A[0])!=1 and pow(9,sx,B[0])!=1
    assert pow(9,sx,R[0])==pow(5,18*sy,R[0])==1
    too_low=literal(retained,sx//q,sy)
    assert too_low==19185 and literal(retained,0,sy)==2

    digits=[tuple(literal(p,u*sx,sy) for p in (retained,old,wing,223)) for u in range(3)]
    assert digits==[(2,396183,2368762,2),(2,360367,4473752,2),
                    (2,462681,3690824,2)]
    targets=(19185,396183,4473752,0)
    moduli=(retained,old,wing,223)
    modulus=prod(moduli)
    n=sum(target*(modulus//m)*pow(modulus//m,-1,m)
          for target,m in zip(targets,moduli))%modulus
    assert tuple(n%m for m in moduli)==targets
    assert tuple(tuple(i for i,(a,b) in enumerate(zip(point,targets)) if a==b)
                 for point in digits)==((1,),(2,),())
    print("PASS 68 exact physical periods in P0,Q0; added 223=(111,37); joint 5/29 periodic")
    print("PASS split row 89 rejects an odd-only period; literal values 2 ->",odd_only)
    print("PASS q=163 depth 2: retained 54443, released 478243, above-cutoff qualified 6854803")
    print("PASS correct digit 2 avoids four named targets; lower-step mutation hits 54443 at 19185")
    print("phase (0,0), CRT target representative:",n)

if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit("usage: python3 -I -B verify.py STAGED_INPUTS")
    main(Path(sys.argv[1]).resolve())
