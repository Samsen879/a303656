#!/usr/bin/env python3
"""Audit fixed-U D13 chart entry and one open p3-only routing row."""
from argparse import ArgumentParser
from ast import Assign, Call, Constant, Name, parse
from hashlib import sha256
from io import BytesIO
from json import loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

CAPS = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
HANDOFF = "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"
COMPOSITION = "9c4a3b70a72ae77666c3de3b0f5779b3b3a9659edc67f1fc170e53d21350089b"
FLOOR35 = "d58ea7b0d953b831aafa39a0d688fca027f0608cb7c5be81d6f6e103eca7042e"
F28_SCRIPT = "f8d6964a8cf948890184ba6796534a14b300316816e443fdb3a65aba55b5ca50"
D = 32*3**19


def pin(path,digest):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==digest,path
    return raw


def child(raw):
    with ZipFile(BytesIO(raw)) as z:
        n,=(n for n in z.namelist() if n.endswith(".zip"))
        return z.read(n)


def descend(raw,n):
    for _ in range(n):
        raw=child(raw)
    return raw


def exact(a,b):
    q,r=divmod(a,b)
    assert r==0
    return q


def prime(n):
    return n>1 and all(n%p for p in range(2,isqrt(n)+1))


def v3(n):
    assert n
    v=0
    while n%3==0:
        v+=1
        n//=3
    return v


def first(a,r,m):
    return a+(r-a)%m


def crt(a,m,b,n):
    g=gcd(m,n)
    if (b-a)%g:
        return None
    step=lcm(m,n)
    return (a+m*((b-a)//g*pow(m//g,-1,n//g)%(n//g)))%step,step


def primality_28(raw,f28,high):
    z=ZipFile(BytesIO(descend(raw,8)))
    src=z.read("verify_192bit_order_factors.py")
    assert sha256(src).hexdigest()==F28_SCRIPT
    payload,=(node.value.args[0].value for node in parse(src).body
              if isinstance(node,Assign) and isinstance(node.value,Call)
              and any(isinstance(t,Name) and t.id=="chain" for t in node.targets)
              and isinstance(node.value.args[0],Constant))
    cert=loads(payload)
    assert len(cert)==11 and cert[0][0]==f28>high and cert[-1][-1]==201233
    prior=cert[-1][-1]
    assert prime(prior)
    for n,a,b,x,y,p in reversed(cert):
        root=isqrt(isqrt(n)); root+=root**4<n
        assert p==prior and (root+1)**2<p<n and gcd(n,6)==1
        assert (y*y-x**3-a*x-b)%n==0 and gcd(4*a**3+27*b**2,n)==1
        def add(u,v):
            if u is None: return v
            if v is None: return u
            a0,b0=u
            c0,d0=v
            if a0==c0:
                if (b0+d0)%n==0: return None
                assert b0==d0
                m=(3*a0*a0+a)*pow(2*b0,-1,n)%n
            else:
                m=(d0-b0)*pow(c0-a0,-1,n)%n
            w=(m*m-a0-c0)%n
            return w,(m*(a0-w)-b0)%n
        out=None
        for digit in bin(p)[2:]:
            out=add(out,out)
            if digit=="1":
                out=add(out,(x,y))
        assert out is None
        prior=n
    assert prior==f28
    print("f[28] prime and beyond height, independent elliptic rows:",len(cert))


def native_anchors(raw,m,f,A,H,g):
    z=ZipFile(BytesIO(descend(raw,10)))
    view=m["blob"](z,"D13_fixed_U_shallow_top_complement.zip",
                   "c686c22548706a5d53181d3f872c4e4558633696e5c46bac7bc1a76e72b8d88d")
    z=ZipFile(BytesIO(view))
    axes=loads(m["blob"](z,"axes.json","9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"))
    bridge=loads(m["blob"](z,"bridge_case.json","a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"))
    L0,L1=(int(v,16) for v in bridge["bridge"])
    base=3**92378
    S=(base+g)//2
    for i,axis in enumerate(axes[:2]):
        a=int(axis["a_hex"],16)
        d=axis["q"]*3**axis["ell"]*prod(m["phi3"](j) for j in axis["J"])
        b,t=exact(A,a),exact(S,d)
        T,L,M=t-13*d,b-13*a,b+13*a
        x,y=exact(3*L+2*T,26),exact(3*T-2*L,26)
        U=base+2*(x*x+y*y)
        sigma=26*(U-base)
        tag=U%2**32
        assert tag==(1694572635,337744603)[i] and m["hx"](U)==axis["expected_U_hex_sha256"]
        assert T>0 and L<0<M and L**2==sigma-T**2 and M**2==L**2+52*A
        assert v3(L)==0 and t%g and d%H and d%f[34]==0 and gcd(d,f[36])==1
        assert not L0<=L<=L1
        print("authentic square anchor",tag,"v3(t),v3(L)",v3(t),v3(L),
              "signed L side", "below" if L<L0 else "above",
              "f34|d / gcd(f36,d)",True,1)


def q_control(N,A,H,g,sigma,kk,ee,q,p2,p3,R):
    e=6171786074026104821148274869221093214129258578226949286593
    k=exact(N,e)
    assert ee[0]<=e<=ee[1] and kk[0]<=k<=kk[1]
    assert gcd(e,q*p2*p3)==q and gcd(e,prod(R.values()))==1
    assert q*p2*p3//gcd(k,q*p2*p3)==q
    T=g*k-13*H*e
    lower=sigma-T*T
    upper=lower+52*A
    assert T>0 and lower>0 and lower%27==upper%27==9
    assert isqrt(lower)**2!=lower and isqrt(upper)**2!=upper
    assert e%96==(N*pow(k,-1,96))%96 and N%96==17 and e%96!=k%96
    print("literal different marked chart, e%96/k%96 and lower phase:",e%96,k%96,"local j=1")


def signed_gate(e,N,A,H,g,sigma,p):
    a=1
    unit=e
    while unit%p==0:
        unit//=p
        a*=p
    mod=p**3 if p==17 and a==17 else p
    T=((g%mod)*(N//a%mod)*pow(unit,-1,mod)-(13*H%mod)*(e%mod))%mod
    lower=(sigma-T*T)%mod
    upper=(lower+52*A)%mod
    if mod!=p:
        assert upper%p**2==0
        upper//=p**2
    squares={i*i%p for i in range(p)}
    assert lower%p in squares and upper in squares
    return lower%p,upper


def test_row(m,N,P,R,A,H,g,sigma,kk,ee,q,p2,p3,p25,floor_receipt):
    j=9
    phi=1
    s=1886881
    E=p3*s
    assert P%s==0 and gcd(E,D)==1 and gcd(N,D)==1
    assert s>ee[1]//(q*p3*m["B"]**2), "not the inherited high-s split"
    er=m["roots"](sigma,g,H)[phi]
    kr=N*pow(er,-1,D)%D
    assert er==17824043425 and kr==7826478065 and (er%96,kr%96)==(1,17)
    ur=er*pow(E,-1,D)%D
    assert ur==29275938433
    A29=floor_receipt["inherited_owner29_floor"]
    A30=first(m["B"],1,2736)
    A35=floor_receipt["new_owner_floor"]
    lo,hi=-(-ee[0]//E),ee[1]//E
    assert (lo,hi)==(-(-N//(kk[1]*E)),N//(kk[0]*E))
    assert lo==57864530102867335684575745881425272 and hi==59108985375589096913509804196007684
    proj=crt(ur,D,1,gcd(gcd(2448,2736),46512))
    r,d=proj
    u0=first(lo,r,d); u1=hi-(hi-r)%d
    assert u0<=u1 and A29*A30*A35<=u1
    key,=(v for label,v in floor_receipt["controls"] if label==[[29,30,35],1,s])
    assert key[0]==u1 and key[-2]==A29*A30*A35 and key[-1]
    stride=lcm(46512,D)
    # Any two valid owner-29 and owner-30 prefix factors leave at
    # most this many integer third-factor values before imposing CRT.
    width=(hi-lo)//(A29*A30)+1
    assert stride==12013134522912 and width<stride
    a,b,c=441590132449,329722369633,403396157377
    assert all(prime(z) for z in (a,b,c))
    for z,L,o in ((a,A29,2448),(b,A30,2736),(c,A35,46512)):
        assert z>=L and z%(2*o)==1
    r,m0=crt(ur*pow(a*b,-1,D)%D,D,1,46512)
    l0,h0=max(A35,-(-lo//(a*b))),hi//(a*b)
    assert (l0,h0)==(397415368788,405962325797)
    assert m0==stride and c==first(l0,r,m0) and l0<=c<=h0<c+m0
    e=E*a*b*c
    assert ee[0]<=e<=ee[1] and kk[0]*e<=N<=kk[1]*e and e%D==er
    assert gcd(e,q*p2*p3)==p3 and gcd(e,P)==s
    assert (sigma-(13*H*e)**2)%3**(2*j+1)==3**(2*j)
    assert [signed_gate(e,N,A,H,g,sigma,p) for p in (11,17,19,41)]==[(4,9),(0,8),(16,16),(8,8)]
    assert [gcd(z,R[i]) for z,i in zip((a,b,c),(29,30,35))]==[1,1,1]
    assert N%e!=0
    print("open p3-only forced-third-factor row:",(29,30,35),s,phi,
          "interval cardinality bound",width,"CRT stride",stride)
    w=(13*H*e)%p25
    mr=tuple(pow((x-w*w)%p25,(p25-1)//2,p25) for x in (sigma,sigma+52*A))
    assert all(x in (1,p25-1) for x in mr) and mr!=(1,1)
    print("independent projected tuple:",(a,b,c),"owner gcds",(1,1,1),"e|N",False,
          "mandatory block-25",tuple(1 if x==1 else -1 for x in mr))


def main():
    p=ArgumentParser(description=__doc__)
    for name in ("composition","caps","handoff","owner35"):
        p.add_argument(name,type=Path)
    a=p.parse_args()
    pin(a.composition,COMPOSITION)
    m=run_path(str(a.composition))
    raw=pin(a.caps,CAPS)
    hand=loads(pin(a.handoff,HANDOFF))
    floor_receipt=loads(pin(a.owner35,FLOOR35))
    bag,P,R,F,N,A,H,g,sigma,kk,ee=m["read_native"](raw,hand)
    stock,*_=m["archive"](raw)
    f=[p**a for p,a in stock]
    q,p2,p3=m["MARKS"]
    assert N*H==exact((3**92378+g)//2,g)
    assert gcd(N,H)==1 and N==f[28]*P*q*p2*p3*prod(R.values())
    primality_28(raw,f[28],ee[1])
    native_anchors(raw,m,f,A,H,g)
    q_control(N,A,H,g,sigma,kk,ee,q,p2,p3,R)
    test_row(m,N,P,R,A,H,g,sigma,kk,ee,q,p2,p3,f[25],floor_receipt)


if __name__=="__main__":
    main()
