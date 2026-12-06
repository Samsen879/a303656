#!/usr/bin/env python3
"""Exact closure of native complement subclasses on the frozen D=13 bridge."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from math import gcd,isqrt,prod
from hashlib import sha256
from itertools import product
from bisect import bisect_left,bisect_right
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import sys

prev=Path(sys.argv[1]).read_bytes()
assert sha256(prev).hexdigest()=="ec2f867207d37363ad84c91d9ca85cbd27c026872dc06505bb7af660e5a9bb13"
with ZipFile(BytesIO(prev)) as z:
    source=z.read("verify_inverse_square_axis.py").decode()
    prev_height=z.read("D13_fixed_U_signed_height_phase.zip")
x={"prev_height":prev_height}
prefix=source[:source.index("def v_p")]
assert prefix.count("raw25=Path(sys.argv[1]).read_bytes()")==1
exec(prefix.replace("raw25=Path(sys.argv[1]).read_bytes()","raw25=prev_height"),x)
N,H,f,g,A,sigma,lo,hi,ez=(x[k] for k in ("N","H","f","g","A","sigma","lo","hi","ez"))
anc=x["z"]["x"]
P=anc["P"]
red=anc["red"]
known=anc["known"]
orders=anc["orders"]
EL,EU=ez
anchor_records=x["anchors"]
assert [row[-1] for row in anchor_records]==[1694572635,337744603]
assert tuple(red)==(29,30,31,32,33,35)
R_prod=prod(red.values())
assert N==f[28]*P*R_prod and gcd(P,R_prod)==1
assert (EL,EU)==((N+hi-1)//hi,N//lo)

def ih(n):
    return sha256(format(n,"x").encode()).hexdigest()


def primes(limit):
    mark=bytearray(b'\1')*(limit+1);mark[:2]=b'\0\0'
    for p0 in range(2,isqrt(limit)+1):
        if mark[p0]:mark[p0*p0::p0]=b'\0'*((limit-p0*p0)//p0+1)
    return [i for i in range(2,limit+1) if mark[i]]
def lcm_upto(n):
    weights=[]
    for p0 in primes(n):
      h=p0
      while h*p0<=n:h*=p0
      weights.append(h)
    return prod(weights)
F=red[29]
cs=640767608928763511375812082531111942892858101289025722565696580851803336969168692498720572180960561464541464084355382082961735657118406115836806782815527223564879989780822457790213412483187458590271149926738553958955129330588526684468244880912617067003352346965700960094070027469465940122865222495149675500233713953351797720026756884187832366
u=(cs*cs-5)%F
v=4*cs%F
X,Z=pow(u,3,F),pow(v,3,F)
c=pow(v-u,3,F)*(3*u+v)*pow(16*X*v,-1,F)%F
def dbl(P):
    x,z=P
    a,b=pow(x+z,2,F),pow(x-z,2,F)
    r=(a-b)%F
    return a*b%F,r*(b+c*r)%F
def add(P,Q,R):
    x,z=P; y,w=Q; s,t=R
    a=(x+z)*(y-w)%F
    b=(x-z)*(y+w)%F
    return t*pow(a+b,2,F)%F,s*pow(a-b,2,F)%F
def ladder(k,P):
    assert k>=1
    a,b=P,dbl(P)
    for ch in bin(k)[3:]:
        h=add(a,b,P)
        if ch=='0':a,b=dbl(a),h
        else:a,b=h,dbl(b)
    return a
K0=lcm_upto(6000)
assert K0.bit_length()==8640
Q=ladder(K0,(X,Z))
assert gcd(Q[1],F)==1
qprime=797493430081
assert all(qprime%d for d in range(3,isqrt(qprime)+1,2)) and qprime%2==1
assert F%qprime==0 and F%(qprime*qprime)!=0
assert pow(3,2448,qprime)==1 and all(pow(3,2448//l,qprime)!=1 for l in (2,3,17))
p2=8820-179
assert p2==8641 and p2 in primes(8641)
assert gcd(ladder(p2,Q)[1],F)==qprime
assert gcd(ladder(8820+179,Q)[1],F)==1
print("EXACT_ECM_FACTOR",29,qprime,6000,p2,x["ih"](Q[1]),flush=True)


def divceil(a,b):return -((-a)//b)
r0=qprime
s_cap=EU//r0
p25=f[25]
U=x['U']
C=x['C']
def vals(entries,cap):
  out=[(1,0)]
  for a,(p,z) in enumerate(entries):
     out=[(s*p**j,mask+j*3**a) for s,mask in out for j in range(z+1) if s*p**j<=cap]
  return sorted(out)
left,right=vals(known[:16],s_cap),vals(known[16:],s_cap)
ll,hh=divceil(EL,r0),EU//r0
print('prime', r0,r0.bit_length(),'lists',len(left),len(right),ll,hh)
ct=Counter(); logs=sha256(); seen=set()
K=13*H%p25
S0=sigma%p25; S1=(sigma+52*A)%p25
def signs(e):
  w=(K*(e%p25))%p25
  return pow((S0-w*w)%p25,(p25-1)//2,p25),pow((S1-w*w)%p25,(p25-1)//2,p25)
for a,code in left:
 for b,cod2 in right[bisect_left(right,(divceil(ll,a),)):bisect_right(right,(hh//a,3**len(known[16:])))]:
    e=a*b*r0
    assert e not in seen
    seen.add(e)
    k,rem=divmod(N,e)
    assert rem==0 and k%p25==0 and lo<=k<=hi and gcd(e,R_prod)==r0
    ct['all']+=1
    j=x['phase_e'](e)
    if not j:
        logs.update(f'{code}:{cod2}:phase\n'.encode());continue
    ct['phase']+=1
    if signs(e)!=(1,1):
        logs.update(f'{code}:{cod2}:elliptic\n'.encode());continue
    ct['elliptic']+=1
    w,side=x['recover'](e,j)
    rec=(e,k%864,j,side,ih(w),ih(k),ih(C%w),w%2)
    if not side:
        logs.update(f'{code}:{cod2}:height:{j}:{ih(w)}\n'.encode());continue
    ct['height']+=1
    rem=C%w
    z2=(x['DS'][j][0]*w)**2%p25
    pr=(z2*z2-(26*U-(13*H*e)**2)*z2+(13*A)**2)%p25
    logs.update(f'{code}:{cod2}:axis:{j}:{side}:{ih(w)}:{ih(rem)}:{pr}\n'.encode())
    print('HEIGHT',rec,'quartic',pr,flush=True)
    assert rem and pr
assert tuple(ct[k] for k in ("all","phase","elliptic","height"))==(1622,212,56,5)
digest=logs.hexdigest()
assert digest=="28d4ccaa44e376922cce2e370a1747df69a1328c0d7bf042309ba03fdff3c784"
print("FULL_RESIDUAL_PRIME_CLASS",r0,tuple(ct[k] for k in ("all","phase","elliptic","height")),digest,flush=True)


def local_square(v,p):
    j=0
    while v%p==0:
        assert v
        v//=p
        j+=1
    return j%2==0 and (v%8==1 if p==2 else pow(v%p,(p-1)//2,p)==1)

# A new literal residual divisor gives all old local square passes, and
# its unique restored signed a still fails the coupled quartic and division.
e=6171786074026104821148274869221093214129258578226949286593
k,rem=divmod(N,e)
assert not rem and EL<=e<=EU and lo<=k<=hi and gcd(e,R_prod)==qprime
assert k%864==305 and k%p25==0 and x["phase_e"](e)==1
Rcoord=g*k-13*H*e
L2=sigma-Rcoord*Rcoord
M2=L2+52*A
assert Rcoord>0 and L2>0 and M2>0
assert all(local_square(v,p) for v in (L2,M2) for p in (2,3,13,17,19,p25))
assert all(isqrt(v)**2!=v for v in (L2,M2))
w,side=x["recover"](e,1)
assert (side,ih(w),ih(C%w))==(
   "a","cfb6544f1426d15cdd62f93b7f14785800ad243f1fe1b1ab4bcb9b948f4957bd",
   "90a88f29b04153c0f1394b84942d00aebaf77598f3e8286d623ca280fed87034")
Z2=(x["DS"][1][0]*w)**2%p25
Z4=(Z2*Z2-(26*U-(13*H*e)**2)*Z2+(13*A)**2)%p25
assert C%w and Z4==54480703506930591259658467160042276874038912828703904308
print("NEW_RESIDUAL_LOCAL_POSITIVE",e,ih(k),ih(w),Z4,flush=True)

def ceil(a,b):return -((-a)//b)
def lanes(j):
    m=3**(2*j+1)
    a=13*H%m
    c=(sigma-3**(2*j))*pow(a*a,-1,m)%m
    r=1;step=3
    for _ in range(1,2*j+1):
        r+=step*((c-r*r)//step*pow(2*r,-1,3)%3)
        step*=3
    assert (r*r-c)%m==0 and step==m
    return 32*m,tuple(v+m*(((1 if v%3==1 else 17)-v)*pow(m,-1,32)%32) for v in (r,m-r))
def mulrange(a,d,n):
    if n<=12:return prod(a+i*d for i in range(n))
    k=n//2
    return mulrange(a,d,k)*mulrange(a+k*d,d,n-k)
R=R_prod
def check(t):
    F=f[t]
    EI0,EI1=ceil(EL,F),EU//F
    assert gcd(F,R)==1
    md=sha256();out=[];total=0;groups=0;residual=[]
    for j in range(22,50):
        M,cs=lanes(j)
        inv=pow(F,-1,M)
        nct=0;pieces=0
        for e0 in cs:
            r0=e0*inv % M
            start=r0+M*ceil(EI0-r0,M)
            count=max(0,(EI1-start)//M+1)
            for b in range(0,count,64):
                 m=min(64,count-b)
                 G=gcd(R,mulrange(start+b*M,M,m))
                 md.update(f'{j}:{b}:{m}:{G}\n'.encode())
                 if G!=1:
                    for h in range(b,b+m):
                        u=start+h*M
                        if gcd(u,G)>1:
                            e=F*u
                            residual.append((j,e,N%e==0))
                 groups+=1
                 pieces+=1
            nct+=count
        total+=nct
        if nct:out.append((j,nct,pieces))
    return t,total,groups,md.hexdigest(),out,residual


def main():
    if "--parallel" in sys.argv:
        with ProcessPoolExecutor(3) as ex:
            res=list(ex.map(check,(22,23,24)))
    else:
        res=list(map(check,(22,23,24)))
    want=[
      (22,1598165,24983,"7014cb1774d02b456f4ffb2ccae1d90085e39b5b3194777aa416aa23d9fcc2fa"),
      (23,1563248,24434,"9506104baf2142160d46f99648a67574521e6e38a92c2b53ad12da7c92fbe603"),
      (24,749110,11715,"ada5e046a31f6e80c89b2cfc51decb4afb1843f0e043d35bad9dd891db5dab08"),
    ]
    assert [r[:4] for r in res]==want and all(not r[-1] for r in res)
    assert sum(r[1] for r in res)==3910523
    for row in res:
        print("LIMB_PHASE_EXCLUSION",row,flush=True)

if __name__=="__main__":
    main()
