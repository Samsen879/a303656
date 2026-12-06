#!/usr/bin/env python3
"""Exact complete ELS Selmer certificate: 64 classes, final sizes 8 and 4.
The completeness proof and strict Hensel inequalities are in SELMER_ELS.md.
This is NOT a computation of global Mordell-Weil images.
"""
from itertools import product
import json
ONE=(1,0)
def mul(x,y):
    a,b=x;c,d=y
    return a*c-3*b*d,a*d+b*c+b*d
def add(x,y):return x[0]+y[0],x[1]+y[1]
def scale(n,x):return n*x[0],n*x[1]
def mod(x,n):return x[0]%n,x[1]%n
def power(x,n):
    out=ONE
    for _ in range(n):out=mul(out,x)
    return out
def norm(x):a,b=x;return a*a+a*b+3*b*b
def residue(x,p,o):return (x[0]+o*x[1])%p
def v2_integral(x):
    assert x!=(0,0)
    k=0
    while x[0]%2==x[1]%2==0:
        x=(x[0]//2,x[1]//2);k+=1
    return k

# C=2*s*bar(omega)*pi*rho, in the 1,omega integral basis.
gens=[(2,0),(-1,2),(1,-1),(1,1),(4,1)]
assert list(map(norm,gens))==[4,11,3,5,23]
C=ONE
for g in gens:C=mul(C,g)
assert C==(-26,74)
active=[(2,3,1),(3,5,4),(1,11,6),(4,23,19)]
for idx,p,o in active:
    assert residue(gens[idx],p,o)==0
    assert all(residue(g,p,o) for k,g in enumerate(gens) if k!=idx)

roots8={}
for x in product(range(8),repeat=2):
    if x[0]%2 or x[1]%2:
        roots8.setdefault(mod(mul(x,x),8),x)
assert set(roots8)=={(1,0),(1,5),(5,0),(5,1),(6,3),(6,7)}
fourth={mod(power(t,4),8):t for t in product(range(2),repeat=2)}
assert set(fourth)=={(0,0),(1,0),(1,5),(6,3)}

allrows={};summary={}
for companion in (False,True):
    label="E1" if companion else "E0"
    rows=[];odd_pass=0;dyadic_fail=[]
    for sign in (1,-1):
        for bits in product((0,1),repeat=5):
            delta=(sign,0);co=(sign,0)
            for g,e in zip(gens,bits):
                if e:delta=mul(delta,g)
                else:co=mul(co,g)
            assert mul(delta,co)==C
            coef=scale(-4,co) if companion else co
            assert v2_integral(delta)==bits[0]
            assert v2_integral(co)==1-bits[0]
            local=[];ok=True
            for idx,p,o in active:
                unit=delta if bits[idx]==0 else coef
                u=residue(unit,p,o)
                if not u or pow(u,(p-1)//2,p)!=1:
                    ok=False;break
                n=next(n for n in range(1,p) if n*n%p==u)
                U,V=(1,0) if bits[idx]==0 else (0,1)
                assert (n*n-residue(delta,p,o)*U**4-residue(coef,p,o)*V**4)%p==0
                assert 2*n%p
                local.append({"p":p,"omega":o,"U":U,"V":V,"N_mod_p":n,"derivative_unit":True})
            if not ok:continue
            odd_pass+=1
            dy=None
            if companion:
                unit=delta if bits[0]==0 else scale(-1,co)
                target=mod(unit,8)
                if target in roots8:
                    n=roots8[target]
                    if bits[0]==0:
                        U,V,N=ONE,(0,0),n
                        min_res,der=3,1
                    else:
                        U,V,N=(0,0),ONE,scale(2,n)
                        min_res,der=5,2
                    residual=add(power(N,2),scale(-1,add(mul(delta,power(U,4)),mul(coef,power(V,4)))))
                    assert residual==(0,0) or v2_integral(residual)>=min_res
                    assert v2_integral(scale(2,N))==der
                    assert min_res>2*der
                    dy={"U":U,"V":V,"N_seed":N,"min_residual_depth":min_res,"derivative_depth":der}
            else:
                unit,even=(delta,co) if bits[0]==0 else (co,delta)
                for f,t in sorted(fourth.items()):
                    target=mod(add(unit,mul(even,f)),8)
                    if target in roots8:
                        n=roots8[target]
                        U,V=(ONE,t) if bits[0]==0 else (t,ONE)
                        residual=add(power(n,2),scale(-1,add(mul(delta,power(U,4)),mul(coef,power(V,4)))))
                        assert residual==(0,0) or v2_integral(residual)>=3
                        assert v2_integral(scale(2,n))==1
                        dy={"U":U,"V":V,"N_seed":n,"min_residual_depth":3,"derivative_depth":1}
                        break
            if dy is None:
                dyadic_fail.append(delta)
                continue
            rows.append({"sign":sign,"bits":bits,"delta":delta,"complement_C_over_delta":co,
                         "odd_simple_roots":local,"dyadic_strict_hensel":dy})
    assert odd_pass==8
    assert len(rows)==(4 if companion else 8)
    allrows[label]=rows
    summary[label]={"odd_survivors":odd_pass,"ELS_classes":len(rows),
                    "delta_representatives":[r["delta"]for r in rows],
                    "odd_pass_dyadic_fail":dyadic_fail}

expected0={(1,0),(7,-4),(-14,6),(-26,74),(-1,-1),(-19,1),(2,-4),(-34,-20)}
expected1={(1,0),(5,1),(-2,-12),(26,-74)}
assert set(map(tuple,summary["E0"]["delta_representatives"]))==expected0
assert set(map(tuple,summary["E1"]["delta_representatives"]))==expected1

# Explicit local points for T1 and T3, including inactive conjugate primes.
T1=((2,-4),(-19,1))
T3=((5,1),(-8,-48))
assert mul(*T1)==C
assert mul(*T3)==scale(-4,C)
table=[
 (3,0,(1,1,1),(0,1,1)),
 (3,1,(1,0,1),(0,1,1)),
 (5,2,(1,0,2),(0,1,1)),
 (5,4,(1,0,1),(1,0,2)),
 (11,6,(0,1,3),(0,1,1)),
 (23,5,(0,1,3),(1,3,1)),
 (23,19,(1,0,8),(1,0,1)),
]
for p,o,p1,p3 in table:
    assert (o*o-o+3)%p==0
    for (aa,bb),(U,V,N) in [(T1,p1),(T3,p3)]:
        assert (N*N-residue(aa,p,o)*U**4-residue(bb,p,o)*V**4)%p==0
        assert N%p and (2*N)%p
omega=(0,1)
assert add(power(omega,2),scale(-1,T1[1]))==(16,0)
assert add(power(omega,2),scale(-1,T3[0]))==(-8,0)
assert v2_integral(scale(2,omega))==1

# Negative controls: unit -1 fails at the active3 place; four companion
# classes pass all odd tests but fail the complete dyadic condition.
assert pow((-1)%3,(3-1)//2,3)==2
assert len(summary["E1"]["odd_pass_dyadic_fail"])==4

out={"schema":"R7-03.H-first-2-isogeny-ELS.v1","candidate_squareclasses_per_curve":64,
     "summary":summary,"complete_local_certificates":allrows,
     "T1_T3_explicit_odd_table":table,
     "T1_T3_dyadic_seeds":{"T1":{"U":0,"V":1,"N":"omega","residual":16,"vF":4,"vDerivative":1},
                          "T3":{"U":1,"V":0,"N":"omega","residual":-8,"vF":3,"vDerivative":1}},
     "outside_support":"smooth genus-one good reduction -> Hasse point -> Hensel",
     "infinite_places":"complex; automatic",
     "global_rational_points_claimed":False}
print(json.dumps(out,indent=2))

