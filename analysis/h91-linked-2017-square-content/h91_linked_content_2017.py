#!/usr/bin/env python3
"""A physical linked-content obstruction on the literal H91 even branch.

Retain the exact t=t0+T0*u of the ideal-lattice certificate, and
V=W/(1621*C^2), C=10079*1439*90227. Let p=20278919 and q=2017.
The p-row tame order is 457*q and its four base roots project to
203,1386,265,1324 modulo q. The q-row has native order 1009 and
base roots 717,971. Its two first children project to 866,723
modulo q. These sets are disjoint. Thus p|V locks the q valuation
to either zero or one. Conversely q^2|V implies p does not divide
V. In particular no square-content g^2|V can have pq|g anywhere
on the whole literal even branch. This is a directed true-order
read, not independent CRT fixing of two valuation events.

General principle: if q^s divides the physical tame order of an
upper row, fixing any upper root fixes s lower-q digits. With a
compatible lower root base, the first disagreement of depth j<s
with its Hensel center forces exact lower depth 1+j. A split lower
prime then permits content k<=floor((1+j)/2), with a primitive
root obligation at exponent 1+j-2k. An inert lower prime needs
the whole exponent removed by a square. Without a disagreement
only a lower bound is known. Neither a matching order nor a local
root alone proves a root modulo the entire remaining cofactor.

The mod-1009 root 717 is compatible with every p depth in the
first p base class by CRT, since gcd(1009,457*q*p)=1. We give three
explicit subprogressions with p depths 1,2,4 and identical exact
q depth-one read. The odd branch forbids every (g,z). On the even
branches p^h is forced in g, q cannot enter g, and q occurs to
exactly the first power in N=V/g^2. Thus sqrt(11) modulo the actual
q-factor is an obligatory partial CRT root; no root modulo N is
asserted. The genuine q-depth-two neighbor stays at the same lower
base but is p-free, so absorption of q is then locally possible.

On the joint even branch a native square-root-of-minus-one at q
converts the actual Pell read -A/2 to the two sqrt(11) residues.
The old ideal-lattice routine reconstructs both split generators
46 +/- 3 sqrt(11). Their norm is q and their orientation character
x*(-1)^y mod 11 is 9. Hence a full cofactor norm, if it exists,
must split off one such factor after removing p^(2h), leaving
V/(p^(2h)*q) with phase x*(-1)^y=4 mod 11. The scalar p^h has
character one. The original positive congruence and height then
remain exactly those of the pinned unit reconstruction. No
complete cofactor norm or tenth witness is obtained here.
"""
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path


q,e0 = 2017,1009


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def lower_clock(src,base):
    literal = base['literal']
    p,d,T0 = (base[k] for k in ('p','d','T0'))
    pell,S = src['pell'],src['S']
    assert src['prime'](q) and src['prime'](e0) and d == 457*q
    assert q%4 == 1 and pow(11,(q-1)//2,q) == 1 and gcd(e0,d*p) == 1
    start = pell(src['E']+S*literal(0),q)
    step = pell(S*T0,q)
    assert step != (1,0) and pell(S*T0*e0,q) == (1,0)
    assert pell(S*T0*e0,q*q) == (1,1209*q)
    state,roots = start,[]
    for u in range(e0):
        if src['W'](state[1])%q == 0:
            roots.append(u)
        state = src['mul'](state,step,q)
    assert state == start and roots == [717,971]
    children = []
    for a,expected in zip(roots,((1592,1037,301399,866),(2000,980,1535660,723))):
        u = src['read'](literal(a),q,2)
        v = src['read'](literal(a+e0),q,2)
        assert u%q == v%q == 0
        slope = (v-u)//q%q
        child = a+e0*((-u//q)*pow(slope,-1,q)%q)
        assert (u//q,slope,child,child%q) == expected
        assert not src['read'](literal(child),q,2)
        children.append(child%q)
    high = (28441,112321,431903,630628)
    assert [r%q for r in high] == [203,1386,265,1324]
    assert not (set(children)&{r%q for r in high})
    print('native upper projections and excluded lower children:',[r%q for r in high],children)


def exact_controls(src,base,ideals):
    p,d,T0,literal,C = (base[k] for k in ('p','d','T0','literal','C'))
    pell,S,E = src['pell'],src['S'],src['E']
    records = (
        (1,28441,17664392548915336,18860711197700399,6316102),
        (2,8821012269905,307420308145306299905604,382474834660559377588681,8921987),
        (4,4600225958838076878841611368,116289399488973474794689540913459676322,
         157286868739587946481734754974436498041,8049453),
    )
    comparison = None
    for depth,a,u,M,unit in records:
        assert src['join']((a,d*p**depth),(717,e0)) == (u,M)
        assert u%q == 203 and M%(q*e0) == 0
        t = literal(u)
        assert src['v_unit'](t,p) == (depth,unit) and src['v_unit'](t,q) == (1,532)
        assert pell(S*T0*M,p**(depth+1)) == (1,0) and pell(S*T0*M,q*q) == (1,0)
        state = pell(E+S*t,q*q)
        if comparison is None:
            comparison = state
        else:
            assert state == comparison
        print('joint native u, period, p and q depths:',u,M,depth,1)
        if depth == 2:
            Z = state[1]%q
            A = (50*Z*Z+9)%q
            assert (Z,A) == (960,1644) and 229**2%q == q-1
            z = -A*pow(2,-1,q)%q
            assert z*z%q == q-11
            roots = [z*j%q for j in (229,q-229)]
            assert roots == [1360,657]
            gens = [ideals['generator'](q,g) for g in roots]
            assert gens == [(46,3),(46,-3)]
            assert all(x*(-1 if y%2 else 1)%11 == 9 for x,y in gens)
            assert 532*pow(1621*C*C*p**2,-1,q)%q == 1086
            print('true partial roots on primitive modulus, ideal generators:',roots,gens)

    # Same lower tame root, but its deeper digit forces the upper row absent.
    assert 301399%e0 == 717 and 301399%q == 866
    assert src['v_unit'](literal(301399),q) == (2,796)
    assert src['v_unit'](literal(301399),p) == (0,17583687)
    assert pell(S*T0*e0*q*q,q**3) == (1,0)
    print('native deeper q comparison, u, depths:',301399,0,2)
def main():
    src = pin('h91_first_joint_odd_veto',
              'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    old = pin('h91_two_prime_unit_orbits',
              '589aa5ff370471057e96f5aadb6c5937a4f61aeaa69cbd8161cff5e49373cdc1')
    ideals = pin('h91_ideal_lattice_reconstruction',
                 'a97ba608ade071c9f18e520d83deeca0b00caa119b0f22335534a029d4c378b0')
    base = pin('h91_even_branch_content_descent',
                '0528171d7ae255dfcd1487f9e27b8198ebdb176820bce2044c0afc72d3940e5f')
    src['frozen_controls']()
    ideals['native'](src,old)
    assert (ideals['t0'],ideals['step']) == (base['t0'],base['T0'])
    base['verify_clock'](src)
    lower_clock(src,base)
    exact_controls(src,base,ideals)


if __name__ == '__main__':
    main()
