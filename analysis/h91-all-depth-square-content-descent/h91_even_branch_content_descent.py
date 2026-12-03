#!/usr/bin/env python3
"""Exact content descent on the literal H91 r-depth-two branch.

Retain the entire old progression t=t0+T0*u, u>=0, from the
one-root reconstruction (r=90227 of depth two). Its cofactor is
V=W/(1621*C^2), C=10079*1439*90227. This file uses one archived
prime p=20278919 and no prime panel search. Its physical order on
the locked clock is d=457*2017, with exact step depth one.

The four complete base root labels in u are obtained by translating
the four archived labels. For completeness, sqrt(250) is split at
p. In its scalar coordinate w=X+sqrt(250)*Z, w is nonzero and
10000*w^4*W=G(w), the even degree-eight polynomial from the Pell
trace. The step orbit is a coset of an odd-order group, so it
contains at most one of w and -w for each of the four root pairs.
Thus four distinct verified labels exhaust the base roots. The
least native u with positive p-depth is 28441 and has depth one.

For a root of depth >=e on a parent class modulo m=d*p^(e-1),
gamma^(S*T0*m)=(1,p^e*b) mod p^(e+1), with b a unit. On this
parent W/p^e is affine modulo p in the next digit, with the
same nonzero slope at all depths of that initial root. Hence
there is one next child and every other digit has exact depth e.
These are nonempty infinite subprogressions of the same literal
E+St with all old checked depths retained. The code gives explicit
depths one through four and the first-lift class of every root.

The one-root certificate for V is g^2|V and z^2=11 mod V/g^2.
Since (11/p)=-1, any cert must remove *all* p-content. For odd
depth e this is impossible for every g. For e=2h it forces
v_p(g)=h and gives an exact bijection to certificates for
U=V/p^(2h), with g=p^h*g'. There is no hidden p-part in the new
modulus. Also p=1 mod 11 and p is odd, so x*(-1)^y=3 mod 11
is the same cofactor phase after this descent. Therefore no
fixed bounded p-content rule covers all the even shells, either.

At depths two and four we check native conic residues for U at
p, retain the three old local reads at 10079,1439,90227 after
rescaling, and match the orientation mod 88 via CRT. These
are local cofactor conic passes, not roots modulo the entire
unknown primitive cofactor and not an integer norm witness.
"""
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path


t0 = 64631324164245514393583497656027420890866667
T0 = 280022543739129545452861894442299335787885807
C = 10079*1439*90227
p,d = 20278919,457*2017
archive_a,archive_m = 399680053537090,2136761495307287
archive_roots = (53566,341072,534570,822076)


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def literal(u):
    return t0+T0*u


def read(src,u,e):
    return src['read'](literal(u),p,e)


def child(src,a,m,e):
    c,v = read(src,a,e+1),read(src,a+m,e+1)
    assert c%p**e == v%p**e == 0
    slope = (v-c)//p**e%p
    assert slope
    b = a+m*((-c//p**e)*pow(slope,-1,p)%p)
    assert read(src,b,e+1) == 0
    return b,slope


def verify_clock(src):
    assert all(src['prime'](q) for q in (p,457,2017))
    assert p == 22*d+1 and d%2 == 1 and gcd(T0,d*p) == 1
    assert pow(250,(p-1)//2,p) == 1 and pow(11,(p-1)//2,p) == p-1 and p%11 == 1
    S,pell = src['S'],src['pell']
    assert pell(S*T0*d,p) == (1,0)
    assert all(pell(S*T0*(d//q),p) != (1,0) for q in (457,2017))
    a,b = pell(S*T0*d,p*p)
    assert a == 1 and b%p == 0 and b//p
    roots = sorted((archive_a+archive_m*j-t0)*pow(T0,-1,d)%d for j in archive_roots)
    assert roots == [28441,112321,431903,630628]
    assert all(read(src,t,1) == 0 for t in roots)
    assert src['v_unit'](t0,p) == (0,18251875)

    for a,expect in zip(roots,((6316102,8015758,8821012269905),
                               (605214,12263161,18572993771638),
                               (4839653,8732406,17559810494183),
                               (20242804,11546513,9834195547360))):
        b,s = child(src,a,d,1)
        unit = read(src,a,2)//p
        assert (unit,s,b) == expect
        print('native u root, depth-one unit, slope, next child:',a,unit,s,b)
    return roots[0]


def local_controls(src,u,e,x,y):
    # U=V/p^e on this even shell. Neither a primitive modulus N
    # nor a root modulo all of it is materialized here.
    value = read(src,u,e+1)//p**e*pow(1621*C*C,-1,p)%p
    assert value == (x*x-11*y*y)%p and value
    X,Y = (3,88),(0,88)
    for q,b in ((10079,5092),(1439,72),(90227,31748)):
        depth = src['read'](literal(u),q,3)
        assert depth%q**2 == 0 and depth
        unit = depth//q**2*pow(1621*(C//q)**2*pow(p,e,q),-1,q)%q
        z = b*pow(p**(e//2),-1,q)%q
        assert z*z%q == unit
        X,Y = src['join'](X,(z,q)),src['join'](Y,(0,q))
    X,Y = src['join'](X,(x,p)),src['join'](Y,(y,p))
    assert X[1] == Y[1] == 88*C*p and X[0]%11 == 3 and Y[0]%2 == 0
    print('native even depth, true conic CRT phase (x,y,modulus):',e,X[0],Y[0],X[1])


def main():
    src = pin('h91_first_joint_odd_veto',
              'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    old = pin('h91_two_prime_unit_orbits',
              '589aa5ff370471057e96f5aadb6c5937a4f61aeaa69cbd8161cff5e49373cdc1')
    ideals = pin('h91_ideal_lattice_reconstruction',
                 'a97ba608ade071c9f18e520d83deeca0b00caa119b0f22335534a029d4c378b0')
    src['frozen_controls']()
    ideals['native'](src,old)
    assert (t0,T0) == (ideals['t0'],ideals['step'])
    a,m = verify_clock(src),d
    for e,v,unit in ((1,28441,6316102),(2,8821012269905,8921987),
                     (3,218844934500806408211,7401253),
                     (4,4600225958838076878841611368,8049453)):
        assert a == v and read(src,v,e+1) == unit*p**e
        assert src['pell'](src['S']*T0*m*p,p**(e+1)) == (1,0)
        print('exact shell depth, u, modulus, first unit:',e,v,m*p,unit)
        if e == 2:
            local_controls(src,v,e,906568,1)
        if e == 4:
            local_controls(src,v,e,14100182,0)
        a,s = child(src,a,m,e)
        assert s == 8015758
        m *= p


if __name__ == '__main__':
    main()
