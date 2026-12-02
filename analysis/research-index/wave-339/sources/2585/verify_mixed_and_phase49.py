#!/usr/bin/env python3
"""Exact mixed-residual and high-t phase closures for frozen D=13."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from math import gcd,isqrt,prod,lcm
from hashlib import sha256
from bisect import bisect_left,bisect_right
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from subprocess import run
import sys

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="c28ab1c0dd8af28ec8a75fb2b53f0a01f8573a721d55f6472b37c896e8aea7c3"
with ZipFile(BytesIO(raw)) as archive:
    source=archive.read("verify_residual_classes.py").decode()
    prev_bytes=archive.read("D13_fixed_U_inverse_square_axis.zip")
v={"prev_bytes":prev_bytes}
prefix=source[:source.index("def primes(")]
assert prefix.count("prev=Path(sys.argv[1]).read_bytes()")==1
exec(prefix.replace("prev=Path(sys.argv[1]).read_bytes()","prev=prev_bytes"),v)
N,H,f,g,A,sigma,lo,hi,ez=(v[k] for k in ("N","H","f","g","A","sigma","lo","hi","ez"))
P,red,known,orders=(v[k] for k in ("P","red","known","orders"))
EL,EU=ez
q=797493430081
R=prod(red.values())
assert R%q==0 and R%(q*q)
assert N==f[28]*P*R and gcd(P,R)==1
x=v["x"]
assert [r[-1] for r in x["anchors"]]==[1694572635,337744603]

B1=15000
K=lcm(*range(1,B1+1))
assert K.bit_length()==21628
def montgomery(F,seed,ell):
    u=(seed*seed-5)%F
    v=4*seed%F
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
        a,b=P,dbl(P)
        for ch in bin(k)[3:]:
            z=add(a,b,P)
            if ch=='0':a,b=dbl(a),z
            else:a,b=z,dbl(b)
        return a
    Q=ladder(K,(X,Z))
    assert gcd(Q[1],F)==1
    return gcd(ladder(ell,Q)[1],F)


def trial_prime(p):
    return p>2 and p%2==1 and all(p%d for d in range(3,isqrt(p)+1,2))

def prove_prime(p,known_factors):
    F=prod(known_factors)
    assert (p-1)%F==0 and F*F>p and all(trial_prime(a) for a in known_factors)
    assert pow(2,p-1,p)==1
    assert all(gcd(pow(2,(p-1)//a,p)-1,p)==1 for a in known_factors)

p2,p3=18989666581892763852612577,55432752090077377
prove_prime(p2,(14022781,7717664509))
prove_prime(p3,(269572596143,))
assert trial_prime(q) and p2!=p3 and p2!=q and p3!=q
params=((29,68,148859,p2,red[29]//q),(32,34,84313,p3,red[32]))
for i,s,ell,p0,F in params:
    assert trial_prime(ell) and F%p0==0 and R%(p0*p0)!=0
    M=orders[i]
    assert pow(3,M,p0)==1 and all(pow(3,M//u,p0)!=1 for u in (2,3,17))
    assert montgomery(F,s,ell)==p0
    print("EXACT_INTERNAL_FACTOR",i,p0,s,ell,M,flush=True)

p25=f[25];c=13*H%p25
U=x['U']
C=x['C']
v0=sigma%p25;v1=(sigma+52*A)%p25
def ih(s):return sha256(format(s,'x').encode()).hexdigest()
def ceil(a,b):return -((-a)//b)
def vals(entries,hi):
    out=[(1,0)]
    for i,(p,b) in enumerate(entries):
        out=[(s*p**e,mark+e*3**i) for s,mark in out for e in range(b+1) if s*p**e<=hi]
    return sorted(out)
def local_square(v,p):
    k=0
    while v%p==0:
        assert v
        v//=p;k+=1
    return k%2==0 and (v%8==1 if p==2 else pow(v%p,(p-1)//2,p)==1)
def verify(res):
    ll,hh=ceil(EL,res),EU//res
    left,right=vals(known[:16],hh),vals(known[16:],hh)
    logs=sha256();cnt=Counter();seen=set();height_cases=[]
    for a,mc in left:
        for b,mb in right[bisect_left(right,(ceil(ll,a),)):bisect_right(right,(hh//a,3**17))]:
            e=res*a*b;assert e not in seen;seen.add(e)
            k,rr=divmod(N,e)
            assert rr==0 and EL<=e<=EU and lo<=k<=hi and k%p25==0 and gcd(e,R)==res
            cnt['literal']+=1
            j=x['phase_e'](e)
            if not j:
               logs.update(f'{mc}:{mb}:phase\n'.encode())
               continue
            cnt['phase']+=1
            u2=pow(c*e,2,p25)
            if not all(pow((v-u2)%p25,(p25-1)//2,p25)==1 for v in (v0,v1)):
                logs.update(f'{mc}:{mb}:elliptic\n'.encode());continue
            cnt['elliptic']+=1
            w,place=x['recover'](e,j)
            if not place:
                logs.update(f'{mc}:{mb}:height:{j}:{ih(w)}\n'.encode())
            else:
                cnt['height']+=1
                z2=pow(x['DS'][j][0]*w,2,p25)
                v=(z2*z2-(26*U-(13*H*e)**2)*z2+(13*A)**2)%p25
                logs.update(f'{mc}:{mb}:axis:{j}:{place}:{ih(w)}:{ih(C%w)}:{v}\n'.encode())
                height_cases.append((e,k%864,j,place,ih(w),ih(k),ih(C%w),v))
                assert v and C%w
    row=(res,ll,hh,len(left),len(right),tuple(cnt[key] for key in ('literal','phase','elliptic','height')),logs.hexdigest())
    print("CLASS",row,flush=True)
    print("HEIGHT",height_cases,flush=True)
    return row


def proof_classes():
    rlist=(p3,q*p3,p2,q*p2,p2*p3,q*p2*p3)
    expected=(
      ((873,100,29,2),"a6ab80060005b0281f23b8b69392ef1ce3369a38bbd2dd4255cbc30be644618d"),
      ((124,16,7,2),"daf7c84cae2e8e70964938da5c0eab925f968576253e2c3730211c1a468914f3"),
      ((239,30,13,0),"d644e55571a52dcfd6737e3e7fb875fe274a367346819b91a5d7f82a0687f2ac"),
      ((11,0,0,0),"c4725615ea3b48a78fc94b798ebecd4565398a50fbfd33e139b04421ebd186ba"),
      ((7,1,0,0),"f6ab78830ee0f6720d4140d6ce7373132d9a4b90c24468d9502f842a85cf8ffa"),
      ((0,0,0,0),"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"),
    )
    rows=[verify(r) for r in rlist]
    assert [r[-2:] for r in rows]==list(expected)
    assert sum(r[-2][0] for r in rows)==1254
    assert sum(rows[i][-2][0] for i in (1,3,5))==135
    print("ALL_NEW_RESIDUAL_CLASSES",len(rows),1254,135,flush=True)

# Actual mixed divisor passing the local square tests and signed height.
control_e=6065816916062199861209125813070686788456503315399162885777
def proof_control():
    e=control_e
    k,rem=divmod(N,e)
    assert not rem and EL<=e<=EU and lo<=k<=hi
    assert gcd(e,R)==q*p3 and k%p25==0 and k%864==1
    R0=g*k-13*H*e
    L2=sigma-R0*R0; M2=L2+52*A
    assert min(R0,L2,M2)>0
    assert all(local_square(v,p) for p in (2,3,13,17,19,p25) for v in (L2,M2))
    assert all(isqrt(v)**2!=v for v in (L2,M2))
    w,side=x["recover"](e,2)
    assert x["phase_e"](e)==2 and side=="a"
    assert ih(w)=="97817d1b0467e47ff4b5520cafc26d252c63494527075fcf57e7a7e422860560"
    assert ih(k)=="ec3bbcc58226ddcde07f7b371fd8785917a4b2756ed627a25fb9b075453f8ad6"
    assert C%w and ih(C%w)=="cf69cbcde1646ff57b5ecc149ded88c53ecaffcc5eaafeb4ed87a72cf9bb08c8"
    w2=pow(x["DS"][2][0]*w,2,p25)
    test=(w2*w2-(26*U-(13*H*e)**2)*w2+(13*A)**2)%p25
    assert test==3662350905771592594161235814220717388939018819689832343
    print("MIXED_LOCAL_POSITIVE",e,2,side,ih(k),ih(w),test,flush=True)


def branches(j):
    m=3**(2*j+1)
    a=13*H%m
    c=(sigma-3**(2*j))*pow(a*a,-1,m)%m
    r=1;b=3
    for i in range(1,2*j+1):
        assert (r*r-c)%b==0
        r+=b*((c-r*r)//b*pow(2*r,-1,3)%3)
        b*=3
    assert b==m
    d=32*m
    sides=[]
    for v0 in (r,m-r):
        ph=1 if v0%3==1 else 17
        e0=v0+m*((ph-v0)*pow(m,-1,32)%32)
        assert e0%96==ph and (c-e0**2)%m==0
        sides.append((ph,e0))
    return d,sides
def limbs(j,F):
    d,bs=branches(j)
    L,U=ceil(EL,F),EU//F
    assert gcd(F,d)==1
    for i,e0 in bs:
        u0=e0*pow(F,-1,d)%d
        a=u0+d*ceil(L-u0,d)
        n=max(0,(U-a)//d+1)
        yield i,a,d,n


def product_range(a,step,n):
    if n<=12:
        return prod(a+i*step for i in range(n))
    m=n//2
    return product_range(a,step,m)*product_range(a+m*step,step,n-m)

def stdlib_gcd_scan(inventory,a,step,count):
    batches=0
    for i in range(0,count,64):
        k=min(64,count-i)
        assert gcd(inventory,product_range(a+i*step,step,k))==1
        batches+=1
    return count,batches,0

def native_gcd_scan(bin_path,inventory,a,step,count):
    out=run([bin_path],input=f"{inventory} {a} {step} {count}\n",
            text=True,capture_output=True,check=True)
    fields=out.stdout.strip().split()
    assert len(fields)==4 and fields[0]=="END",out.stdout[:1200]
    return tuple(map(int,fields[1:]))

def proof_high():
    native=None
    if "--native" in sys.argv:
        native=str(Path(sys.argv[sys.argv.index("--native")+1]).resolve())
        if hasattr(sys,"set_int_max_str_digits"):
            sys.set_int_max_str_digits(0)
        # Exact positive/negative exercise of the worker on a real quotient.
        u=control_e//q
        out=run([native],input=f"{R//q} {u} 1 1\n",
                text=True,capture_output=True,check=True)
        assert out.stdout.splitlines()==[f"HIT 0 {p3}","END 1 1 1"]
        assert native_gcd_scan(native,R//q,1,1,1)==(1,1,0)

    expected={49:(23677511,23677511)}
    mixed={37:(8385308,8385308),38:(931701,931701),39:(103522,103522),
      40:(11502,11502),41:(1278,1278),42:(142,142),43:(16,16),
      44:(2,1),45:(1,0),**{j:(0,0) for j in range(46,50)}}
    bundles=[(1,49,R,expected[49])]+[(q,j,R//q,mixed[j]) for j in range(37,50)]
    jobs=[]
    for F,j,inventory,counts in bundles:
        lanes=list(limbs(j,F))
        assert tuple(row[3] for row in lanes)==counts
        jobs.extend((F,j,inventory,phase,start,step,n) for phase,start,step,n in lanes)

    def scan(job):
        F,j,inventory,phase,start,step,n=job
        out=(native_gcd_scan(native,inventory,start,step,n) if native
             else stdlib_gcd_scan(inventory,start,step,n))
        assert out==(n,ceil(n,64),0)
        print("PHASE_LIMB",F,j,phase,*out,flush=True)
        return out

    if native:
        with ThreadPoolExecutor(5) as pool:
            rows=list(pool.map(scan,jobs))
    else:
        rows=list(map(scan,jobs))
    assert sum(row[0] for row in rows[:2])==47355022
    assert sum(row[0] for row in rows[2:])==18866942
    assert sum(row[1] for row in rows)==1034729
    print("EXACT_HIGH_PHASES",47355022,18866942,1034729,flush=True)

if __name__=="__main__":
    proof_classes()
    proof_control()
    proof_high()
