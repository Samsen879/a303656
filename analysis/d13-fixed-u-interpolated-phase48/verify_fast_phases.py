#!/usr/bin/env python3
"""Exact block-interpolation exclusion on the frozen D=13 complement bridge."""
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
from math import gcd,isqrt,prod
from hashlib import sha256
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from subprocess import run
import sys

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="f359abb58fda0713400af8408fa56e83522702e006d8c1877a83aafe0d54ef92"
with ZipFile(BytesIO(raw)) as archive:
    src=archive.read("verify_mixed_and_phase49.py").decode()
    prev_bytes=archive.read("D13_fixed_U_residual_classes.zip")
v={"prev_bytes":prev_bytes}
prefix=src[:src.index("p25=f[25]")]
assert prefix.count("raw=Path(sys.argv[1]).read_bytes()")==1
exec(prefix.replace("raw=Path(sys.argv[1]).read_bytes()","raw=prev_bytes"),v)
exec(src[src.index("def ceil"):src.index("def vals")]+
     src[src.index("def branches"):src.index("def native_gcd_scan")],v)
N,H,R,q,g,A,sigma,EL,EU,p2,p3,f,lo,hi=(
    v[k] for k in ("N","H","R","q","g","A","sigma","EL","EU","p2","p3","f","lo","hi"))
assert [r[-1] for r in v["x"]["anchors"]]==[1694572635,337744603]
limbs=v["limbs"]
ceil=v["ceil"]
if hasattr(sys,"set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
native=str(Path(sys.argv[2]).resolve())
F0=p2*p3
cutoff=4230241392

base=v['v']['anc']
known=base['known']; orders=base['orders']
p2,p3=18989666581892763852612577,55432752090077377
M0=p2*p3
max_s=EU//(M0*4230241393)
vals=[1]
for p,a in known:
    vals=sorted(s*p**k for s in vals for k in range(a+1) if s*p**k<=max_s)
assert len(vals)==37 and len(set(vals))==37 and max_s==1388402
assert EU//M0==5873279604646971 and (cutoff+1)**2*M0>EU
assert EU//(q*M0)==7364<cutoff
print("TRIPLE_HEIGHT_EXCLUSION",EU//(q*M0),max_s,flush=True)
sq17={u*u%17 for u in range(17)}
sq19={u*u%19 for u in range(19)}
def symbols(n):
    j=2 if n%289==0 else (1 if n%17==0 else 0)
    s=n//17**j
    T0=g*(N//289)*pow(s,-1,17)%17
    D0=13*H*s%17
    if j==1:
        assert sigma%17==9 and (sigma+52*v['A'])%4913==289
        p17=(1-(T0-D0)**2)%17 in sq17
    else:
        R0=(-D0 if not j else T0)
        p17=all((R-R0**2)%17 in sq17 for R in (sigma,sigma+52*v['A']))
    R19=(g*N*pow(n,-1,19)-13*H*n)%19
    p19=all((R-R19**2)%19 in sq19 for R in (sigma,sigma+52*v['A']))
    return p17,p19
ctr=Counter();dg=sha256();live=set()
for s in vals:
    F=s*M0
    L,U=max(ceil(EL,F),4230241393),EU//F
    pass17,pass19=symbols(F)
    for i,M in orders.items():
        if (M%17==0 and not pass17) or (M%19==0 and not pass19):continue
        for j in range(1,7):
            for ph,u,d,count in limbs(j,F):
                if not count:continue
                v1=gcd(d,M)
                if (1-u)%v1:continue
                b=M//v1
                s0=u+d*((1-u)//v1*pow(d//v1,-1,b)%b)
                step=d*b
                n=max(0,(U-s0)//step-ceil(L-s0,step)+1)
                if n:
                    dg.update(f"{s}:{i}:{j}:{ph}:{n}\n".encode())
                    live.add(s)
                    ctr[j]+=1
assert len(live)==23 and len(vals)-len(live)==14
assert sorted(ctr.items())==[(1,56),(2,55),(3,55),(4,53),(5,45),(6,31)]
assert dg.hexdigest()=="9b66f340c3d8ba80a0b08b9f99bad625da02d4e2bbd015642e63b6c6b2d143bf"
assert sorted(set(vals)-live)==[1,577,1649,18721,28033,40801,148417,205633,279089,
                                651169,951473,1260097,1268081,1326817]
print("LOWER_PHASE_SMALL_KNOWN_PARTS",len(vals),len(live),sorted(ctr.items()),dg.hexdigest(),flush=True)


def run_lane(modulus,a,step,n,d):
    cmd=run([native],input=f"{modulus} {a} {step} {n} {d}\n",
            text=True,capture_output=True,check=True)
    lines=cmd.stdout.splitlines()
    end=lines[-1].split()
    assert end[0]=="END"
    assert tuple(map(int,end[1:5]))==(n,d,n//d,n%d)
    hits=[]
    for line in lines[:-1]:
        head,i,g0=line.split()
        assert head=="HIT"
        hits.append((int(i),int(g0)))
    val=int(end[6],16)
    assert 0<=val<modulus and int(end[5])==gcd(val,modulus)
    return val,hits

def reference_check(modulus,a,step,n,d):
    value,hits=run_lane(modulus,a,step,n,d)
    want=v["product_range"](a,step,n)%modulus
    assert value==want
    known_hits=[(i,g0) for i in range(n) if (g0:=gcd(a+i*step,modulus))!=1]
    assert hits==known_hits
    return hits

def controls():
    # The actual earlier mixed control is an in-height literal divisor.
    # Both radicands pass all named local square tests and fail globally.
    e=6065816916062199861209125813070686788456503315399162885777
    k,rem=divmod(N,e)
    assert rem==0 and lo<=k<=hi and EL<=e<=EU and gcd(e,R)==q*p3
    Rad=sigma-(g*k-13*H*e)**2
    M2=Rad+52*A
    assert min(Rad,M2)>0 and (g*k-13*H*e)>0 and k%f[25]==0
    def local(v,p):
        i=0
        while v%p==0:
            assert v
            i+=1
            v//=p
        return i%2==0 and (v%8==1 if p==2 else pow(v%p,(p-1)//2,p)==1)
    assert all(local(v,p) for p in (2,3,13,17,19,f[25]) for v in (Rad,M2))
    assert all(isqrt(a)**2!=a for a in (Rad,M2))
    assert v["x"]["phase_e"](e)==2
    w,side=v["x"]["recover"](e,2)
    assert side=="a" and v["x"]["C"]%w
    step=32*3**5
    hits=reference_check(R//q,e//q-step*37,step,80,16)
    assert (37,p3) in hits
    # A literal large-modulus prefix uses the original j=48 progression.
    _,a,d,n=next(limbs(48,1))
    assert n>20493
    assert not reference_check(R,a,d,20493,256)
    print("DIRECT_CONTROLS",e,2,side,hits,20493,flush=True)

def proof():
    groups=((1,48,R),(q,36,R//q))
    tasks=[(F,j,phase,a,step,n,modulus,16384) for F,j,modulus in groups
           for phase,a,step,n in limbs(j,F)]
    expected=[
      (213097600,"db5541f4c1bb30d0109028e2798d29fe8b256a31741fbcabef784a5fb9e3ad67"),
      (213097600,"4ec43f49f854ea4cb9f3a14da1c5dc3ccafbfd57ae1640a7709d21f37dc5e709"),
      (75467777,"28f2da3217433b17a690caf41981796c26bc24a27cc2f56210f1d1f34cf2a525"),
      (75467777,"c0c43c42348545a033084a00f6d26e29d3b97794424f91f98535adb6a5c3e8de"),
    ]
    lower=[
      (269301,"f897ecf062a2d34e947ae8af1d03aa87de261c8fdaea74da2bc35245ec4c881d"),
      (269301,"0a45ea0b07152bcf107a4f62667723ee39cd8353bd2fbcbbb744d686f811a403"),
      (29922,"1e1de9d3a24b8fdadfad759b3bd923c1235536bea29b9602daad1810c15be371"),
      (29922,"d067de14c28019b6377c62f6d09e4e9759b6bf2da6b1518d77d0ea0d030b0114"),
      (3325,"08bf346f0f95e99e8c9fc42eb92b05bdd88f1add86509d7f9f65be7c00404fc9"),
      (3324,"0c9b509443fe510ca1eb3050bc93ecc6103d51f1b3f459f8cb05857d4304932f"),
      (369,"89f443635cbc061765a7d5e40c3776972bfea5fcc738ca821ac87d11b7d9a4db"),
      (369,"f0ca4954be3b84e2cc595790073a3244f999b7555046d6e1f4acaff42fdf2205"),
      (41,"7f6be5e2f97c57bc6da62d84b4345cc221a45a18dbe6f3361a609e725264327b"),
      (41,"43c7f976658053368002f706d718c890391b9595937739e4c0b99fd7c56c9b47"),
      (5,"e63dd6d94b6e3720ea38911778e51374292e6563657fc68d38b548758f0d61ca"),
      (4,"dbba296caea00ce781152d1c4a222bf55fc86540337b4909aac0e4f3c8607be2")
    ]
    for j in range(7,50):
        for phase,a,step,n in limbs(j,F0):
            if n==0:
                continue
            d=1
            while n//d>d+1:
                d*=2
            tasks.append((F0,j,phase,a,step,n,R//F0,d))
    expected+=lower
    assert [task[5] for task in tasks]==[n for n,h in expected]
    def check(item):
        (F,j,phase,a,step,n,modulus,d),(n0,digest)=item
        # Denominators in the exact interpolation all lie below the
        # preceding least-residual-prime bound.
        assert d*d+d<cutoff+1
        value,hits=run_lane(modulus,a,step,n,d)
        h=sha256(format(value,"x").encode()).hexdigest()
        assert not hits and gcd(value,modulus)==1 and h==digest
        print("INTERPOLATED_PHASE",F,j,phase,n,d,n//d,n%d,h,flush=True)
        return n
    with ThreadPoolExecutor(2) as pool:
        counts=list(pool.map(check,zip(tasks,expected)))
    assert sum(counts[:2])==426195200 and sum(counts[2:4])==150935554
    assert sum(counts[4:])==605924
    print("COMPLETE_PHASES",sum(counts[:2]),sum(counts[2:4]),sum(counts[4:]),flush=True)

if __name__=="__main__":
    controls()
    proof()
