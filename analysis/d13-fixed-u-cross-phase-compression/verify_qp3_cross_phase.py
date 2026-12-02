#!/usr/bin/env python3
"""Cross-phase projection counts for the original signed qp3 bridge."""
from itertools import combinations_with_replacement
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
import sys,json,argparse
ap=argparse.ArgumentParser()
ap.add_argument("caps")
ap.add_argument("legacy")
ap.add_argument("j16_receipt")
ap.add_argument("j17_receipt")
ap.add_argument("--receipt")
ap.add_argument("--expect")
args=ap.parse_args()
qbytes=Path(sys.argv[1]).read_bytes()
assert sha256(qbytes).hexdigest()=="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
with ZipFile(BytesIO(qbytes)) as z:
    prior_bytes=z.read("D13_fixed_U_mixed_p2p3_low_complete.zip")
    qsrc=z.read("verify_mixed_q_order_caps.py").decode()
prefix=qsrc[:qsrc.index("\ncheck_signed_controls()")]
read_line="\nseed_bytes = Path(sys.argv[1]).read_bytes()\n"
assert prefix.count(read_line)==1
exec(prefix.replace(read_line,"\nseed_bytes = prior_bytes\n"))
check_signed_controls()
F=q*p3
B=isqrt(isqrt(EU//q))+1
lo_s=EU//(F*B**2)+1
hi_s=EU//(F*B)
assert (F,B,lo_s,hi_s)==(44207255603145529268429377537,296728550909,1588373,471315330545295571)
assert (f[20],1) in known
assert F*B**3>EU and F*(lo_s-1)<EL
assert 0<g*N-13*H*EU**2
assert (g*N-13*H*EL**2)**2<sigma*EL**2
assert lo*EU<=N<=hi*EL
inventory=[(p,k) for p,k in known if p!=f[20]]
assert prod(p**k for p,k in inventory)*f[20]==v["P"]
R1=R//(q*p2*p3)
assert R1*q*p2*p3==R and gcd(R1,v["P"]*q*p2*p3)==1
mods={i:v["red"][i]//gcd(v["red"][i],q*p2*p3) for i in orders}
assert prod(mods.values())==R1
minprime={i:1+M*ceil(B-1,M) for i,M in orders.items()}
assert all(B<=v<B+orders[i] and v%orders[i]==1 for i,v in minprime.items())

def parts(factors,U):
    out=[1]
    for p,k in factors:
        out=sorted(x*p**j for x in out for j in range(k+1) if x*p**j<=U)
    assert len(set(out))==len(out)
    return out

def vp(z,p):
    assert z
    k=0
    while z%p==0:
        z//=p
        k+=1
    return k

def pair(e,m):
    assert gcd(e,m)==1
    T=(g%m)*(N%m)*pow(e,-1,m)-13*(H%m)*(e%m)
    return ((sigma-T*T)%m,(sigma+52*A-T*T)%m)

def gate17(E,u):
    h=vp(E,17)
    pwr=17**h
    m=17**(3 if h==1 else 1)
    assert h<=2 and N%pwr==0 and u%17
    T=((g%m)*(N//pwr%m)*pow((E//pwr)*u,-1,m)-13*(H%m)*(E*u%m))%m
    L0=(sigma-T*T)%m
    M0=(sigma+52*A-T*T)%m
    if h==1:
        assert M0%289==0
        return (L0%17,M0//289)
    return (L0,M0)

assert N%17**2==0 and (sigma+52*A)%17**2==0
squares={p:{u*u%p for u in range(p)} for p in (11,17,19,23,31,37,41,47,61,79,89)}
r11={e for e in range(1,11) if all(x in squares[11] for x in pair(e,11))}
r41={e for e in range(1,41) if all(x and x in squares[41] for x in pair(e,41))}
sq41={x*x%1681 for x in range(1681)}
assert r11=={2,5,6,9} and len(r41)==20
assert {e for e in range(1,1681) if e%41 and all(x in sq41 for x in pair(e,1681))}=={
    e for e in range(1,1681) if e%41 in r41}
assert all(p<B and all(p%j for j in range(2,isqrt(p)+1)) for p in squares)
print("QP3_41_FULL",sorted(r41),flush=True)

def read(E,p):
    assert gcd(E,p)==1
    if p==11: return frozenset(u for u in range(1,p) if E*u%p in r11)
    if p==41: return frozenset(u for u in range(1,p) if E*u%p in r41)
    return frozenset(u for u in range(1,p) if all(x in squares[p] for x in pair(E*u,p)))

from collections import Counter

archives={16:(args.j16_receipt,"b943bea8befd2571b6e6203628c7d575d941df331b82dc4c73d71e4cc94d0d98"),
          17:(args.j17_receipt,"0c36086d3daa9e5428a39613826b5f957ceff1587548852030e8e46194e8423c")}
anchors={}
for j,(name,digest) in archives.items():
    raw=Path(name).read_bytes()
    assert sha256(raw).hexdigest()==digest
    data=json.loads(raw)
    assert data["scope"]==f"fixed-U qp3 j={j} remaining 69 low-s signed intervals"
    keep={(r["key"][0],r["key"][2]):r for r in data["rows"]}
    removed={(s,ph) for s,j0,ph in data["old_closed"] if j0==j}
    assert len(keep)==69 and len(removed)==5 and not (set(keep)&removed)
    assert all(not row["nonunit"] for row in keep.values())
    anchors[j]=(keep,removed)

P=32*323
Q=3**35
D=13*H
assert sigma%3==1 and gcd(D,3)==1 and g%Q==0
coef=sigma*pow(D,-2,Q)%Q
rho=1
power=3
while power<Q:
    rho+=power*((coef-rho*rho)//power*pow(2*rho,-1,3)%3)
    power*=3
assert rho%3==1 and (rho*rho-coef)%Q==0
root={1:rho,17:(-rho)%Q}

# A distinct Hensel table from the pinned receiver is a metadata
# control, including every old phase and the literal sign CRT.
for j in range(1,18):
    for ph,e0,step,n in limbs(j,1):
        qj=3**(2*j+1)
        assert step==32*qj and n>0
        assert e0%32==ph
        assert e0%qj==root[ph]*(1+3**(2*j))%qj

allocations=[((i,),M,minprime[i]) for i,M in orders.items()]
allocations += [((i,h),gcd(orders[i],orders[h]),minprime[i]*minprime[h])
                for i,h in combinations_with_replacement(orders,2)]
specs=[]
for name,M,L0 in allocations:
    z=vp(M,3)
    v3part=3**z
    assert z<=3 and P%(M//v3part)==0
    specs.append((list(name),v3part,M//v3part,L0))
assert {M//3**vp(M,3) for M in orders.values()}=={272,304,5168}
assert sorted(set(b for _,b,_,_ in specs))==[1,9,27]
assert gcd(P,3)==1

def dominates(left,right):
    _,M,L=left
    _,M0,L0=right
    return M0%M==0 and L<=L0

frontier=[r for r in allocations if not any(
          dominates(q0,r) and (q0[1:]!=r[1:] or q0[0]<r[0])
          for q0 in allocations if q0 is not r)]
assert [r[0] for r in frontier]==[(29,),(30,),(31,),(29,30),(29,31),(30,31)]
assert all(any(dominates(q0,r) for q0 in frontier) for r in allocations)
assert all(vp(M,3)<=2 for _,M,_ in frontier)
print("D13_CROSS_FRONTIER",frontier,flush=True)

def crt_32(e,r,m):
    return r+m*((e-r)*pow(m,-1,32)%32)

def count_residue(L,U,a,m):
    return max(0,(U-a)//m-(L-1-a)//m)

def rank_direct(L,U,A,gamma,low,high):
    ans=[]
    for j in range(low,high+1):
        m=3**(2*j+1)
        a=(A+gamma*3**(2*j))%m
        ans.append(count_residue(L,U,a,m))
    return ans

def rank_nested(L,U,A,gamma,low,high):
    prefix=3**(2*low)
    r=A%prefix
    lo0,hi0=ceil(L-r,prefix),(U-r)//prefix
    ans=[]
    remaining=A//prefix
    for _ in range(low,high+1):
        digit=remaining%9
        ans.append(count_residue(lo0,hi0,(digit+gamma)%3,3))
        lo0,hi0=ceil(lo0-digit,9),(hi0-digit)//9
        remaining//=9
    return ans

def min_lower(base,ceiling,u_r,height_floor):
    # Each allocation is tested in its coprime part and 3-part.
    # Only a lower bound varies across compatible allocations.
    active=[]
    for key,pt,mt,floor in specs:
        if base%mt==1%mt and u_r%pt==1%pt:
            start=ceil(max(floor,height_floor)-base,P)
            if start<=ceiling:
                active.append([key,start])
    return ([min(a for _,a in active),active] if active else None)

small=parts(inventory,lo_s-1)
assert len(small)==37
all_counts=Counter()
windows=[]
outside=[]
for s in small:
    E=F*s
    L,U=ceil(EL,E),EU//E
    assert E*(L-1)<EL<=E*L<=E*U<=EU<E*(U+1)
    assert gcd(E,96)==1
    allowed17={u for u in range(1,17) if all(v0 in squares[17] for v0 in gate17(E,u))}
    allowed19=read(E,19)
    for ph in (1,17):
        e32=ph*pow(E,-1,32)%32
        u_r=root[ph]*pow(E,-1,Q)%Q
        # The single shallow exception still uses its literal j=1 residue;
        # j>=2 is stable modulo every 3-part of each allocation order.
        u_shallow=u_r*(1+9)%27
        rows=[]
        counts=[0]*17
        expanded=[0]*17
        for r in range(323):
            if r%17 not in allowed17 or r%19 not in allowed19:
                continue
            a0=crt_32(e32,r,323)
            assert 0<=a0<P and a0%32==e32 and a0%323==r
            hi0=(U-a0)//P
            shallow=min_lower(a0,hi0,u_shallow,L)
            shared=min_lower(a0,hi0,u_r,L)
            floors=[ceil(max(L,L0)-a0,P) for _,M,L0 in frontier
                    if a0%(M//3**vp(M,3))==1%(M//3**vp(M,3))
                    and u_r%(3**vp(M,3))==1%(3**vp(M,3))]
            expected=min((n for n in floors if n<=hi0),default=None)
            assert (shallow[0] if shallow else None)==expected
            assert (shared[0] if shared else None)==expected
            if shallow is None and shared is None:
                continue
            alpha=(u_r-a0)*pow(P,-1,Q)%Q
            gamma=u_r*pow(P,-1,3)%3
            assert gamma in (1,2) and 0<=alpha<Q
            result=[]
            for js,spec in (([1,1],shallow),([2,17],shared)):
                low,high=js
                if spec is None:
                    result.extend([0]*(high-low+1));continue
                start,keys=spec
                assert L<=a0+P*start<=a0+P*hi0<=U and a0+P*(hi0+1)>U
                d=rank_direct(start,hi0,alpha,gamma,low,high)
                b9=rank_nested(start,hi0,alpha,gamma,low,high)
                assert d==b9
                result.extend(d)
            assert len(result)==17
            for i,quantity in enumerate(result):
                counts[i]+=quantity
                expanded[i]+=quantity>0
            rows.append([r,a0,hi0,shallow,shared,alpha,gamma,result])
        assert (any(counts[:15]))==(sum(counts[:15])>0)
        firsts={}
        for j in (16,17):
            qj=3**(2*j+1)
            v0=u_r*(1+3**(2*j))%qj
            qj32=qj*32
            a=crt_32(e32,v0,qj)
            a+=qj32*ceil(L-a,qj32)
            n=max(0,(U-a)//qj32+1)
            firsts[j]=[a,qj32,n]
            end=a+qj32*(n-1)
            assert n>0 and a-qj32<L<=a<=end<=U<end+qj32
            keep,removed=anchors[j]
            if (s,ph) in removed:
                assert counts[j-1]==0
            else:
                old=keep[(s,ph)]
                assert old["native"]==firsts[j]
                assert old["unions"]["after_17_19"]==counts[j-1]
                # Check each endpoint from the previous literal phase.
                for u in (a,end):
                    e=E*u
                    assert EL<=e<=EU and e%32==ph
                    assert (sigma-(D*e)**2)%qj==3**(2*j)
        v=vp(firsts[17][0]-firsts[16][0],3)
        assert v==32
        for i,quantity in enumerate(counts):
            all_counts[i+1]+=quantity
        windows.append(dict(s=s,phase=ph,physical=[L,U],counts=counts,expanded=expanded,
                            states=rows,old_native=firsts))
        if not any(counts[:15]):outside.append([s,ph])

assert len(windows)==74
assert all_counts[16]==1032634136 and all_counts[17]==114737129
assert outside==[[193,17],[577,1],[577,17],[6529,17],[55777,17]]
common_records=sum(any(t[7][:15]) for row in windows for t in row["states"])
shared_only=sum(any(t[7][1:15]) for row in windows for t in row["states"])
expanded_band_count=sum(sum(row["expanded"][:15]) for row in windows)
counts_by_phase=[all_counts[i] for i in range(1,18)]
assert (common_records,shared_only,expanded_band_count,sum(counts_by_phase[:15]))==(
       2427,2427,36405,239186490336069978744440)
assert sum(t[3]!=t[4] for w in windows for t in w["states"])==1064
w193=next(w for w in windows if w["s"]==193 and w["phase"]==1)
t193=next(t for t in w193["states"] if t[0]==2)
assert [32,33] in [key for key,_ in t193[3][1]]
assert [32,33] not in [key for key,_ in t193[4][1]]
assert t193[3][0]==t193[4][0]
# Actual two-phase control and the rejected third term, all in the
# literal in-height, fixed-s, fixed-sign window.
ctl=next(row for row in windows if row["s"]==1326817 and row["phase"]==1)
a=ctl["old_native"][16][0]
b=ctl["old_native"][17][0]
c=2*b-a
assert all(ctl["physical"][0]<=u<=ctl["physical"][1] for u in (a,b,c)) and a<b<c
v_control=[]
for u in (a,b,c):
    e=F*ctl["s"]*u
    assert EL<=e<=EU and e%96==1
    f0=(sigma-(D*e)**2)%Q
    h=vp(f0,3)
    v_control.append([h,f0//3**h%3])
assert v_control==[[32,1],[34,1],[32,2]]
print("D13_CROSS_COUNTS",len(windows)-len(outside),common_records,shared_only,expanded_band_count,
      sum(counts_by_phase[:15]),flush=True)
print("D13_CROSS_ENDPOINTS",all_counts[16],all_counts[17],flush=True)
print("D13_CROSS_CONTROL",a,b,c,v_control,flush=True)
print("D13_CROSS_PHASE_COUNTS",counts_by_phase,flush=True)
packet=dict(scope="qp3 fixed-U exact cross-phase projection at 17/19 and original height",
            period=P,root_modulus=Q,root=root,by_phase=counts_by_phase,
            common_records=common_records,shared_only=shared_only,
            expanded_band_count=expanded_band_count,old_signed_empty=outside,
            control=[a,b,c,v_control],windows=windows)
payload=(json.dumps(packet,sort_keys=True,separators=(",",":"))+"\n").encode()
digest=sha256(payload).hexdigest()
assert digest=="82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
if args.expect: assert Path(args.expect).read_bytes()==payload
if args.receipt:
    with Path(args.receipt).open("xb") as stream: stream.write(payload)
print("D13_CROSS_RECEIPT",digest,flush=True)
