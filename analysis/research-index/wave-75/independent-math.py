from fractions import Fraction as F
from itertools import product
from math import lcm, prod

def beta_units(p,e,z):
    if z==0:
        return p if e%2==0 else 1
    v=0
    while z%p==0:
        z//=p
        v+=1
    return (p+1) if v%2==0 else 0

def finite_kernel(p,e,h):
    return (1-F(1,p*p))*sum(F(1,p**t) for t in range(e+1) if h%p**t==0)+F(h%p**e==0,p**(e+2))

def kernel_table(p,e):
    q=p**e
    values=[beta_units(p,e,z) for z in range(q)]
    child=[beta_units(p,e+1,z) for z in range(p*q)]
    assert sum(values)==p*q and all(sum(child[z+q*j] for j in range(p))==p*values[z] for z in range(q))
    k={}
    for h in (0,*(p**r for r in range(e))):
        raw=F(sum(a*values[(z+h)%q] for z,a in enumerate(values)),q*p*p)
        assert raw==finite_kernel(p,e,h)
        k[h]=raw
    return k

def energy(ep,pp=(19,127)):
    mod=prod(p**e for p,e in zip(pp,ep))
    period=lcm(*(next(t for t in range(1,p**e) if pow(3**6,t,p**e)==1) for p,e in zip(pp,ep)))
    labels=[(pow(3,4+6*i,mod)+pow(5,d,mod))%mod for i,d in product(range(period),(5,23))]
    # All prime-power coefficients, with the top-depth collapse included.
    range_vec=list(product(*(range(e+1) for e in ep)))
    divisors={row:prod(p**k for p,k in zip(pp,row)) for row in range_vec}
    collisions={row:0 for row in range_vec}
    dens=prod(p**(e+2) for p,e in zip(pp,ep))
    table={}
    for p,e in zip(pp,ep):
        table[p]=[int(finite_kernel(p,e,h)*p**(e+2)) for h in range(p**e)]
    acc=0
    for a,b in product(labels,repeat=2):
        h=a-b
        acc+=prod(table[p][h%p**e] for p,e in zip(pp,ep))
        for row,m in divisors.items():
            collisions[row]+=h%m==0
    result=F(acc,len(labels)**2*dens)
    expansion=sum(F(collisions[row],len(labels)**2)*prod(
                  F(1,p**r)*(1 if r==e else 1-F(1,p*p))
                  for p,e,r in zip(pp,ep,row)) for row in range_vec)
    assert expansion==result
    factors=[sum(F(collisions[row],len(labels)**2)*F(1,p**row[i])*
                 (1 if row[i]==ep[i] else 1-F(1,p*p))
                 for row in range_vec if row[1-i]==0) for i,p in enumerate(pp)]
    return period,result,result-prod(factors),collisions

for p,e0 in ((3,6),(7,4),(11,3),(19,2),(127,1)):
    for e in range(1,e0+1):
        kernel_table(p,e)
raw_factor=F(4,2)*(1+F(1,3))*(1+F(1,7))
assert raw_factor==F(64,21) and raw_factor/6==F(32,63)
period,value,gap,_=energy((1,1))
assert (period,value,gap)==(21,F(1737415747,1711835286),F(1,168021))
period2,value2,gap2,collision2=energy((2,1))
assert period2==399 and value2>=value and collision2[(2,1)]>0
print("per_label_K_multiplier",raw_factor,"mean_K_over_log3_multiplier",raw_factor/6)
print("depth1",period,value,gap,"depth_19_squared_and_127",period2,value2,gap2,collision2[(2,1)])

a=energy((1,1),(11,19))
b=energy((2,1),(11,19))
assert b[1]>a[1]
print("deeper_prime_power_changes_energy", a[1], b[1], b[1]-a[1])
