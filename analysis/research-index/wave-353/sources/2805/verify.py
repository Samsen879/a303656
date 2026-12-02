"""Finite structural controls for the uniform full third-moment bound."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod

from repeat_input import distinct_primes, eligible, norm_counts, order3, powers, valuation


def allowed(s, residue):
    return gcd(9, residue-s) != 3


def cut_forms(shifts, L, U, q, residue):
    """Primitive forms at z=M+1,...,2M after the positive-norm cut."""
    L0 = max(L,max(shifts))
    first = residue + q*((L0-residue)//q+1)
    M = (U-L+q-1)//q+1
    if first > U:
        return None
    contents = tuple(gcd(q,residue-s) for s in shifts)
    if 3 in contents:
        return None
    forms = tuple((q//d,(first-s-q*(M+1))//d) for s,d in zip(shifts,contents))
    assert all(gcd(a,b)==1 for a,b in forms)
    assert all((first-s-q*(M+1))%d==0 for s,d in zip(shifts,contents))
    return M,first,contents,forms


def check_roots(shifts, setup):
    M,first,contents,forms = setup
    for z in range(M+1,2*M+1):
        n = first+(z-M-1)*(forms[0][0]*contents[0])
        assert all(d*(a*z+b)==n-s>0 for s,d,(a,b) in zip(shifts,contents,forms))
    for i,j in combinations(range(3),2):
        a,b = forms[i]
        c,d = forms[j]
        assert a*d-b*c != 0
    gap_product = prod(t-s for s,t in combinations(shifts,2))
    q = forms[0][0]*contents[0]
    for p in (2,3,5,7,11,13):
        roots = {z for z in range(p) if any((a*z+b)%p==0 for a,b in forms)}
        assert len(roots)<=3
        if p>3:
            assert len(roots)<p
        if (q*gap_product)%p:
            assert len(roots)==3
        # Necessary prime-power divisibilities in the corrected local factor.
        for exponent in (1,2):
            P = p**exponent
            for powerset in product(range(exponent+1), repeat=3):
                if max(powerset)!=exponent:
                    continue
                count = sum(all((a*z+b)%p**e==0 for (a,b),e in zip(forms,powerset))
                            for z in range(P))
                assert count<=1
                if sum(e>0 for e in powerset)>1 and (q*gap_product)%p:
                    assert count==0


def forms_controls():
    U,L = 53,26
    fixed = (2,4,6)
    setup = cut_forms(fixed,L,U,1,0)
    forms = setup[-1]
    assert all(any((a*z+b)%3==0 for a,b in forms) for z in range(3))
    assert sum(any((a*z+b)%2==0 for a,b in forms) for z in range(2))==1
    for shifts in (fixed,(2,6,8),(8,26,28),(10,26,28)):
        check_roots(shifts, cut_forms(shifts,L,U,1,0))
        for residue in range(9):
            setup = cut_forms(shifts,L,U,9,residue)
            if any(not allowed(s,residue) for s in shifts):
                assert setup is None
            else:
                assert setup is not None
                check_roots(shifts,setup)
    print("Primitive actual forms, coefficient extraction, and local root bounds matched.")
    print("Native shifts 2,4,6 have a fixed prime 3 and a single root mod 2.")


def prime_weight(p, exponent):
    if p==2:
        return 1
    if p%4==1:
        return exponent+1
    return int(exponent%2==0)


def euler_controls():
    # Check the first-order cancellation by an independent finite local model.
    for p in (5,7,13,17,19):
        mod = p**3
        for shifts in ((2,4,6),(2,2+2*p,6+4*p)):
            data = Counter()
            for n in range(mod):
                exponents = tuple(3 if (n-s)%mod==0 else valuation(abs(n-s),p) for s in shifts)
                data[exponents]+=1
            mass = F(sum(c*prod(prime_weight(p,e) for e in exps) for exps,c in data.items()),mod)
            if len({s%p for s in shifts})==3:
                assert all(sum(e>0 for e in exps)<=1 for exps in data)
                predicted = 1-F(3,p)+3*sum(
                    F(p-1,p**(e+1))*prime_weight(p,e) for e in (1,2))
                predicted += 3*F(prime_weight(p,3),mod)
                assert mass==predicted
                # Euler sum from the sieve has constant 1, not 1-3/p.
                sieve_upper = (1-F(3,p))*(1+3*F(prime_weight(p,1),p))
                chi = 1 if p%4==1 else -1
                assert sieve_upper == 1+F(3*chi,p)-F(9*prime_weight(p,1),p*p)
            upper = 1+sum(F(((e+1)**3-e**3)*(e+1)**3,p**e) for e in range(1,4))
            assert mass<=upper
    print("Good-prime coefficient 3 chi_4(p) and bad-prime joint caps checked exactly.")


def gap_weight(h,C):
    return prod(1+F(C,p) for p in distinct_primes(h))


def holder_controls():
    U = 53
    shifts = [s for _,_,s in eligible(U)]
    C = F(2)
    C3 = 3*C+F(3,2)*C**2+F(1,4)*C**3
    assert all(gap_weight(h,C)**3<=gap_weight(h,C3) for h in range(1,U))
    for residue in (None,*range(9)):
        subset = [s for s in shifts if residue is None or allowed(s,residue)]
        Q = len(subset)
        for anchor in set(subset):
            for d in range(1,U+1):
                q = d
                while q%3==0:
                    q//=3
                hits = sum(s!=anchor and (s-anchor)%d==0 for s in subset)
                assert hits <= F(Q,order3(q))+3*len(powers(5,U))
        lhs = F(0)
        edge_cubes = [F(0)]*3
        for a,b,c in product(subset,repeat=3):
            if len({a,b,c})!=3:
                continue
            gaps = (abs(a-b),abs(a-c),abs(b-c))
            weights = tuple(gap_weight(h,C) for h in gaps)
            assert gap_weight(prod(gaps),C)<=prod(weights)
            lhs += prod(weights)
            for e,v in enumerate(weights):
                edge_cubes[e] += v**3
        assert lhs**3<=prod(edge_cubes)
    print("Ordered unequal-gap collision and triangle Holder controls passed.")


def cube_controls():
    X = F(107,4)
    shifts = [s for _,_,s in eligible((2*X).__floor__())]
    r,_ = norm_counts((2*X).__floor__())
    for lo,hi in ((F(0),X),(X,2*X)):
        l,u = lo.__floor__(),hi.__floor__()
        classes = Counter()
        parts = Counter()
        for n in range(l+1,u+1):
            values = [(s,r[n-s]) for s in shifts if s<=u]
            assert all(weight==0 for s,weight in values if not allowed(s,n%9))
            for (a,ra),(b,rb),(c,rc) in product(values,repeat=3):
                count = ra*rb*rc
                types = len({a,b,c})
                parts[types]+=count
                if types==3:
                    classes[n%9]+=count
            assert sum(weight for _,weight in values)**3==sum(
                x[1]*y[1]*z[1] for x,y,z in product(values,repeat=3))
        assert sum(classes.values())==parts[3]
        print(f"Integer cut ({l},{u}]: ordered cube parts "
              f"{tuple(parts[k] for k in (1,2,3))}; distinct mod 9 "
              f"{tuple(classes[k] for k in range(9))}.")
    labels = ((1,1,8),(0,2,26),(1,2,28),(3,0,28))
    def zero_atoms(lo,hi):
        out = 0
        for a,b,c in product(labels,repeat=3):
            shifts = a[2], b[2], c[2]
            endpoint = max(shifts)
            if len(set(shifts))==3 and lo<endpoint<=hi:
                out += prod(r[endpoint-s] for s in shifts)
        return out

    assert zero_atoms(F(27),F(28))==12 and r[0]==1
    assert zero_atoms(F(28),F(28))==0
    phases = [(3**c+5**d)%9 for c in range(2,8) for d in range(6)]
    assert len(phases)==36 and len(set(phases))==6
    phase_counts = tuple(sum(allowed(s,j) for s in phases) for j in range(9))
    assert phase_counts==tuple(36 if j%3==0 else 24 for j in range(9))
    print("Both shift-28 labels give 12 distinct ordered zero-atom witnesses at n=28.")
    print(f"Mod-9 admissible phases out of 36: {phase_counts}.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    forms_controls()
    euler_controls()
    holder_controls()
    cube_controls()
