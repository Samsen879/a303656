#!/usr/bin/env python3
"""Signed ordinary-height and mandatory-prime constraints for one frozen D=13 bridge."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from math import gcd,isqrt,prod
from hashlib import sha256
from concurrent.futures import ProcessPoolExecutor
from collections import Counter
import sys

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="c34f5af38cbeb7c3d6b16611b2e3dbfeddf24e85b7a7d6a3876aecf41d784d2f"
with ZipFile(BytesIO(raw)) as archive:
    source=archive.read("verify_weighted_complement.py").decode()
    frozen_predecessor=archive.read("D13_fixed_U_192bit_order_factors.zip")
x={"frozen_predecessor":frozen_predecessor}
prefix=source[:source.index("Rcut=")]
assert prefix.count("previous=Path(sys.argv[1]).read_bytes()")==1
exec(prefix.replace("previous=Path(sys.argv[1]).read_bytes()","previous=frozen_predecessor"),x)
N,H,q,f,g,A,sigma,lo,hi,ez=(x[k] for k in ("N","H","q","f","g","A","sigma","lo","hi","ez"))
Nres=prod(x["red"].values())
assert tuple(x["red"])==(29,30,31,32,33,35)
assert N==prod(q0**v for q0,v in x["known"])*f[28]*Nres
assert A%3**22610==0 and A%3**22611!=0
assert g==3**22610 and H%3 and sigma%3==1
EL,EU=ez
assert EL==(N+hi-1)//hi and EU==N//lo


def ih(n):return sha256(format(n,'x').encode()).hexdigest()
EL,EU=ez
def floor_axes(e):
    Rn=g*N-13*H*e*e
    u=sigma*e*e-Rn*Rn
    v=u+52*A*e*e
    assert Rn>0 and u>0
    def a_le(t):
        z=13*t*t-A
        return z<=0 or (z*e)**2<=t*t*u
    def b_le(t):
        z=13*A-t*t
        return z>=0 and (z*e)**2>=t*t*u
    a=(isqrt(u)+isqrt(v))//(26*e)
    b=(isqrt(v)-isqrt(u))//(2*e)
    a+=a_le(a+1)
    b+=int(b_le(b+1))-int(not b_le(b))
    assert a_le(a) and not a_le(a+1) and b_le(b) and not b_le(b+1)
    ra=(13*a*a-A)
    rb=(13*A-b*b)
    ae=ra>=0 and (ra*e)**2==a*a*u
    be=rb>=0 and (rb*e)**2==b*b*u
    return (a,a+int(not ae),b,b+int(not be))
row0,row1=map(floor_axes,(EL,EU))
left,right=row0[1],row1[0];lowb,highb=row1[3],row0[2]
assert left<right and lowb<highb
assert tuple(ih(v) for v in (left,right,lowb,highb))==(
    "17dd1f97b0e096d83a0f737a6a855ddef9b981ec99831645c0f1a3074f3e5946",
    "81820b1cf0c905ed696e9c6fec87d39a74c03252e5fae4374c2f418145d892b5",
    "845a2acd912e0aea246b863c96e98a03a2acf6765a9c52683bfb5eb13fb6c09e",
    "c2194f83b758eba0801d146815c2902fffd7981f2f60a0f3c094a84429fdf97c")
print("SIGNED_AXIS_RANGES",tuple(ih(v) for v in (left,right,lowb,highb)),flush=True)

def phase(target,m):
    Mod=3**m
    c=target*pow((13*H)**2,-1,Mod)%Mod
    assert c%3==1
    u=1; t=3
    for j in range(1,m):
        u+=t*((c-u*u)//t*pow(2*u,-1,3)%3)
        t*=3
    assert t==Mod and (u*u-c)%Mod==0
    for v in (u,(-u)%Mod):
        k=1 if v%3==1 else 17
        s=v+Mod*((k-v)*pow(Mod,-1,32)%32)
        step=32*Mod
        s+=step*(-((s-ez[0])//step))
        assert ez[0]<=s<ez[0]+step and s%96==k
        cnt=max(0,(ez[1]-s)//step+1)
        yield s,step,cnt,k
def pprod(start,step,n):
    if n<=12:return prod(start+j*step for j in range(n))
    h=n//2
    return pprod(start,step,h)*pprod(start+step*h,step,n-h)
batch=32
def test(task):
    kind,z=task;s,step,cnt,k=z
    D=sha256()
    batches=0
    for i in range(0,cnt,batch):
        a=s+step*i;size=min(batch,cnt-i)
        h=gcd(Nres,pprod(a,step,size))
        batches+=1
        assert h==1, (kind,k,i,h)
        D.update(f'{i}:{size}:{h}\n'.encode())
    return kind,k,cnt,batches,D.hexdigest()


p=f[25]
assert p==60766904630267024548278138793713910203082194253185796129
assert p%4==1 and gcd(p,13*H)==1
assert gcd(p,Nres*x["P"]//p)==1 and p>x["EU"]//min(
    1+M*((4230241392-1)//M+1) for M in x["orders"].values())
# The preceding interval theorem proves r>4230241392. The known part
# s cannot contain p, and r has prime support in Nres, so p|k for any
# candidate satisfying the preceding certificate.
b=13*H%p
A1,A2=sigma%p,(sigma+52*A)%p
def chi(y):
    c=pow(y%p,(p-1)//2,p)
    assert c in (0,1,p-1)
    return -1 if c==p-1 else c
assert (chi(A1),chi(A2),chi(A1-A2))==(-1,1,-1)
Cupper=(p-3+isqrt(4*p))//4
cycles,tail=divmod(EU-EL+1,p)
height_bound=cycles*Cupper+tail
assert cycles==2 and height_bound==39013450638398552602287899774364925607629656760675926237
assert 10*height_bound<3*(EU-EL+1)
print("MANDATORY_PRIME_SIGN_BOUND",p,Cupper,cycles,tail,height_bound,flush=True)

controls=(
 (6139993620704126512141432758797677197159588349388272060241,289,(-1,1),
  "1288f3b2074da91d1c720564f6ab507f9935df98835109ec3fa3690e79c742c8"),
 (6066862372526907231813353821255792527534314264299562584033,305,(1,-1),
  "a5e3b836c87c86dc8bb9038b470f01239b72266e9f90d4b5b11fc81378e68c5c"),
 (6158778830363763812441625602390597910095919030700803552961,305,(-1,-1),
  "3fcd293b04c5ed7c3e54d4eb0d6ba32d44502c3d5f43fa594b5f5ae051b02901"),
 (6062688418382188697073057704336370529249798419164913954817,305,(1,1),
  "01c398a91ad07b1eacad1b4f4c86c8b004bcda6919fefe26a457176cd21de1df"),
)
for e,j,signs,digest in controls:
    k,rem=divmod(N,e)
    assert rem==0 and EL<=e<=EU and lo<=k<=hi and k%p==0
    assert k%864==j and ih(k)==digest and k*H*e==x["n0"]
    R=g*k-13*H*e
    L2=sigma-R*R
    M2=L2+52*A
    assert R>0 and L2>0 and M2>0
    assert (chi(L2),chi(M2))==signs
    assert (L2%p,M2%p)==((A1-(b*e)**2)%p,(A2-(b*e)**2)%p)
    assert all(isqrt(v)**2!=v for v in (L2,M2))
print("TRUE_DIVISOR_SIGN_CONTROLS",len(controls),tuple(row[2] for row in controls),flush=True)


def main():
    tasks=[(kind,lane) for kind,t,m in (("deep",sigma,102),("j50",sigma-3**100,101))
        for lane in phase(t,m)]
    expected=[
       ("deep",1,876945,27405,"ff71cefb7c247460a8d2501659a5ba8e3c18f83f6a4a9059cff168895ae56149"),
       ("deep",17,876945,27405,"ff71cefb7c247460a8d2501659a5ba8e3c18f83f6a4a9059cff168895ae56149"),
       ("j50",1,2630835,82214,"c9378f99b98de0d377e9006c4e7a3ca617ca8de1d064c0e4cf91cc4de245e45d"),
       ("j50",17,2630834,82214,"a7b7eca26df2b8f92bb2a7456927c4d5cd81689755d2d5b0f0eab16778e4e886"),
    ]
    if "--parallel" in sys.argv:
        with ProcessPoolExecutor(4) as pool:
            actual=list(pool.map(test,tasks))
    else:
        actual=list(map(test,tasks))
    assert actual==expected
    for row in actual:
        print("EXACT_PHASE_SHEET",row,flush=True)
    assert sum(r[2] for r in actual)==7015559
    print("SIGNED_V3_BOUND",1,49,22561,22609,flush=True)
    for e0,step,n,j in phase(sigma,106):
        signs=Counter((chi(A1-(b*e)**2),chi(A2-(b*e)**2))
            for e in range(e0,e0+step*n,step))
        expected=({(-1,1):2615,(1,-1):2751,(1,1):2712,(-1,-1):2749} if j==1 else
                  {(-1,-1):2631,(-1,1):2666,(1,1):2765,(1,-1):2765})
        assert n==10827 and signs==expected
        print("MANDATORY_PRIME_PHASE_CONTROL",j,n,tuple(sorted(signs.items())),flush=True)

if __name__=="__main__":
    main()
