#!/usr/bin/env python3
"""Fixed-U mixed p2*p3 lower phases and sharper interpolation budgets."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import sys

outer = Path(sys.argv[1]).read_bytes()
assert sha256(outer).hexdigest()=="5c036d84a2fa4d31dd3099d928d08a97d636aeede084e242f066267719b466a6"
with ZipFile(BytesIO(outer)) as package:
    phase_source = package.read("verify_fast_phases.py").decode()
    phase_input = package.read("D13_fixed_U_mixed_and_phase49.zip")
read_phase_input = '\nraw=Path(sys.argv[1]).read_bytes()\n'
phase_setup = phase_source.split('if __name__=="__main__":')[0]
assert phase_setup.count(read_phase_input)==1
exec(phase_setup.replace(read_phase_input,'\nraw=phase_input\n'))
controls()

def lower_lanes():
    red=v["red"]
    assert set(red)==set(orders)
    for s in vals:
        F=s*F0
        L,U=max(ceil(EL,F),cutoff+1),EU//F
        pass17,pass19=symbols(F)
        for i,M in orders.items():
            if (M%17==0 and not pass17) or (M%19==0 and not pass19):
                continue
            m=red[i]//gcd(red[i],q*F0)
            for j in range(1,7):
                for ph,a,d,count in limbs(j,F):
                    if not count:
                        continue
                    h=gcd(d,M)
                    if (1-a)%h:
                        continue
                    b=M//h
                    a+=d*((1-a)//h*pow(d//h,-1,b)%b)
                    step=d*b
                    a+=ceil(L-a,step)*step
                    n=(U-a)//step+1
                    if n>0:
                        assert a>=L and a%M==1 and a+(n-1)*step<=U
                        yield (s,i,j,ph),m,a,step,n


budgets=[(56,154939458,39028495),(55,18977394,4336499),(55,2108602,481833),
         (53,234287,53537),(45,26026,5948),(31,2893,661)]
digests=[
    "4b0bf7fb07711817427e8c6881fbf779e256060bf88ef55bb7d93cecd1dbde48",
    "de17c945e3c00630ab405f423a469b475eef5fa12ed29780cf6b157011d3c0d2",
    "88c09a0ea16441d46db0434e61b66a425467a44dea4b3adf8c52a2eb81f47712",
    "2cd0cdfc97b098eca890c77b0a88871937e16f0872422e7c21c6beea273c587e",
    "ec6fbcbd8f24df31c0b09bf738b39a6facc1f0b411b084545d3bcd413a829c53",
    "501ce12c807d0b3b654d9f3aa00f442ead8fdccc0183b8945183cd32b629efc2"
]
def certify_low(j):
    xx=[(adr,m,a,step,n) for adr,m,a,step,n in lower_lanes() if adr[2]==j]
    assert (len(xx),sum(z[-1] for z in xx),max(z[-1] for z in xx))==budgets[j-1]
    def test(leaf):
        (s,i,j,ph),m,a,step,n=leaf
        D=1
        while n//D>D+1:
            D*=2
        assert D*D+D<cutoff+1
        value,hits=run_lane(m,a,step,n,D)
        assert not hits and gcd(value,m)==1, (s,i,j,ph,hits)
        h=sha256(format(value,"x").encode()).hexdigest()
        return (s,i,j,ph,n,D,h,hits)
    with ThreadPoolExecutor(2) as workers:
        out=list(workers.map(test,xx))
    digest=sha256(repr(out).encode()).hexdigest()
    assert digest==digests[j-1]
    print("LOW_RESIDUAL_PROOF",j,budgets[j-1],0,0,digest,flush=True)

for j in range(6,0,-1):
    certify_low(j)

assert sum(r[0] for r in budgets)==295
assert sum(r[1] for r in budgets)==176288660
for phase,a,b,n in limbs(47,1):
    D=2**16
    c=n//D
    bound=max(D,D**2//2+D//4,D//2+D*(c-1))
    assert (n,c,n%D,bound)==(1917878398,29264,32894,2147500032)
    assert c<=D+1 and bound<cutoff+1
    print("J47_DENOMINATOR_BUDGET_ONLY",phase,n,D,c,n%D,bound,flush=True)

for p in (3001,5003):
    assert all(p%d for d in range(2,isqrt(p)+1))
D=64
assert max(D,D**2//2+D//4,D//2+D*(29-1))<3001<D*D+D
seed=73
counts=[]
for k in range(8):
    a=1+seed%100
    b=2+seed%101
    n=29*D+k*3
    counts.append(len(reference_check(3001*5003,a,b,n,D)))
    seed=pow(seed,3,10007)
assert counts==[0,2,0,1,0,2,1,0]
print("SHARP_BOUND_LITERAL_CONTROLS",counts,flush=True)
print("COMPLETE_MIXED_P2_P3_LOWER_PHASES",295,176288660,flush=True)
