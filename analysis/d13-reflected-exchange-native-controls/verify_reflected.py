from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile
import sys

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
verify=root/"verify_joint_controls.py"
if verify.is_file():
    ns=run_path(str(verify))
else:
    with ZipFile(sys.argv[2]) as z:
        code=compile(z.read("verify_joint_controls.py"),"verify_joint_controls.py","exec")
    ns={}
    exec(code,ns)
A,B,C,S,E,F,I,P,Q,atoms,plus,ref,component,data=(
    ns[k] for k in "A B C S E F I P Q atoms plus ref component data".split())
m=22610
A0=A//C
V=isqrt(2*B*B+25)
H=26*(V-B)
pivot=16*13*73*P*Q
menu=atoms[:44]
free=prod(q**c for q,c in menu)
base=ref//gcd(ref,pivot*free)
ob,rem=divmod(A0,pivot*free*base)
assert not rem and len(atoms[44:])==124
assert all(c==1 for _,c in atoms[44:])

def band(D,B):
    j=isqrt(B)
    w=j*j+52*D
    r=isqrt(w)
    return (r+(r*r<w)-j+25)//26,(r+j)//26

def controls(origin,targets):
    ell,j1,j2,k,i1,i2,anchor,tag0,sg0,_,_=origin
    d=component(j1,plus[:19])*component(j2,plus[19:])*3**ell
    t,rem=divmod(S,d)
    assert not rem and pow(d,76,Q)==pow(S*pow(13,-1,Q),38,Q)
    h,e,f,g=anchor
    assert (h,f,g)==(3,0,0)
    a=base*13*2**h*73**e*component(i1,menu[:22])*component(i2,menu[22:])*3**k
    b,rem=divmod(A,a)
    assert not rem and b%13 and a%P and a%Q and b%P==b%Q==0
    L,R=band(A,H-(13*d-t)**2)
    assert L<=a<=R and 13*L<b<13*R

    # Pure reflected line and the exact bracket containing every height slot.
    k0=m-k
    core=13*b//3**k0
    assert core%3 and core*3**k0==13*b
    assert core*3**(k0-16)<L and R<core*3**(k0+15)
    pure=[]
    for j in range(k0-16,min(m,k0+16)):
        u=core*3**j
        if L<=u<=R:
            v,rem=divmod(A,u)
            assert not rem
            N=169*(u*u+d*d)+v*v+t*t
            pure.append((j,(3*v*d+2*S)%13,(N-26*27)%128,
                         N%P in (26,P-26),N%Q in (26,Q-26)))
    assert pure=={
        0:[(22597,0,32,False,False),(22598,12,64,False,False)],
        m:[(22581,10,32,False,False)],
    }[ell]
    print("PURE",tag0,pure)

    results=[]
    for e,k,i,j,sp,sq,tag,fail,digest in targets:
        u=ob*13*2*73**e*P*Q*component(i,menu[:22])*component(j,menu[22:])*3**k
        v,rem=divmod(A,u)
        assert not rem and u%(3**(k+1)) and (u&-u)==2
        assert all(u%p==0 and u%p**2 and v%p for p in (P,Q))
        assert L<=u<=R
        # Exact counts of changed coordinates, including the full outside block.
        changed=0
        outside=0
        for z,(q,c) in enumerate(atoms):
            def exp(n):
                j=0
                while n%q==0:
                    n//=q
                    j+=1
                return j
            e0,e1=exp(a),exp(u)
            assert max(e0,e1)<=c
            if z>=44:
                assert e0+e1==1
                outside+=1
            changed+=e0!=e1
        assert outside==124
        LL,RR=v-13*u,t-13*d
        x,xr=divmod(3*LL+2*RR,26)
        y,yr=divmod(3*RR-2*LL,26)
        assert xr==yr==0 and (6*x-4*y,4*x+6*y)==(LL,RR)
        U=B+2*(x*x+y*y)
        assert 26*U==169*(u*u+d*d)+v*v+t*t and (U%64,U%3)==(27,2)
        assert B<U<=V and (U%P,U%Q)==(sp%P,sq%Q)
        assert U%2**32==tag and sha256(format(U,"x").encode()).hexdigest()==digest
        def mul(x,y,r,s):
            return 2*(x*r-y*s),2*(x*s+y*r)
        G=mul(x,y,x+3*u+2*d,y-2*u+3*d)
        K=mul(x+3*u,y-2*u,x+2*d,y+3*d)
        assert sum(t*t for t in G)==U*U-B*B and sum(t*t for t in K)==U*U-C*C
        assert tuple(r-s for s,r in zip(G,K))==(24*u*d,10*u*d)
        rows=[]
        for j,p in enumerate(F,1):
            rr=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
            if all(r and (r%p==0)==bool((i&j).bit_count()%2) for i,r in enumerate(rr,1)):
                rows.append(p)
        assert rows==[P,Q]
        failed=tuple((i,p) for i,e in enumerate(E,1) for p in I if pow(U,2,p)==pow(3,e,p))
        assert failed==fail
        val=25+U*U
        H0=25+B*B
        assert H0<val<=2*H0
        print("REFLECTED",ell,k,tag,changed,10**18*val//H0,failed)
        results.append(val)
    return results

cases=[
    [(1,22574,5014334,4167332,1,-1,1244307355,(),
      "7da0f8a4243a1f343970e1d8f3321e96a2eb1edc14182f90f2f037e301084b84"),
     (1,22550,3873560,3901382,-1,1,3338330203,(),
      "b3c2ca3ce7f3807cd8b0bd15948cb62b29844d934ba8ebc9fafa7235b8725ca5"),
     (0,22544,2128757,2092472,-1,-1,35198491,((1,11),(5,11)),
      "054588265e2d2458dadb5a8879cd6c8fb94ad8bd800226b937cf9e986e8f84ea")],
    [(0,22575,4862042,1668502,1,-1,4023907163,(),
      "2a244431103615a3dd573fb7ee155d8ff743a743f4c3cae985b08340d887e429"),
     (1,22594,579793,2622423,1,1,839576731,((3,23),),
      "8d484371b80eee8625791f54ff00dfe4062fc8c2ca58d8f70f7c57e0692580b9")],
]
assert len({n for o,t in zip(data[-2:],cases) for n in controls(o,t)})==5
