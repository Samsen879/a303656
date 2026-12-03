#!/usr/bin/env python3
"""Disjoint native t-progressions and minimal periods, for three fixed H91 rows.

Use P=10079, Q=161263, L=1523, with base periods d=5039, P, 761.
Let H_P be the two P-root classes mod d. For each p in (P,Q,L),
V_p(h) is the union of the exact odd depths 1,3,...,2h-1 of W.
At each of its two base roots the literal Hensel slope is a unit,
so the exact-depth-e shell is a class modulo d_p*p^(e-1) minus
one child class modulo d_p*p^e. This follows by binomial expansion
of gamma^(S*d_p)=(1,p*b) mod p^2: at depth k the point increments
by p^k*(250*b*Z,b*X) mod p^(k+1). Its W slope is W'(Z)*b*X mod p.
The order of the point step mod p^k is exactly d_p*p^(k-1).
The corresponding shell density is
  m_p(h)=2/d_p * p/(p+1) * (1-p^(-2h)).

The Q roots modulo P are 3013,5656. The P first-lift exclusions
project to 7390,1279 modulo P. Thus on V_Q intersect H_P, the
P valuation is exactly one. Conversely on H_P minus V_P no Q
hit is possible. Put g=2/5039 and u=m_P, v=m_Q, w=m_L.
The union is the following disjoint arithmetic description:
  V_P;                                  density u
  V_Q intersect not H_P;                density (1-g)*v
  V_L intersect (H_P minus V_P);         density w*(g-u)
  V_L intersect not H_P intersect not V_Q; density w*(1-g)*(1-v).
On each line use the specified residues, their complements on the
stated periods, and CRT on the coprime coordinates. For example,
the last line uses a nonroot mod 5039, a Q nonhit mod P*Q^(2h-1),
and an L shell. This specifies a finite disjoint progression
family without enumerating one full period. The combined density
is 1-(1-w)*(1-u-(1-g)*v).

The joint modulus M=5039*761*(P*Q*L)^(2h-1) is minimal. For
each prime f|M the shift M/f changes the indicator somewhere:
for f=5039 or 761, take a depth-one parent which moves to a
nonroot, fix its first p digit at zero and turn the other rows off.
For f=P,Q,L start at a child beyond the last retained odd shell;
M/f toggles the last digit to exact odd valuation. For Q and L
choose the other tame coordinates to turn other rows off. For P,
the initial Q row is off by the disjoint first-lift projections;
the shift activates P regardless of the new Q reading. A smaller
period would imply that some M/f were a period. The verifier gives
native integer flip controls for all five factors at both caps.

The union of all odd depths for this same three-row panel has
ordinary t-density given by the same formula with h=infinity.
Indeed its difference from the cap-h panel is in the three tails
v_p>=2h+1, whose combined periodic density is at most
sum_p 2/(d_p*p^(2h)). This is a three-row result in the original t
variable, distinct from the candidate-R density and from any claim
about all inert primes or an additional norm witness.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from runpy import run_path


P,Q,L = 10079,161263,1523
ORDER = {P:5039,Q:P,L:761}
ROOTS = {P:(3043,3975),Q:(3013,5656),L:(92,341)}
SLOPES = {P:(9050,1029),Q:(143514,17749),L:(1489,34)}


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def crt(s, *rows):
    ans = (0,1)
    for row in rows:
        ans = s['join'](ans,row)
        assert ans is not None
    return ans[0]


def lift(s, p, branch, e):
    """The representative modulo d_p*p^(e-1) at the specified root."""
    modulus = ORDER[p]
    root = ROOTS[p][branch]
    for k in range(1,e):
        root = s['child'](p,root,modulus,k)
        modulus *= p
    assert 0 <= root < modulus and s['read'](root,p,e) == 0
    return root,modulus


def clocks(s):
    E,S,pell = s['E'],s['S'],s['pell']
    assert all(s['prime'](p) for p in (5039,761,P,Q,L))
    assert all(p%4 == 3 for p in ORDER)
    assert all(pow(11,(p-1)//2,p) == p-1 for p in ORDER)
    for p,d in ORDER.items():
        assert pell(S,p) != (1,0) and pell(S*d,p) == (1,0)
        x,z = pell(S*d,p*p)
        assert x == 1 and z%p == 0 and z//p
        assert s['row'](p,d) == list(ROOTS[p])
        for root,expected in zip(ROOTS[p],SLOPES[p]):
            x,t = pell(E+S*root,p)
            slope = (400*t**3+72*t)*x*(z//p)%p
            diff = (s['read'](root+d,p,2)-s['read'](root,p,2))//p%p
            assert slope == diff == expected
    labels = tuple(lift(s,P,j,2)[0]%P for j in (0,1))
    assert labels == (7390,1279) and not (set(labels)&set(ROOTS[Q]))


def read_shell(s, t, p, cap):
    """Returns exact small depth or cap+1 for the unresolved tail."""
    value = s['read'](t,p,cap+1)
    if value == 0:
        return cap+1
    e = 0
    while value%p == 0:
        e += 1
        value //= p
    return e


def mask(s, t, cap):
    return tuple(read_shell(s,t,p,cap)%2 == 1 for p in ORDER)


def shares(h):
    def row(p):
        limit = Fraction(2*p,ORDER[p]*(p+1))
        return limit if h is None else limit*(1-Fraction(1,p**(2*h)))

    u,v,w = (row(p) for p in ORDER)
    g = Fraction(2,5039)
    parts = u,(1-g)*v,w*(g-u),w*(1-g)*(1-v)
    assert sum(parts) == 1-(1-w)*(1-u-(1-g)*v)
    return parts


def minimum_period(s, h):
    cap = 2*h-1
    M = 5039*761*(P*Q*L)**cap
    for f in (5039,761,P,Q,L):
        step = M//f
        if f in (5039,761):
            p = P if f == 5039 else L
            base = next(a for a in ROOTS[p] if (a+step)%f not in ROOTS[p])
            kill = (0,761) if p == P else (0,5039)
            t = crt(s,(base,f),(0,P),(0,L),kill)
        else:
            constraints = {P:((0,761),),Q:((0,5039),(0,761)),L:((0,5039),(0,P))}
            t = crt(s,lift(s,f,0,cap+1),*constraints[f])
        before,after = mask(s,t,cap),mask(s,t+step,cap)
        assert any(before) != any(after)
        print('cap, missing prime, t, masks:',cap,f,t,before,after)
    return M


def controls(s, ori):
    W,pell,E,S = (s[k] for k in ('W','pell','E','S'))
    assert ori['recover'](W,12,10,538)[2] == (1390,383)
    for t,expected in ((0,1875),(2,625)):
        z = pell(E+S*t,11*3125)[1]
        f = 11*442**2+4*(50*z*z+9)*442-16
        assert f%3125 == expected and f%11 == 1
    assert s['v_unit'](3043,P) == (1,4026)
    assert s['v_unit'](6982058,P) == (2,9756)
    assert not any(mask(s,6982058,3))
    for a,t,expected in ((3043,2698722857600956,(1,1,0)),
                         (0,2085217283053644,(0,1,0))):
        assert crt(s,(a,5039),(3013,P),(0,Q),(0,761)) == t
        assert tuple(s['v_unit'](t,p)[0] for p in ORDER) == expected
        print('same Q reads, changed P parent, t, depths:',t,expected)


def main():
    s = pin('h91_first_joint_odd_veto',
            'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = pin('h91_oriented_relative_norm',
              '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    s['frozen_controls']()
    clocks(s)
    controls(s,ori)
    for h,expected in ((1,30566351331495276),
                       (2,187304374479063790724300380057722243364408)):
        M = minimum_period(s,h)
        parts = shares(h)
        counts = tuple(c*M for c in parts)
        assert all(c.denominator == 1 for c in counts) and sum(counts) == expected
        print('cap, exact period, count, density:',2*h-1,M,expected,sum(parts))
    whole = sum(shares(None))
    assert whole == Fraction(4817392904479805351,1496061384498318546720)
    print('all-depth three-row t-density:',whole)


if __name__ == '__main__':
    main()
