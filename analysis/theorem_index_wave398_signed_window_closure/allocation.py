"""Independent exact window, stock, allocation, and strict height checks."""
from argparse import ArgumentParser
from hashlib import file_digest,sha256
from itertools import combinations,combinations_with_replacement
from json import loads
from math import gcd,isqrt,prod
from pathlib import Path
from zipfile import ZipFile

parser=ArgumentParser()
parser.add_argument("workspace",type=Path)
args=parser.parse_args()
root=args.workspace.resolve()
own=Path(__file__).resolve().parent
FLOOR=296728550909
Q=797493430081
p2=18989666581892763852612577
p3=55432752090077377
F=Q*p3
ORD={29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
ARCHIVES={
 "D13_fixed_U_qp3_cross_phase_compression.zip":"008c0c01e07e9a940d2c252018624489d565711eee608882e6ccb44cfc199741",
 "D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip":"1e0fd451fb8047fe786066815058b35bd0460b83ab2aaad3f049df2d31b4cc1d",
 "D13_fixed_U_mixed_q_order_caps.zip":"0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957",
}
for name,h in ARCHIVES.items():
    with (root/name).open("rb") as inp:
        assert file_digest(inp,"sha256").hexdigest()==h
proj,stdata,floor_data=[root/n for n in ARCHIVES]
with ZipFile(floor_data) as z:
    text=z.read("PROOF.md").decode()
    assert "1694572635" in text and "B=296,728,550,909" in text
with ZipFile(proj) as z:
    raw=z.read("qp3_cross_phase_receipt.json")
    assert sha256(raw).hexdigest()=="82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
    archived=loads(raw)
with ZipFile(stdata) as z:
    r,s=[z.read("evidence/"+n+".json") for n in ("signed_route","stocks")]
    assert sha256(r).hexdigest()=="761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551"
    assert sha256(s).hexdigest()=="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
    gates={p:set(xs) for p,xs in loads(r)["gate_data"]}
    stocks={i:int(h,16) for i,h in loads(s)}
A=root/"D13_j9_factor33_first"
bounds=loads((A/"bounds.json").read_bytes())
arith=loads((A/"arithmetic.json").read_bytes())
scope=loads((A/"scope.json").read_bytes())
handoff=loads((own/"final-public/handoff.json").read_bytes())
assert handoff["receiver_U_tag"]==1694572635 and handoff["phase"]==9 and handoff["key"]==[1,17]
assert F==arith["F"]==bounds["F"]==handoff["denominator"]==44207255603145529268429377537

def up(x,a,m):
    return x+(a-x)%m
def down(x,a,m):
    return x-(x-a)%m
def cd(x,m):
    return (x+m-1)//m
def crt(a,m,b,n):
    g=gcd(m,n)
    if (b-a)%g:
        return None
    return a+m*(((b-a)//g)*pow(m//g,-1,n//g)%(n//g)),m*n//g
def pf(n):
    return [d for d in range(2,n+1) if n%d==0 and all(d%i for i in range(2,isqrt(d)+1))]
def cyc3(n):
    pl=pf(n)
    even,odd=1,1
    for k in range(len(pl)+1):
        for subset in combinations(pl,k):
            term=3**(n//prod(subset))-1
            if k%2:odd*=term
            else:even*=term
    ans,rem=divmod(even,odd)
    assert not rem
    return ans

c,rem=divmod(cyc3(139536),5302369)
assert rem==0
N,rem=divmod(3**69768+1,2*cyc3(15504)*c)
assert rem==0 and sha256(format(N,"x").encode()).hexdigest()==scope["original_N_sha256"]
R=prod(stocks.values())
assert set(ORD)==set(stocks) and gcd(F*p2,R)==1 and N%(F*p2*R)==0
assert all(gcd(x,y)==1 for x,y in combinations(stocks.values(),2))
for i,n in stocks.items():
    o=ORD[i]
    assert pow(3,o,n)==1
    assert all(gcd(pow(3,o//p,n)-1,n)==1 for p in pf(o))
assert (stocks[31],stocks[33])==tuple(int(arith[f"stock{i}_hex"],16) for i in (31,33))
s30=loads((root/"D13_j9_factor30_close/ancestor/arithmetic.json").read_bytes())
assert int(s30["modulus_hex"],16)==stocks[30]
assert gcd(N//(F*p2*R),R)==1
print("original quotient dividend and six disjoint exact-order stocks PASS")

EL,EU=bounds["e_inclusive"]
lo,hi=cd(EL,F),EU//F
assert bounds["u_raw_inclusive"]==[lo,hi]
assert (FLOOR-1)**4<=EU//Q<FLOOR**4 and F*FLOOR**3>EU
three=3**19
assert archived["root_modulus"]%three==0
eps=archived["root"]["17"]*(1+3**18)%three
r,m=crt(eps,three,17,32)
assert m==32*3**19
u0=r*pow(F,-1,m)%m
a,z=up(lo,u0,m),down(hi,u0,m)
length=(z-a)//m+1
assert (a%m,a%9,a%27,a%32)==(30776412785,5,5,17)
assert [a,m,length]==arith["u_native"]==handoff["u_native"]
assert [a,z]==bounds["u_signed_inclusive"]
assert a-m<lo<=a<=z<=hi<z+m
assert EL<=F*a<=F*z<=EU
row=next(row for row in archived["windows"] if [row["s"],row["phase"]]==[1,17])
assert row["physical"]==[lo,hi]
# Independently count each original quotient column inside the signed window.
count=0
for j,u,upper,_,deep,al,ga,counts in row["states"]:
    assert j==u%323 and upper==(hi-u)//(32*323)
    lower=deep[0]
    x=up(lower,(al+ga*3**18)%three,three)
    n=max(0,(upper-x)//three+1)
    assert n==counts[8]
    if n:
        val=u+32*323*x
        assert a<=val<=z and (val-a)%m==0
    count+=n
assert row["counts"][8]==count==1960786626833143
print("receiver 1694572635 j=9 (1,17) original signed height and CRT projection PASS",a,m,length)

# Enumerate the full small-period alignment, with no native stream scan.
pg=(17,19,7,11,13)
period=prod(pg)
assert period==323323 and period<length
orders=list(ORD)
rules={}
for name in [(i,) for i in orders]+list(combinations_with_replacement(orders,2)):
    mod=gcd(*(ORD[i] for i in name))
    low=prod(up(FLOOR,1,ORD[i]) for i in name)
    assert period*m%mod==0 and low<=lo
    rules[name]=mod
edges=set()
accepted=[]
for j in range(period):
    val=a+j*m
    if all(val%p in gates[p] for p in pg):
        accepted.append(j)
        edges.update(name for name,mod in rules.items() if val%mod==1)
assert accepted and sorted(edges)==[(30,31),(31,33)]
assert all(m*period%p==0 for p in pg)
print("independent 27-rule scan gives only necessary edges",sorted(edges))

# Smaller factor and cofactor ranges, using the inherited prime floor,
# and mathematical gcd=1 cover for the original block-31 progression.
r31,m31=crt(*crt(17,32,5,9),1,323)
assert (r31,m31)==(56849,93024)
cap=isqrt(hi)
lo31=up(FLOOR,r31,m31)
hi31=down(cap,r31,m31)
floor31=hi31+m31
assert (cap,floor31)==(373968869097284,373968869179217)
fold_files={30:A/"closed30.json",31:A/"closed31.json"}
for i,path in fold_files.items():
    raw=path.read_bytes()
    cert=loads(raw)
    hand=handoff["blocks"][str(i)]
    assert sha256(raw).hexdigest()==hand["fold_sha256"]
    assert cert["coverage"]==[[0,hand["covered"]]] and cert["gaps"]==[]
    assert cert["whole_branch_gcd"]==hand["whole_gcd"]==1
    assert cert["phase"]==9 and cert["key"]==[1,17]
assert (hi31-lo31)//m31+1==handoff["blocks"]["31"]["covered"]==4016943376
assert bounds["block31_floor"]==floor31

def projected(x,y):
    u=x*y
    return a<=u<=z and (u-a)%m==0 and all(u%p in gates[p] for p in pg)

for i in (30,33):
    box=bounds["factor_intervals"][str(i)]
    step=2*ORD[i]
    initially=up(FLOOR,1,step)
    yhigh=down(z//initially,r31,m31)
    exact_first=up(max(FLOOR,cd(a,yhigh)),1,step)
    assert box["first"]==exact_first and box["cofactor_upper"]==yhigh
    last=box["last"]
    assert projected(exact_first,box["lower_witness_y"])
    assert projected(last,box["upper_witness_y"])
    assert exact_first<box["lower_witness_y"] and last<box["upper_witness_y"]
    examined=0
    for y in range(floor31,z//(last+1)+1,m31):
        sol=crt(1,step,a*pow(y,-1,m)%m,m)
        if sol is None:continue
        offset,span=sol
        xlo=max(last+1,cd(a,y))
        xhi=min(y-1,z//y)
        for x in range(up(xlo,offset,span),xhi+1,span):
            assert not projected(x,y)
            examined+=1
    assert box["count"]==(last-exact_first)//step+1
    print("independent signed factor hull",i,exact_first,last,box["count"],"higher projected candidates zero",examined)
assert handoff["blocks"]["30"]["covered"]==bounds["factor_intervals"]["30"]["count"]==68287915804
full=loads((own/"final-public/fold.json").read_bytes())
assert handoff["blocks"]["33"]["covered"]==full["covered_count"]==10711829063
assert full["whole_branch_gcd"]==1 and all(not v["gaps"] for v in full["lanes"].values())
print("three exact closed smaller-factor cases PASS, residual-prime floor inherited")

