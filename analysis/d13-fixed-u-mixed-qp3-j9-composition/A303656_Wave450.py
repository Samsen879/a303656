#!/usr/bin/env python3
"""Pure-stock and scope composition certificate for fixed-U mixed qp3 j=9."""
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from hashlib import sha256
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path
from bisect import bisect_left, bisect_right
from collections import defaultdict, Counter
from ast import parse, Assign, Name, literal_eval
from io import BytesIO
from lzma import decompress
from zipfile import ZipFile
import re
import argparse

ORD = {29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
SMALL = {29:(1326817,689735055169),32:(1069228162081,),
         33:(2084833,),35:(3650447809,)}
MARKS = 797493430081,18989666581892763852612577,55432752090077377
B = 296728550909
Z = 3**19
Q = 32*Z


def h(b):
    return sha256(b).hexdigest()


def hx(n):
    return h(format(n,"x").encode())


def digest(rows):
    a=sha256()
    for r in rows:
        a.update((",".join(map(str,r))+"\n").encode())
    return a.hexdigest()


def exact(a,b):
    x,r=divmod(a,b)
    assert r==0
    return x


def prime(n):
    return n>1 and all(n%k for k in range(2,isqrt(n)+1))


def dprimes(n):
    return [p for p in range(2,n+1) if n%p==0 and prime(p)]


@lru_cache(None)
def phi3(n):
    pp=dprimes(n)
    num=den=1
    for j in range(len(pp)+1):
        for ss in combinations(pp,j):
            m=3**(n//prod(ss))-1
            if j%2: den*=m
            else: num*=m
    return exact(num,den)


def limits(l,sigma,g,N0):
    r=sigma-l*l
    assert l<0 and r>0
    # The continuous root is bracketed by replacing both radicals by
    # their floors plus, at most, one unit each.
    n=isqrt(r)+isqrt(r+52*g*N0)
    lo,hi=n//(2*g),(n+2)//(2*g)
    def cmp(k):
        t=g*k*k-13*N0
        return -1 if t<0 else (t*t>r*k*k)-(t*t<r*k*k)
    opts=[k for k in range(lo-1,hi+2) if cmp(k)<=0 and cmp(k+1)>0]
    assert len(opts)==1
    k=opts[0]
    return k,k+(cmp(k)!=0)


def ar(raw):
    return ZipFile(BytesIO(raw))


def blob(z,name,digest):
    data=z.read(name)
    assert h(data)==digest,name
    return data


def archive(caps):
    for depth in range(10):
        with ar(caps) as z:
            if depth==9:
                proof=blob(z,"verify_divisor_gap.py","5efc8aa928224b913881caca51c09f2f3ac7511492dabf8c6352fce7694b163b")
            name,=(n for n in z.namelist() if n.endswith(".zip"))
            caps=z.read(name)
    assert h(caps)=="47593b43b9001c0b91a80c76a91ccd1394d0e0c363806c3e520d0c57cd2a545e"
    with ar(caps) as z:
        stocks=z.read("D13_fixed_U_linked_slopes_13adic.zip")
        receiver=blob(z,"D13_fixed_U_shallow_top_complement.zip",
                       "c686c22548706a5d53181d3f872c4e4558633696e5c46bac7bc1a76e72b8d88d")
    with ar(stocks) as z:
        stock=literal_eval(blob(z,"compact_stock.txt","5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6").decode())
    with ar(receiver) as z:
        axes=loads(blob(z,"axes.json","9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"))
        bridge=loads(blob(z,"bridge_case.json","a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"))
    v,=(n.value for n in parse(proof).body if isinstance(n,Assign)
        and any(isinstance(x,Name) and x.id=="proof_rows" for x in n.targets))
    return [(int(p,16),a) for p,a in stock],axes[0],bridge,literal_eval(v)


def read_native(raw,hand):
    stock,axis,bridge,certs=archive(raw)
    bag=stock[:28]+[(p,1) for seq in SMALL.values() for p in seq]
    assert len({p for p,a in bag})==33 and [a for p,a in bag]==[2]+[1]*32
    known={p for p,a in bag if p<2*10**12 and prime(p)}
    for n,*fs in certs:
        assert len(set(fs))==len(fs)
        assert all(q in known or (q<10**6 and prime(q)) for q in fs)
        k=prod(fs)
        assert (n-1)%k==0 and k*k>n and pow(2,n-1,n)==1
        assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in fs)
        known.add(n)
    assert all(p in known for p,a in bag)
    P=prod(p**e for p,e in bag)
    f=[p**a for p,a in stock]
    base,g=3**92378,3**22610
    A,S=(base-g)//2,(base+g)//2
    a=int(axis["a_hex"],16)
    d=axis["q"]*3**axis["ell"]*prod(phi3(i) for i in axis["J"])
    l,t=exact(A,a)-13*a,exact(S,d)-13*d
    x,y=exact(3*l+2*t,26),exact(3*t-2*l,26)
    U=base+2*(x*x+y*y)
    assert hx(U)==axis["expected_U_hex_sha256"] and U%2**32==1694572635
    N0=exact(S,g)
    sigma=26*(U-base)
    H=f[34]*f[36]
    N=exact(N0,H)
    q,p2,p3=MARKS
    F,C=q*p3,f[28]*p2
    R={}
    for i,order in ORD.items():
        raw_stock=exact(f[i],prod(SMALL.get(i,())))
        r=exact(raw_stock,gcd(raw_stock,q*p2*p3))
        R[i]=r
        # Prove the full multiplicative order locally at every possible
        # prime owner without factoring the reduced stock.
        assert gcd(r,order)==1 and pow(3,order,r)==1
        assert all(gcd(pow(3,order//p,r)-1,r)==1 for p in dprimes(order))
    assert all(gcd(a,b)==1 for a,b in combinations(R.values(),2))
    assert prod(f)==N0 and N==F*P*prod(R.values())*C
    assert gcd(F*prod(R.values()),P)==gcd(F*P*prod(R.values()),C)==gcd(F,prod(R.values()))==1
    L0,L1=(int(v,16) for v in bridge["bridge"])
    k0,k1=limits(L0,sigma,g,N0)[1],limits(L1,sigma,g,N0)[0]
    e0,e1=(N+k1-1)//k1,N//k0
    assert hand["key"]==[1,17] and hand["phase"]==9
    assert hand["prime_floor"]==B and hand["denominator"]==F
    assert [e0,e1]==hand["e_inclusive"] and hx(N)==hand["original_N_sha256"]
    assert f[28]>e1
    return bag,P,R,F,N,A,H,g,sigma,(k0,k1),(e0,e1)


def menu(bag,lower,upper):
    rows=[]
    def search(i,x):
        if i==len(bag):
            if x>=lower:
                rows.append(x)
            return
        p,a=bag[i]
        for j in range(a+1):
            if x>upper:
                break
            search(i+1,x)
            x*=p
    search(0,1)
    return sorted(rows)


def roots(sigma,g,H):
    assert g%Z==0
    x=[0]
    d=1
    for _ in range(19):
        x=[s+i*d for s in x for i in range(3)
           if (sigma-(13*H*(s+i*d))**2-3**18)%(3*d)==0]
        d*=3
    sign={1:next(r for r in x if r%3==1),17:next(r for r in x if r%3==2)}
    assert len(x)==2 and sign=={1:390121420,17:772140047}
    return {tag:next(r+j*Z for j in range(32) if (r+j*Z)%96==tag)
            for tag,r in sign.items()}


def rebuild(ds,F,N,kk,ee,phase):
    table={}
    k0,k1=kk
    e0,e1=ee
    for i,o in ORD.items():
        d=gcd(o,Q)
        mod=Q//d
        step=o*mod
        for tag,target in phase.items():
            rows=[]
            for s in ds:
                E=F*s
                if gcd(E,Q)!=1 or (target-E)%d:
                    continue
                # Solve directly in the owner progression p=1+o*j.
                j=((target-E)//d*pow(E*(o//d),-1,mod))%mod
                r=1+o*j
                lo=max(B,(e0+E-1)//E)
                hi=e1//E
                first=r+step*(-((r-lo)//step))
                last=r+step*((hi-r)//step)
                if first>last:
                    continue
                assert first-step<lo<=first<=last<=hi<last+step and hi<B**2
                assert k0*E*last<=N<=k1*E*first
                for p in (first,last):
                    assert E*p%96==tag and E*p%Q==target and p%o==1
                rows.append((s,first,step,(last-first)//step+1))
            table[i,tag]=rows
    return table



def check_scope_data(raw,bag,P,F,ee,ds):
    def nat(k):
        return int(re.search(r"^def "+k+r" : Nat := (\d+)$",raw,re.M)[1])
    assert (nat("receiver"),nat("base"),nat("floor"))==(1694572635,F,B)
    assert (nat("low"),nat("high"))==ee and nat("known")==P
    cap=nat("cap")
    ps=[(int(v),literal_eval(d)) for v,d in re.findall(r"⟨(\d+), (\[[^\n]*?\])⟩",raw)]
    assert sorted(ps)==sorted((p**a,[p**i for i in range(a+1) if p**i<=cap]) for p,a in bag)
    assert ds==literal_eval(re.search(r"def lowMenu : List Nat := (\[[^\n]*\])",raw)[1])


def values(ps,hi):
    out=[1]
    for p,a in ps:
        out=[x*p**j for x in out for j in range(a+1) if x*p**j<=hi]
    return out


def joins(bag,lo,hi,F,targets):
    # First join uses full modulus Q, contiguous packet halves and a
    # sorted magnitude interval within each residue class.
    buckets=defaultdict(list)
    for b in values(bag[16:],hi):
        buckets[b%Q].append(b)
    for arr in buckets.values():
        arr.sort()
    left=values(bag[:16],hi)
    out={e:[] for e in targets}
    for a in left:
        inv=pow(F*a,-1,Q)
        minb,maxb=(lo+a-1)//a,hi//a
        for e in targets:
            arr=buckets.get(e*inv%Q,())
            out[e].extend(a*b for b in arr[bisect_left(arr,minb):bisect_right(arr,maxb)])
    # Second join independently splits odd/even packets and uses the
    # two prime-power congruences as a joint hash key. Magnitudes are
    # checked on the actual products rather than a bisected interval.
    index=defaultdict(list)
    for a in values(bag[::2],hi):
        index[a%32,a%Z].append(a)
    independent={e:[] for e in targets}
    for b in values(bag[1::2],hi):
        left_inv,right_inv=pow(F*b,-1,32),pow(F*b,-1,Z)
        for e in targets:
            independent[e].extend(s for a in index.get((e*left_inv%32,e*right_inv%Z),())
                                  if lo<=(s:=a*b)<=hi)
    for r in targets:
        assert sorted(out[r])==sorted(independent[r])
        assert len(out[r])==len(set(out[r]))
    return {r:sorted(a) for r,a in out.items()}


def signed_small_gates(E,N,A,H,g,sigma):
    def test(u,p,h):
        mod=p**3 if p==17 and h==1 else p
        den=(E//p**h)*u
        assert gcd(den,mod)==1 and N%p**h==0
        T=((g%mod)*(N//p**h%mod)*pow(den,-1,mod)-13*(H%mod)*(E*u%mod))%mod
        lower=(sigma-T*T)%mod
        upper=(lower+52*A)%mod
        if mod!=p:
            assert upper%p**2==0
            upper//=p**2
        squares={i*i%p for i in range(p)}
        return lower%p in squares and upper in squares
    v=E
    d=0
    while v%17==0:
        d+=1
        v//=17
    assert d<=2
    return ({u for u in range(1,17) if test(u,17,d)},
            {u for u in range(1,19) if test(u,19,0)})


def low_projection(raw,scope,closed,ds,F,N,A,H,g,sigma,ee,phase):
    proj=loads(decompress(raw))
    cap=1588372
    assert F*cap<ee[0] and F*B**3>ee[1]
    windows={(row["s"],row["phase"]):row for row in proj["windows"]}
    expected={(s,t) for s in ds for t in (1,17)}
    assert len(windows)==len(proj["windows"])==74 and set(windows)==expected
    scope_by={tuple(row["key"]):row for row in scope["keys"]}
    assert set(scope_by)==expected and len(scope["keys"])==74
    assert Counter(row["status"] for row in scope_by.values())=={
        "previously_sealed":1,"empty":5,"transfer_closed":14,"open":54}
    # This bound uses the first legal owner-AP address. It is valid
    # for a repeated prime and for two different primes in one stock.
    floors={i:B+(1-B)%o for i,o in ORD.items()}
    rules=[((i,),o,floors[i]) for i,o in ORD.items()]
    rules += [((i,j),gcd(ORD[i],ORD[j]),floors[i]*floors[j]) for i,j in combinations_with_replacement(ORD,2)]
    repeated=set()
    stride=32*323*Z
    assert all(stride%order==0 for _,order,_ in rules)
    for key,row in windows.items():
        s,tag=key
        E=F*s
        lo,hi=(ee[0]+E-1)//E,ee[1]//E
        assert row["physical"]==[lo,hi]
        res=phase[tag]*pow(E,-1,Q)%Q
        # Check exactly the same high lift as the earlier projection.
        assert res%Z==int(proj["root"][str(tag)])*(1+3**18)*pow(E,-1,Z)%Z
        base=(res%32)
        states={}
        expected_roles={}
        total=0
        gate17,gate19=signed_small_gates(E,N,A,H,g,sigma)
        for r in range(323):
            if r%17 not in gate17 or r%19 not in gate19:
                continue
            a=base+32*((r-base)*pow(32,-1,323)%323)
            u0=res+Q*((a-res)//32*pow(Z,-1,323)%323)
            assert u0%323==r
            # Only nonempty clipped progressions can contain an original u.
            active=[]
            for edge,order,floor0 in rules:
                if (u0-1)%order:
                    continue
                low=max(lo,floor0)
                first=u0+stride*(-((u0-low)//stride))
                if first<=hi:
                    n=(hi-first)//stride+1
                    active.append((edge,n))
                    if len(edge)==2 and edge[0]==edge[1]:
                        repeated.add((key,edge))
            if active:

                states[r]=max(n for edge,n in active)
                expected_roles[r]=active
                total+=states[r]
        actual={r[0]:r[-1][8] for r in row["states"] if r[-1][8]>0}
        assert states==actual and total==row["counts"][8]==scope_by[key]["before"],key
        actual_roles={}
        for r,a,_,_,deep,*rest in row["states"]:
            if r not in actual:
                continue
            assert a%32==base and a%323==r
            u0=res+Q*((a-res)//32*pow(Z,-1,323)%323)
            roles=[]
            for edge,start in deep[1]:
                first=u0+stride*(-((u0-a-32*323*start)//stride))
                if first<=hi:
                    assert lo<=first
                    roles.append((tuple(edge),(hi-first)//stride+1))
            actual_roles[r]=roles
        assert actual_roles==expected_roles,key
    assert repeated and any(edge==(31,31) for key,edge in repeated)
    assert closed["phase"]==9 and 1694572635 in closed["receiver_tags"]
    assert closed["original_N_sha256"]==hx(N) and closed["original_height"]==list(ee)
    assert closed["residual_floor"]==B and closed["stride"]==stride and closed["open_after"]==0
    last={tuple(w["key"]):w for w in closed["windows"]}
    assert set(last)=={(17,17),(1,1)} and closed["admitted"]==14572
    for (s,t),w in last.items():
        assert w["E"]==F*s and w["unresolved"]==[] and w["status"]=="signed_key_excluded"
        assert w["e_phase"]==[t,phase[t]%Z]
    print("low regenerated signed keys",len(windows),"live repeated-owner key/edge pairs",len(repeated))


def high_projection(data,bag,F,N,ee,kk,phase):
    lo,hi=(ee[1]//(F*B**2)+1,ee[1]//(F*B))
    assert (lo,hi)==(1588373,471315330545295571)
    assert data["height_e_inclusive"]==list(ee) and data["numerator_hex_sha256"]==hx(N)
    assert data["height_k_endpoint_hex_sha256"]==[hx(k) for k in kk]
    ds=menu(bag,lo,hi)
    table=rebuild(ds,F,N,kk,ee,phase)
    assert len(ds)==3260 and data["known_divisor_sha256"]==digest((s,) for s in ds)
    assert data["lane_inventory_sha256"]==digest((i,t,*r) for (i,t),rows in table.items() for r in rows)
    remaining=set(table)
    for row in data["history"]:
        key=tuple(row["sector"])
        remaining.remove(key)
        assert row["raw_lanes"]==len(table[key])
        assert row["raw_addresses"]==sum(r[3] for r in table[key])
        assert sorted(remaining)==[tuple(v) for v in row["after_open"]]
        assert row["stock_gcd"]==1
    assert not remaining
    assert sum(len(rows) for rows in table.values())==5000
    print("high one-prime lanes",sum(len(rows) for rows in table.values()),"all 12 sectors covered")


def pin(path,target):
    raw=path.read_bytes()
    assert h(raw)==target,path
    return raw


def main():
    p=argparse.ArgumentParser(description="Compose the pinned original fixed-U mixed qp3 j=9 chart")
    for name in ("caps","handoff","scope_data","projection","low_scope","low_close","high_cover"):
        p.add_argument(name,type=Path)
    a=p.parse_args()
    caps=pin(a.caps,"0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957")
    hand=loads(pin(a.handoff,"06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
    sd=pin(a.scope_data,"b0ee94b46a0d0c916a24400b360214dc25964a6a2a77bec8d2c3cd4d255f73ce").decode()
    proj=pin(a.projection,"c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144")
    low=loads(pin(a.low_scope,"0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"))
    closure=loads(pin(a.low_close,"72f3c5ba25bc20e647b631e748e1f34f3cde97571e1f99e4fecb3facb522acfc"))
    high=loads(pin(a.high_cover,"8944b90f280512b1628003aa3729dc4fdda99d6b55ca5ed9c7f54224f4c97871"))
    bag,P,R,F,N,A,H,g,sigma,kk,ee=read_native(caps,hand)
    cap=ee[1]//(F*B**2)
    assert cap==1588372 and ee[1]//(F*B)==471315330545295571
    assert F*cap*B**2<=ee[1]<F*(cap+1)*B**2
    assert F*B**3>ee[1] and gcd(F*P,Q)==1
    assert MARKS[0]*(B-1)**4<=ee[1]<MARKS[0]*B**4
    ds=menu(bag,1,cap)
    check_scope_data(sd,bag,P,F,ee,ds)
    print("33 verified prime-power packets, low menu",len(ds),"owner count",len(R))
    phase=roots(sigma,g,H)
    assert phase=={1:17824043425,17:7745708849}
    assert {tag:r*pow(F,-1,Q)%Q for tag,r in phase.items()}=={1:31985706433,17:30776412785}
    ctrl=6065816916062199861209125813070686788456503315399162885777
    s0=exact(ctrl,F)
    k0=exact(N,ctrl)
    assert P%s0==0 and gcd(ctrl,P)==s0 and ctrl%96==17
    assert ee[0]<=ctrl<=ee[1] and kk[0]<=k0<=kk[1]
    trace=g*k0-13*H*ctrl
    lower=sigma-trace**2
    assert trace>0 and lower>0 and lower%3**5==3**4
    assert all(isqrt(x)**2!=x for x in (lower,lower+52*A))
    slo,shi=(ee[0]+F-1)//F,ee[1]//F
    print("pure s inclusive",slo,shi)
    vals=joins(bag,slo,shi,F,[*phase.values(),ctrl%Q])
    assert vals=={phase[1]:[],phase[17]:[],ctrl%Q:[s0]}
    for r,rr in vals.items():
        print("pure s residue",r*pow(F,-1,Q)%Q,"mod",Q,"survivors",rr)
    print("positive exact-quotient control has local j=2 and fails both squares")
    low_projection(proj,low,closure,ds,F,N,A,H,g,sigma,ee,phase)
    high_projection(high,bag,F,N,ee,kk,phase)
    print("conditional exhaustion: pure, low-s and high-s branches")


if __name__=="__main__":
    main()
