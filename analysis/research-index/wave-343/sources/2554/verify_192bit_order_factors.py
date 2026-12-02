#!/usr/bin/env python3
"""Replay the frozen 192-bit complement and exact order factor certificates."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from math import gcd,isqrt,prod
from hashlib import sha256
from itertools import product
import json
import sys

old_bytes=Path(sys.argv[1]).read_bytes()
assert sha256(old_bytes).hexdigest()=="93c3a31f6cd852160ad64e5e04c17f6ba7166368b055ca77b2e9453ad44f2df5"
old_gap=ZipFile(BytesIO(old_bytes))
common_order_bytes=old_gap.read("D13_fixed_U_common_order_bridge.zip")
script=old_gap.read("verify_divisor_gap.py").decode()
base=script[:script.index("orders={")]
assert base.count("Path(sys.argv[1]).read_bytes()")==1
env={"common_order_bytes":common_order_bytes}
exec(base.replace("Path(sys.argv[1]).read_bytes()","common_order_bytes"),env)
tag_list=[r[-1] for r in env["env"]["records"]]
assert tag_list==[1694572635,337744603]
g,A,N0,C2,D3,f,q,lo,hi,sigma=(env[k] for k in ("g","A","N0","C2","D3","f","q","lo","hi","sigma"))
H=f[34]*f[36]
N=N0//H
assert H*N==N0 and gcd(H,N)==1
ez=((N+hi-1)//hi,N//lo)
def ih(x):
    return sha256(format(x,"x").encode()).hexdigest()
assert [x.bit_length() for x in ez]==[192,192]
assert tuple(map(ih,ez))==(
    "d60e31a96c5320f8385fcd6f0af76cee845307d9ab28659f1718922b3649fc96",
    "1ff1f5b400a7c95e98f3a3985131e8e45f420d908b4d38b33fb3c8632bae9755")
print("ORIGINAL_CONTROLS",tuple(tag_list),flush=True)

def point_add(N,a,P,Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y=P
    u,v=Q
    if x==u:
        if (y+v)%N==0:
            return None
        assert y==v
        slope=(3*x*x+a)*pow(2*y,-1,N)%N
    else:
        slope=(v-y)*pow(u-x,-1,N)%N
    z=(slope*slope-x-u)%N
    return z,(slope*(x-z)-y)%N

def point_mul(N,a,k,P):
    Q=None
    while k:
        if k&1:
            Q=point_add(N,a,Q,P)
        k>>=1
        if k:
            P=point_add(N,a,P,P)
    return Q

prime_small=env["prime_small"]
chain=json.loads("[[3684063449452532878552747233314607170371686781714685684919296996888860672938907435729737775123681, 2376713885932662546194833294065912833569671869140011483122854547692930692601214813612271603931187, 356454774137597404612306451605739498922552318855112427108804032832333570754507397164935144246231, 2425161391767094953251656371910281154733757177568810774253627461801038565654796197857890684437750, 1397918594657436792182734474130083068703366336175851023977112476974645782621752951839417951916487, 11212949549437405120994738397232147639877371306035335860486239844274705913957839273], [11212949549437405120994738397232147639877371306035335860486239844274705913957839273, 3683135868194207976091458226577587443006142158512173848758426205309476235161103, 2455423912129471984060972151051724962004094772341449232505617470206317490107402, 6358466930102472474140447094608426219310230839628088904240226395107748606999115767, 2960924291658881412731484030343643227894278204171124710677096636909841670657621972, 31750428417334416285567516040174957002023075878591230809237555525707491187777], [31750428417334416285567516040174957002023075878591230809237555525707491187777, 8064745519187298443110353340081994746775469856005668876655628009428836290778, 26543449291014476485785246253504634499199030489731266457262122356757551652370, 26562810899448147906958328450703411728533301556058466596040675056043240085820, 1692588407547492948801691947246203999385693065506060698135296507279939556650, 299760170061232044046959809019423484306329085940292204611730674017], [299760170061232044046959809019423484306329085940292204611730674017, 256945190201172323038132526080924657620080146204846927923988276901, 71376736780370867343101747714141943644610402156467217078748626595, 256827723232947449877736027398180868820100699228290063831454164079, 151394277840772044259268434286253546625799138475914478202017407688, 1794057934950666092389860304751607877509222873685676688011641], [1794057934950666092389860304751607877509222873685676688011641, 1420434033694824955173043221298343292462062737357482840048680, 348936710812994605985408712615026235804967533676429664028573, 1696361726766978191793498410222107285462187466089579195426387, 884991363653601121893281072927196624373312967013333277481483, 9031250616414125811174730957717628607972674190191520659], [9031250616414125811174730957717628607972674190191520659, 5974218802686592930864135267616766837484454376617181464, 4955208198110748637427270037583146247321714438759068399, 225384901254544168646646652666346831573500299506811898, 500441761535687517216875286787627527575756784176879513, 15281303919482446381006312966973131416400581607539151], [15281303919482446381006312966973131416400581607539151, 10269180757725272449198289966350161194019998710854248, 5257057595968098517390266965727190971639415814169345, 1864180693359662823416410502765239720593121616892484, 14706530517890574458371079595726048544066154406308913, 69088079583977325020982354602322200231491], [69088079583977325020982354602322200231491, 10318298559003143771397009229080668403588, 13757731412004191695196012305440891204784, 12666321620156202747160582355028058597278, 12895183138689791998967051844477465558759, 2038512338852778579258084359837], [2038512338852778579258084359837, 379593225459337131224313745262, 932566263257150947235570616787, 872895930354105605262353148334, 148306918236308303095315514449, 40277121144948322111], [40277121144948322111, 25742334458418700908, 17161556305612467272, 19175116313284810467, 20722411594096967891, 29720434321], [29720434321, 7351339635, 24189389669, 17868806748, 21893171767, 201233]]")
assert chain[0][0]==f[28] and len(chain)==11
pr=chain[-1][-1]
assert pr==201233 and prime_small(pr)
for n,a,b,x,y,p in reversed(chain):
    assert p==pr and 1<p<n and n%2==1 and n%3
    u=isqrt(isqrt(n))
    if u**4<n:
        u+=1
    assert p>(u+1)**2
    assert gcd(4*a**3+27*b*b,n)==1
    assert 0<=x<n and 0<=y<n and (y*y-x*x*x-a*x-b)%n==0
    assert point_mul(n,a,p,(x,y)) is None
    pr=n
assert pr==f[28]>ez[1]
print("BLOCK_28_PRIME",f[28].bit_length(),tuple(r[0].bit_length() for r in chain),flush=True)

def prime_power_lcm(bound):
    sieve=bytearray(b"\x01")*(bound+1)
    for p in range(2,isqrt(bound)+1):
        if sieve[p]:
            start=p*p
            sieve[start::p]=b"\x00"*((bound-start)//p+1)
    powers=[]
    for p in range(2,bound+1):
        if not sieve[p]:
            continue
        a=p
        while a*p<=bound:
            a*=p
        powers.append(a)
    return prod(powers)

# (stock index, primitive order of 3, prime-power smoothness bound, expected factor)
gcd_rows=((29,2448,50000,689735055169),(30,2736,50000,1),
          (31,5168,50000,1),(32,7344,50000,1069228162081),
          (33,8208,50000,1),(35,46512,3000,3650447809))
preceding={29:1326817,33:2084833}
ls={B:prime_power_lcm(B) for B in {row[2] for row in gcd_rows}}
reduced={}
for i,M,B,h in gcd_rows:
    F=f[i]//preceding.get(i,1)
    assert F*preceding.get(i,1)==f[i]
    assert env["env"]["phi3"](M)%F==0 and gcd(M,F)==1
    qx=pow(2,M*ls[B],F)
    assert gcd(qx-1,F)==h
    if h!=1:
        assert prime_small(h) and F%(h*h)!=0
        assert h%M==1 and pow(3,M,h)==1
        assert all(pow(3,M//p,h)!=1 for p in (2,3,17,19) if M%p==0)
    reduced[i]=F//h
    assert gcd(qx-1,reduced[i])==1
    print("ORDER_GCD",i,M,B,h,flush=True)

# The remaining six factors are all coprime to the 33 certified prime-power pieces.
known=prod(f[:28])*prod(preceding.values())*prod(h for i,M,B,h in gcd_rows)
assert N==f[28]*known*prod(reduced.values())
assert gcd(known,prod(reduced.values()))==1

from bisect import bisect_left,bisect_right
from collections import Counter
p0s=(1326817,2084833)
pnew=(689735055169,1069228162081,3650447809)
cols=(29,32,35)
for z,i in zip(pnew,cols):assert f[i]%z==0 and f[i]%(z*z)
def ih(n):return sha256(format(n,'x').encode()).hexdigest()
def known_side(stock,cap):
    out=[(1,0)]
    for j,(p,e) in enumerate(stock):
        out=[(val*p**h,tag+h*3**j) for val,tag in out
             for h in range(e+1) if val*p**h<=cap]
    return sorted(out)
mods=(256,81,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
wheel=[(p,g%p,H%p,sigma%p,52*A%p,{x*x%p for x in range(p)}) for p in mods]
emin,emax=ez
left=known_side(q[:14],emax//min(pnew))
right=known_side(q[14:28],emax//min(pnew))
print('lists',len(left),len(right),flush=True)
ledger=[]; neg=None; survivors=[]
for mask in range(4,32):
    d0=prod(p for j,p in enumerate(p0s+pnew) if (mask>>j)&1)
    le,re=(emin+d0-1)//d0,emax//d0
    cts=Counter(); sha=sha256()
    for a,m in left:
      if a>re:break
      i=bisect_left(right,((le+a-1)//a,))
      j=bisect_right(right,(re//a,3**14))
      for b,n in right[i:j]:
        e=d0*a*b
        k,rem=divmod(N,e)
        assert rem==0 and lo<=k<=hi and emin<=e<=emax
        d=H*e
        phase=k%864 in (289,305)
        cts["all"]+=1
        cts["shallow"]+=phase
        for p,g0,h0,s0,a0,rs in wheel:
            R0=(g0*(k%p)-13*h0*(e%p))%p
            u=(s0-R0*R0)%p;v=(u+a0)%p
            if u not in rs or v not in rs:
                cts[p]+=1
                sha.update(f'{mask}:{m}:{n}:{p}:{u}:{v}\n'.encode())
                if phase and (neg is None or mods.index(p)>mods.index(neg[3])):
                    neg=(mask,m,n,p,u,v,e,ih(k),k%864)
                break
        else:
            cts["wheel"]+=1
            R=g*k-13*d
            lv,mv=sigma-R*R,sigma-R*R+52*A
            xl,xm=isqrt(lv),isqrt(mv)
            v1=(xl*xl==lv,xm*xm==mv)
            cts["joint"]+=all(v1)
            survivors.append((mask,m,n,e,ih(k),v1))
            sha.update(f'{mask}:{m}:{n}:exact:{int(v1[0])}:{int(v1[1])}\n'.encode())
    ledger.append((mask,tuple(cts[x] for x in ("all","shallow","wheel","joint")),tuple((p,cts[p]) for p in sorted(mods) if cts[p]),sha.hexdigest()))
print("counts",[(a,b) for a,b,*_ in ledger])
totals=tuple(sum(row[1][i] for row in ledger) for i in range(4))
assert totals==(3598,401,0,0)
print("NEW_COMPLEMENTS",totals)
digest=sha256(repr(ledger).encode()).hexdigest()
assert digest=="85585da4ef1f8248f9122d8d69c01b8cb7c00c48e087fe131da878cf0456cb93"
print("LEDGER",digest)
assert neg==(4,1832962,81,31,12,30,6116955698884830044389284685668756957003304368087513382769,
    "889e2b0c939dd47e56f6545cfd2c80d9742e73c889816266790c24ed668d0e91",289)
neg_e=neg[6]
assert N%neg_e==0 and (N//neg_e)*(H*neg_e)==N0
R=g*(N//neg_e)-13*H*neg_e
assert (sigma-R*R)%31==12 and (sigma-R*R+52*A)%31==30
print("SHALLOW_FACTOR_NEGATIVE",neg)
print("survivors",survivors)


from collections import Counter
cnow=tuple(sorted(reduced.keys()))
assert cnow==(29,30,31,32,33,35)
square_sets={a:{x*x%a for x in range(a)} for a in (9,27,17,19)}
constants={m:(sigma%m,(sigma+52*A)%m) for m in square_sets}
t17c=g*(N//289)%17
d17c=13*H%17
t19c=g*N%19
d19c=13*H%19
r3c=13*H%27
def square_pair_mod(p,R):
    return all((c-R*R)%p in square_sets[p] for c in constants[p])
def fixed_readings(s):
    r3=r3c*(s%27)%27
    j=2 if s%289==0 else (1 if s%17==0 else 0)
    sj=s//17**j
    t17=t17c*pow(sj,-1,17)%17
    d17=d17c*(sj%17)%17
    if j==0: ok17=square_pair_mod(17,-d17)
    elif j==2:ok17=square_pair_mod(17,t17)
    else:
        assert constants[17]==(9,0)
        ok17=(1-(t17-d17)**2)%17 in square_sets[17]
    r19=(t19c*pow(s,-1,19)-d19c*(s%19))%19
    return (square_pair_mod(9,-r3),square_pair_mod(27,-r3),ok17,square_pair_mod(19,r19))
qual=(
    {31},
    {29,30,31,35},
    {30,33},
    {29,32},
)
assert N%289==0 and N%4913 and N%19
assert (sigma+52*A)%4913==289 and g%27==0
assert fixed_readings(1)==(False,False,False,True)
M=[]
for mk in range(1,1<<len(cnow)):
    support={i for j,i in enumerate(cnow) if (mk>>j)&1}
    flag=sum((not support&V)<<j for j,V in enumerate(qual))
    M.append(flag)
    if not (flag&7):
        assert 31 in support and support&{30,33}
    assert bool(not (flag&7))==(31 in support and bool(support&{30,33}))
    # Large, exact control divisors of N validate the local projection,
    # regardless of whether these controls have ordinary height.
    r=prod(reduced[i] for i in support)
    for s0 in (1,17,289,1326817):
        e=s0*r
        k,rr=divmod(N,e)
        assert rr==0
        R=g*k-13*H*e
        L2=sigma-R*R
        M2=L2+52*A
        direct=[L2%p in square_sets[p] and M2%p in square_sets[p] for p in (9,27,17,19)]
        if s0==17:
            assert M2%289==0 and L2%17==9
            direct[2]=(M2//289)%17 in square_sets[17]
        expected=fixed_readings(s0)
        assert all(direct[j]==expected[j] for j in range(4) if (flag>>j)&1)
threshold=isqrt(ez[1])
knownentries=q[:28]+[(p,1) for p in (1326817,2084833,689735055169,1069228162081,3650447809)]
stock=[1]
for p,ep in knownentries:
    if p>threshold:continue
    stock=[s*p**i for s in stock for i in range(ep+1) if s*p**i<=threshold]
assert len(stock)==len(set(stock))
from functools import lru_cache
cached=lru_cache(None)(fixed_readings)
domain=27*17**3*19
classes=Counter(sum(pass0<<i for i,pass0 in enumerate(cached(s%domain))) for s in stock)
mc=Counter(M)
surv_labels=sum(v*sum(w for b,w in mc.items() if not (b&~a)) for a,v in classes.items())
assert len(stock)==58241 and len(stock)*len(M)==3669183 and surv_labels==2089130
assert sorted(classes.items())==[(0,3628),(1,646),(3,1281),(4,4861),(5,845),(7,1722),
    (8,12905),(9,2206),(11,4412),(12,16719),(13,3026),(15,5990)]
print("COMMON_ORDER_LABELS",threshold,len(stock),len(stock)*len(M),surv_labels,flush=True)
