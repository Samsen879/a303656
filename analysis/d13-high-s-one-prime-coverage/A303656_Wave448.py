#!/usr/bin/env python3
"""Independent exact coverage and terminal check for #3209."""
from itertools import combinations, product
from functools import lru_cache
from hashlib import sha256
from json import loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import argparse
import sys

ORD = {29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
SMALL = {29:(1326817,689735055169),32:(1069228162081,),
         33:(2084833,),35:(3650447809,)}
MARKS = 797493430081,18989666581892763852612577,55432752090077377
B = 296728550909
Z = 3**19
Q = 32*Z
selectors = (11,17,19,23,31,37,41,47,61,79,89)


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


def read_native(caps,handoff,overlay):
    # Use only the authenticated byte loaders, never their lane, mask
    # or arithmetic-receipt routines.
    sys.path.insert(0,str(overlay.resolve()))
    from check_high_s import unpack
    from check_owner35 import pocklington_rows
    raw=caps.read_bytes()
    hand=handoff.read_bytes()
    assert h(raw)=="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
    assert h(hand)=="06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"
    hand=loads(hand)
    stock,axis,bridge=unpack(raw)
    bag=stock[:28]+[(p,1) for seq in SMALL.values() for p in seq]
    assert len({p for p,a in bag})==33 and [a for p,a in bag]==[2]+[1]*32
    known={p for p,a in bag if p<2*10**12 and prime(p)}
    for n,*fs in pocklington_rows(raw):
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


def receipts(overlay,lane_table,stock):
    summary=loads((overlay/"HIGH-S-COVERAGE.receipt.json").read_bytes())
    assert len(summary["history"])==12
    assert set(tuple(e["sector"]) for e in summary["history"])==set(lane_table)
    assert sum(len(rows) for rows in lane_table.values())==5000
    assert sum(r[3] for rows in lane_table.values() for r in rows)==34870562341
    remaining=set(lane_table)
    prev=None
    for e in summary["history"]:
        key=tuple(e["sector"])
        data=(overlay/e["receipt"]).read_bytes()
        assert h(data)==e["receipt_sha256"] and key in remaining
        remaining.remove(key)
        assert sorted(remaining)==[tuple(p) for p in e["after_open"]]
        assert hx(stock[key[0]])==e["stock_sha256"] and e["stock_gcd"]==1
        rows=lane_table[key]
        assert len(rows)==e["raw_lanes"] and sum(r[3] for r in rows)==e["raw_addresses"]
        if key==(35,17):
            record=next(v.split() for v in data.decode().splitlines() if v.startswith("owner/sign"))
            assert record[4:]==["35","17",str(e["filtered_survivors"]),"1",e["fold_hex_sha256"]]
            assert [list(map(int,l.split()[1:])) for l in data.decode().splitlines() if l.startswith("projection ")]==[
                [*p,len(rr),sum(r[3] for r in rr)] for p,rr in lane_table.items()]
        else:
            j=loads(data)
            assert tuple(j.get("target",j.get("selected",())[:2]))==key
            assert [tuple(p[:4]) for p in j["per_lane"]]==rows
            assert sum(p[4] for p in j["per_lane"])==e["filtered_survivors"]
            assert [tuple(p) for p in j.get("still_open",j.get("open_sectors"))]==sorted(remaining)
            if key!=(35,1):
                assert [value for name,value in j.items() if name.startswith("prior_") and name.endswith("_receipt_sha256")]==[prev]
            fhex=j.get("fold_hex",j.get("modular_fold_hex"))
            fold=int(fhex,16)
            assert 0<=fold<stock[key[0]] and gcd(fold,stock[key[0]])==1
            assert h(fhex.encode())==e["fold_hex_sha256"]
        prev=e["receipt_sha256"]
        print(key,len(rows),e["raw_addresses"],e["filtered_survivors"])
    assert not remaining and summary["history"][-2]["after_open"]==[[29,1]]
    assert sum(e["filtered_survivors"] for e in summary["history"])==398109


def build_masks(F,N,A,H,g,sigma):
    assert all(prime(p) and p<B for p in selectors)
    @lru_cache(None)
    def squares(p):
        return {u*u%p for u in range(p)}
    def masks(s,first,step):
        E=F*s
        out={}
        for p in selectors:
            a,unit=1,E
            while unit%p==0:
                a*=p
                unit//=p
            assert N%a==0
            n13=(g%p)*((N//a)%p)%p
            ep=E%p
            hc=13*H%p
            up=52*A%p
            sg=sigma%p
            r=p//gcd(step,p)
            good=[]
            for j in range(r):
                paddr=(first+step*j)%p
                den=unit*paddr%p
                if den:
                    num=(n13-hc*ep*paddr*den)%p
                    lhs=(sg*den**2-num*num)%p
                    if lhs in squares(p) and (lhs+up*den**2)%p in squares(p):
                        good.append(j)
            out[p]=(frozenset(good),r)
        return out
    return masks


def fresh_indices(masks,n):
    if any(not a for a,m in masks.values()):
        return [],0
    active=[p for p,(a,m) in masks.items() if m>1]
    # A distinct wheel and cost rule. Select a subset with bounded CRT
    # address storage and independently merge its congruences.
    choices=[]
    for k in range(3,7):
        for pp in combinations(active,k):
            size=prod(len(masks[p][0]) for p in pp)
            if size<=40000:
                mod=prod(pp)
                cost=n*size//mod+2*size
                choices.append((cost,pp))
    _,pp=min(choices)
    residues,step=[0],1
    for p in pp:
        inv=pow(step,-1,p)
        residues=[r+step*((j-r)*inv%p) for j in masks[p][0] for r in residues]
        step*=p
    residues.sort()
    tail=[(p,masks[p][0]) for p in active if p not in pp]
    tail.sort(key=lambda a:len(a[1])/a[0])
    result,vis=[],0
    for start in range(0,n,step):
        for r in residues:
            j=start+r
            if j>=n:
                break
            vis+=1
            for p,rr in tail:
                if j%p not in rr:
                    break
            else:
                result.append(j)
    return result,vis


def terminal(overlay,lane,R,F,N,A,H,g,sigma,phase,kk,ee,full):
    f=(overlay/"OWNER29-TAG1.receipt.json").read_bytes()
    assert h(f)=="877b786415018b31fdca2224a035c5fdaaacdcd7df9d9d2675d1a6542bf1cb74"
    rec=loads(f)
    assert len(lane)==422 and sum(x[3] for x in lane)==8884312020 and R.bit_length()==1013
    assert [tuple(entry[:4]) for entry in rec["per_lane"]]==lane
    covers=[]
    for r in rec["per_lane"]:
        n=r[3]
        end=0
        for lo,hi,*_ in r[-1]:
            assert lo==end and lo<hi<=n
            end=hi
            covers.append((r[0],lo,hi))
        assert end==n
    assert len(covers)==635 and digest(covers)==rec["partition_sha256"]
    masks=build_masks(F,N,A,H,g,sigma)
    s,j,p=rec["omitted_survivor"]
    row=next(l for l in lane if l[0]==s)
    s,first,step,n=row
    assert first+step*j==p and (s,j)==(1886881,35739)
    assert first%17==1 and step%17==0 and gcd(step,19)==1
    r=masks(s,first,step)
    assert all(j%m in a for a,m in r.values()) and 2%19 not in r[19][0]
    e=F*s*p
    assert e%96==1 and e%96!=17 and e%Q==phase[1] and e%Q!=phase[17]
    assert N%e and gcd(p,R)==1 and R%p
    ends=(F*s*(first-step),F*s*first,F*s*(first+(n-1)*step),F*s*(first+n*step))
    a,b,c,d=ends
    assert a<ee[0]<=b<=c<=ee[1]<d and kk[1]*a<N<kk[0]*d
    assert [s,*ends]==rec["physical_neighbor_control"]
    ss,origin,local,p1,actual,stale=rec["stale_19_tile_control"]
    rr=next(l for l in lane if l[0]==ss)
    assert rr[1]+rr[2]*(origin+local)==p1
    a,m=masks(ss,rr[1],rr[2])[19]
    assert local%m not in a and (origin+local)%m in a and (actual,stale)==(True,False)
    assert digest(lane[:-1])==rec["omitting_last_lane_sha256"]!=digest(lane)
    assert lane[-1][-1]==1 and tuple(rec["omitted_last_lane"])==lane[-1]
    assert rec["gap_intervals"]==[[0,j],[j+1,n]] and rec["overlap_intervals"]==[[0,j+1],[j,n]]
    control=rec["archived_nonsquare_divisor"]
    k=exact(N,control)
    T=g*k-13*H*control
    lower=sigma-T*T
    assert ee[0]<=control<=ee[1] and kk[0]<=k<=kk[1] and T>0
    assert lower%3**5==3**4 and control%96==17 and control%Q!=phase[17]
    assert all(a>0 and isqrt(a)**2!=a for a in (lower,lower+52*A))
    print("native wrong-sign, shifted mod-19, exact j=2 and omission controls pass")
    if full:
        points=[]
        visits=0
        for r,l in zip(rec["per_lane"],lane):
            s,first,step,n=l
            indices,work=fresh_indices(masks(s,first,step),n)
            v=[(s,j,first+step*j) for j in indices]
            assert len(v)==r[4] and digest(v)==r[5]
            visits+=work
            points.extend(v)
        assert len(points)==96170 and digest(points)==rec["survivor_sha256"]
        fold=1
        cut=1
        omit=tuple(rec["omitted_survivor"])
        for t in points:
            fold=fold*t[-1]%R
            if t!=omit:
                cut=cut*t[-1]%R
        assert fold==int(rec["fold_hex"],16) and gcd(fold,R)==gcd(cut,R)==1
        assert digest(t for t in points if t!=omit)==rec["omitting_survivor_sha256"]
        print("independent complete terminal fold:",len(points),gcd(fold,R),"trial visits:",visits)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("overlay",type=Path)
    p.add_argument("caps",type=Path)
    p.add_argument("handoff",type=Path)
    p.add_argument("--full",action="store_true")
    a=p.parse_args()
    manifest=(a.overlay/"HIGH-S-FINAL.SHA256").read_bytes()
    assert h(manifest)=="862c46b0b056200a5337fd3b89011f940c0ef020add345edd91ea420f6057674"
    for line in manifest.decode().splitlines():
        sha,n=line.split()
        assert h((a.overlay/n).read_bytes())==sha,n
    bag,P,R,F,N,A,H,g,sigma,kk,ee=read_native(a.caps,a.handoff,a.overlay)
    bot,top=ee[1]//(F*B*B)+1,ee[1]//(F*B)
    assert (bot,top)==(1588373,471315330545295571)
    ds=menu(bag,bot,top)
    assert len(ds)==3260 and all(P%s==0 for s in ds)
    assert digest((s,) for s in ds)=="d16d6485c1faa29eaad86035a49e183a042e41ce0b8d00bac42b06bba22d1e41"
    phase=roots(sigma,g,H)
    table=rebuild(ds,F,N,kk,ee,phase)
    assert digest((i,t,*r) for (i,t),rr in table.items() for r in rr)=="5f4760dc3cbd6fad89712a00436b7f0031918a9e2bde226039898bfded38347b"
    receipts(a.overlay,table,R)
    terminal(a.overlay,table[29,1],R[29],F,N,A,H,g,sigma,phase,kk,ee,a.full)
