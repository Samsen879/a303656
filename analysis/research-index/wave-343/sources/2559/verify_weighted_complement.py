#!/usr/bin/env python3
"""Exact quotient ranges and weighted square constraints on the frozen D=13 bridge."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from hashlib import sha256
from math import gcd,isqrt,prod,lcm
from functools import lru_cache
from collections import Counter
import sys

previous=Path(sys.argv[1]).read_bytes()
assert sha256(previous).hexdigest()=="ef0be87670d83973e00a3e527cfcf0676347c667e0e8055a10759d63bdfc6e91"
with ZipFile(BytesIO(previous)) as archive:
    source=archive.read("verify_192bit_order_factors.py").decode()
    parent_bytes=archive.read("D13_fixed_U_primitive_divisor_gap.zip")
base={"parent_bytes":parent_bytes}
prefix=source[:source.index("def prime_power_lcm")]
assert prefix.count("old_bytes=Path(sys.argv[1]).read_bytes()")==1
exec(prefix.replace("old_bytes=Path(sys.argv[1]).read_bytes()","old_bytes=parent_bytes"),base)
f,q,H,N,ez,g,A,sigma,lo,hi=(base[k] for k in ("f","q","H","N","ez","g","A","sigma","lo","hi"))
assert ez==(6052340913597920775225260228174851431103096879347420921089,
            6182504721181719864649965336131991909024182184542026695705)
n0=base["N0"]
EL,EU=ez
assert H*N==n0 and H==f[34]*f[36] and gcd(H,N)==1 and f[28]>EU
assert 289==gcd(N,17**3) and N%19 and g%27==0
assert (sigma+52*A)%17**3==289
orders={29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
small={29:(1326817,689735055169),32:(1069228162081,),33:(2084833,),35:(3650447809,)}
extra=(1326817,2084833,689735055169,1069228162081,3650447809)
known=q[:28]+[(p,1) for p in extra]
P=prod(p**a for p,a in known)
prime_small=base["env"]["prime_small"]
assert all(prime_small(p) for p in extra)
red={}
for i,M in orders.items():
    r,rem=divmod(f[i],prod(small.get(i,())))
    assert rem==0 and gcd(r,P)==1
    phi3=base["env"]["env"]["phi3"]
    assert phi3(M)%f[i]==0 and gcd(f[i],M)==1
    red[i]=r
assert N==f[28]*P*prod(red.values())

def ih(n):
    return sha256(format(n,"x").encode()).hexdigest()

def ceil(a,b):
    return -((-a)//b)

def intprod(offset,step,lo,hi):
    if hi-lo<=32:
        return prod(offset+step*j for j in range(lo,hi))
    mid=(lo+hi)//2
    return intprod(offset,step,lo,mid)*intprod(offset,step,mid,hi)

def batch(F,offset,step,L,U):
    left=ceil(L-offset,step)
    right=(U-offset)//step+1
    out=[]
    digest=sha256()
    count=0
    for a in range(left,right,1024):
        b=min(right,a+1024)
        d=gcd(F,intprod(offset,step,a,b))
        if d!=1:
            out.append(d)
        digest.update(f"{a}:{b}:{d}\n".encode())
        count+=1
    return max(0,right-left),count,out,digest.hexdigest()

Rcut=EU//2**160
assert Rcut==4230241392
expected=(
 (1728039,1688,"89ce63659cd79a3c229fefff628ac27b32db73f120984bc5abcac7d230ed7524"),
 (1546140,1510,"6bffaebbdb21fb76138b9686a81c7b7cbb2572be6b6c1f7d3dc32b8c0421cace"),
 (818545,800,"99f621138e874aa5518874f929cea14d91e227be91d8b699f8d01c995eb48fae"),
 (576013,563,"3ae43c86f78bb7376ccb700013d8d7d2df65c7569e2e898b9535978275f3c51e"),
 (515380,504,"f24987cf834630f6f9b74a932f8540b88c31c8cbb0753e41f98ffc005f79fe4b"),
 (90949,89,"043454ea9303e6323663b96e60e9e04cd64c963c1b8a4b19456bfacc62855881"),
)
for (i,M),(terms,batches,digest) in zip(orders.items(),expected):
    row=batch(red[i],1,M,2,Rcut)
    assert row==(terms,batches,[],digest)
    print("COMPLETE_QUOTIENT_LANE",i,row,flush=True)


sq={p:{a*a%p for a in range(p)} for p in (9,27,17,19)}
const={m:(sigma%m,(sigma+52*A)%m) for m in sq}
t17c=g*(N//289)%17
d17c=13*H%17
t19c=g*N%19
d19c=13*H%19
r3c=13*H%27
def both(m,R):
    a,b=const[m]
    return (a-R*R)%m in sq[m] and (b-R*R)%m in sq[m]
@lru_cache(None)
def read(s):
    r3=r3c*s%27
    j=2 if s%289==0 else (1 if s%17==0 else 0)
    sx=s//17**j
    t=t17c*pow(sx,-1,17)%17
    r=d17c*(sx%17)%17
    if j==0: pass17=both(17,r)
    elif j==2:pass17=both(17,t)
    else:pass17=(1-(t-r)**2)%17 in sq[17]
    r19=(t19c*pow(s,-1,19)-d19c*s)%19
    return (both(9,r3),both(27,r3),pass17,both(19,r19))
roles=({31},{29,30,31,35},{30,33},{29,32})

mins={i:1+o*((Rcut-1)//o+1) for i,o in orders.items()}

Smax=ez[1]//min(mins.values())
assert f[25]>Smax and all(f[i]*f[j]>Smax for i in (22,23,24) for j in (22,23,24) if i<j)
def support_flags(code):
    for mask in range(1,1<<len(orders)):
       J={i for j,i in enumerate(orders) if mask>>j&1}
       if all(code>>p&1 or (J&k) for p,k in enumerate(roles)):
           yield prod(mins[i] for i in J),tuple(sorted(J))
weights=[min(support_flags(i))[0] for i in range(16)]
def code_s(s):
    return sum(v<<i for i,v in enumerate(read(s%(27*17**3*19))))
def gen(index):
   u=f[index]
   vals=[1]
   H0=Smax//u
   for h,(p,e) in enumerate(known):
       if h==index or p>H0:continue
       vals=[a*p**v for a in vals for v in range(e+1) if a*p**v<=H0]
   return sorted(u*a for a in vals)
assert min(mins.values())==4230241777
assert Smax==1461501504428483134582301520335061432358451738807
assert weights[0]==75700019314571309430196771793
assert EU//weights[0]==81671111542129617751120964689
s_triple=f[24]*577
assert P%s_triple==0 and code_s(s_triple)==0 and s_triple*weights[0]>EU
print("THREE_BLOCK_EXCLUSION",s_triple,weights[0],EU//weights[0],flush=True)
expect_families={
    22:(8301,3239,"60d2b9e2c05b955891b13a2f95409773ffd29546b2bfd9085910e1b2449d5aa9"),
    23:(8279,3172,"cac56be28771265aa1f18fc88872fd3c07b86d41e8c3fff94973c6ad5f973744"),
    24:(7582,2886,"743a38f4e316433be199f16614aceba3b99cb7ac3c4347d17a2b26a258eea307"),
}

for j in (22,23,24):
    vals=gen(j); ctr=Counter(); md=sha256()
    for s in vals:
        c=code_s(s)
        bad=s*weights[c]>ez[1]
        ctr[c,bad]+=1
        md.update(f'{s}:{c}:{int(bad)}\n'.encode())
    row=(len(vals),sum(v for (c,b),v in ctr.items() if b),md.hexdigest())
    assert row==expect_families[j]
    print("WEIGHTED_SUPPORT",j,row,flush=True)


s=17*f[21]*f[23]
assert P%s==0 and s==89952594440299967593277102856266467110843079681
assert read(s)==(False,False,True,True)
assert [J for weight,J in support_flags(code_s(s)) if len(J)==1]==[(31,)]
L,U=ceil(EL,s),EU//s
assert (L,U)==(67283672598,68730699316)
assert Rcut<L<=U<(Rcut+1)**2
M=orders[31]
step=lcm(27,96,M)
assert U<(Rcut+1)*(M+1)
lanes=tuple(r for r in range(1,step,M)
    if r%96 in (1,17) and both(27,r3c*((s%27)*(r%27)%27)))
assert step==279072 and lanes==(31009,56849,124033,242897)
for lane in lanes:
    row=batch(red[31],lane,step,L,U)
    assert row==(5185,6,[],"cda8f66f18d0928889f5f224b9b52e2ee7a3094f965d7a25ea30bbe268147ad5")
    print("FIXED_KNOWN_PART_LANE",L,U,lane,step,row,flush=True)

# A known exact prime serves as a positive control for factor extraction.
rho=3650447809
assert rho<Rcut
assert batch(f[35],1,orders[35],3650447000,3650448000)==(
    1,1,[rho],"4699874e7e6c9776fca3878ea055eb8c5502c3a989f75a954d04ab731a63280c")
assert batch(red[35],1,orders[35],3650447000,3650448000)[2]==[]

# Literal in-height shallow complement for the same prime allocation.
e=6169001160531375746695993141384335776480390994187720841953
k,rem=divmod(N,e)
assert not rem and EL<=e<=EU and lo<=k<=hi and k%864==305
assert P%e==0 and e%rho==0 and e//rho>=2**160 and k*(H*e)==n0
assert ih(k)=="aff4b8d71da7ac55c7f549881b3908e9f3ee30a652316a228069d224baecc0cd"
R=g*k-13*H*e
L2,M2=sigma-R*R,sigma-R*R+52*A
assert R>0 and L2>0 and M2>0
assert (L2%29,M2%29)==(25,10)
assert all(isqrt(v)**2!=v for v in (L2,M2))
print("LITERAL_SHALLOW_NEGATIVE",e,k%864,29,L2%29,M2%29,ih(k),flush=True)
