#!/usr/bin/env python3
"""First joint high odd vetoes on the literal frozen H91 Pell progression.

For each prescribed exact valuation e, a simple Hensel row supplies a
parent class modulo d*p**(e-1) and a forbidden child modulo d*p**e.
Join the parents and the retained anchor first. On a joined class a+M*u
each child is then impossible, forced, or exactly one forbidden u mod p.
With h distinct free primes all > h, h+1 consecutive quotient indices
suffice to find the first point on a surviving branch.
"""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
GAMMA = (39480499,2496966)
P,Q,R = 10079,161263,1523


def mul(a,b,m):
    x,z = a
    y,w = b
    return (x*y+250*z*w)%m,(x*w+z*y)%m


def pell(n,m):
    a,b = (1,0),GAMMA
    if n < 0:
        b,n = (b[0],-b[1]),-n
    while n:
        if n&1:
            a = mul(a,b,m)
        b,n = mul(b,b,m),n//2
    return a


def W(z):
    return 100*z**4+36*z*z+5


def read(t,p,e):
    mod = p**e
    return W(pell(E+S*t,mod)[1])%mod


def v_unit(t,p):
    e = 0
    while not (local := read(t,p,e+1)):
        e += 1
    return e,local//p**e


def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))


def join(x,y):
    a,m = x
    b,n = y
    g = gcd(m,n)
    if (b-a)%g:
        return None
    r = n//g
    k = (b-a)//g*pow(m//g,-1,r)%r if r > 1 else 0
    return a+m*k,m*r


def row(p,d):
    assert p%4 == 3 and prime(p) and gcd(p,d) == 1
    start = point = pell(E,p)
    step = pell(S,p)
    roots = []
    for t in range(d):
        if W(point[1])%p == 0:
            roots.append(t)
        point = mul(point,step,p)
        assert (point == start) == (t == d-1)
    return roots


def child(p,a,m,e):
    q = p**e
    f,g = read(a,p,e+1),read(a+m,p,e+1)
    assert f%q == g%q == 0
    slope = (g-f)//q%p
    assert slope
    b = a+m*(-(f//q)*pow(slope,-1,p)%p)
    assert read(b,p,e+1) == 0
    return b


def shells(p,d,roots,depth):
    m = d
    for e in range(1,depth):
        roots = [child(p,a,m,e) for a in roots]
        m *= p
    return [((a,m),(child(p,a,m,depth),p*m)) for a in roots]


def project(a,M,p,forbidden):
    b,n = forbidden
    g = gcd(M,n)
    if (b-a)%g:
        return 'absent',None
    if n == g:
        return 'forced',None
    assert n//g == p
    return 'digit',(b-a)//g*pow(M//g,-1,p)%p


def branches(anchor,primes,shells_by_prime):
    assert len(set(primes)) == len(primes)
    for chosen in product(*(shells_by_prime[p] for p in primes)):
        cell = anchor
        for parent,_ in chosen:
            cell = join(cell,parent)
            if cell is None:
                break
        if cell is None:
            continue
        a,M = cell
        holes = {}
        for p,(_,forbidden) in zip(primes,chosen):
            how,u = project(a,M,p,forbidden)
            if how == 'forced':
                break
            if how == 'digit':
                holes[p] = u
        else:
            yield a,M,holes


def first(cell,lo,hi=None):
    a,M,holes = cell
    u0 = (lo-a+M-1)//M
    h = len(holes)
    assert not holes or h < min(holes)
    for u in range(u0,u0+h+1):
        t = a+u*M
        if hi is not None and t > hi:
            return None
        if all(u%p != z for p,z in holes.items()):
            return t
    raise AssertionError('one residue per prime cannot cover the prefix')


def frozen_controls():
    assert GAMMA[0]**2-250*GAMMA[1]**2 == 1
    assert E%128 == S%128 == 64
    assert pell(E//2,25)[0] == pell(S//2,25)[0] == 1
    # Clearing by (1-250*t*t)**8 gives a polynomial of degree at most 16.
    for t in range(17):
        den = 1-250*t*t
        u,y = Fraction(2*t,den),Fraction(1+250*t*t,den)
        z = 2*u*y
        a,b = -60*u*u+(9+16*y)/25,80*u*u+(-12+12*y)/25
        c,d = 200*u*u+2,-100*u*u+3
        positives = {
            0:(20*z*z-6*z,10*z*z+12*z),
            1:(20000*u**4+280*u*u,10000*u**4-360*u*u-1),
            5:(20*z*z-4*z+2,10*z*z+8*z+1),
            13:(a*c-b*d,a*d+b*c),
            16:(1400*u**3*y-40*u*u-4,200*u**3*y+20*u*y+280*u*u),
            17:(20*z*z+4,10*z*z+1),
            18:(20*z*z+3,10*z*z+3),
            26:(20*z*z+5,10*z*z-1),
            29:(20*z*z+2,10*z*z+5),
        }
        assert len(positives) == 9
        assert all(v*v+w*w == 5*W(z)-25+j for j,(v,w) in positives.items())

    offsets = (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)
    gates = {(1,j) for j in offsets} | {(2,j) for j in range(-31,90,4)}
    witnesses = [
        (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
        (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
        (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
        (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
    ]
    assert len(gates) == 47
    for c,j,p in witnesses:
        assert (c,j) in gates and p%4 == 3 and prime(p)
        m = p*p
        assert pell(S,m) == (1,0)
        residue = (c*(5*W(pell(E,m)[1])-25)+j)%m
        assert residue and residue%p == 0
        if (c,j) == (2,73):
            assert residue == 4259*4017
        gates.remove((c,j))
    small = (3,7,11,19,23,31)
    for p in small:
        assert pell(E//2,p*p) == pell(S//2,p*p) == (1,0)
    assert pell(E,4)[1] == pell(S,4)[1] == 0
    assert len(gates) == 23
    for _,j in gates:
        two = j & -j
        assert (4*two <= 64 and (j//two)%4 == 3) or any(
            (j%p == 0 and j%(p*p) != 0)
            or (j%(p**3) == 0 and j%(p**4) != 0) for p in small
        )
    print('original 9 identities, 47 negative gates and exact e=73')


def main():
    frozen_controls()
    for lo in range(-25,25):
        cell = (3,11,{5:2,7:4})
        hi = lo+18
        assert first(cell,lo,hi) == next((t for t in range(lo,hi+1)
            if t%11 == 3 and ((t-3)//11)%5 != 2 and ((t-3)//11)%7 != 4),None)

    primes = (P,Q,R)
    d = {P:5039,Q:10079,R:761}
    roots = {p:row(p,d[p]) for p in primes}
    assert roots == {P:[3043,3975],Q:[3013,5656],R:[92,341]}
    target = {p:shells(p,d[p],roots[p],1 if p == P else 3) for p in primes}
    # The q clock reads the smaller p's second-level digit. Neither of
    # the q phases equals a p zero-lift, so this veto is locked at one.
    assert {b%P for _,(b,_) in target[P]} == {7390,1279}
    assert set(roots[Q]).isdisjoint({7390,1279})
    assert {p:[a for (a,_),_ in target[p]] for p in (Q,R)} == {
        Q:[182536840410393,25202759248014],R:[1232464705,1048423192]
    }
    print('base rows',[(p,d[p],roots[p]) for p in primes])
    print('actual parent and child classes',target)
    anchor = (43494,811*1621)
    fixed_read = join(anchor,(3043,229*5039))
    assert fixed_read == (1191514535713,1516993464461)
    assert pell(E+S*fixed_read[0],5039**2) == (10162137,4015466)
    assert pell(S*fixed_read[1],5039**2) == (1,0)

    fixtures = (
        ((0,1),8,244732807847005285990161410,2331394333472770193870781041,
         ((1,2760),(3,138041),(3,981))),
        (anchor,8,303215627873511341087450521959539,
         3064923264007641352738538750710871,((1,2760),(3,4073),(3,130))),
        (fixed_read,4,97490515554791269670454631645805380,
         701867427457749869777125373912789459,((1,2760),(3,119472),(3,643))),
    )
    for chart,count,minimum,mod,expected in fixtures:
        cells = sorted(branches(chart,primes,target))
        assert mod == lcm(chart[1],d[P],d[Q]*Q**2,d[R]*R**2)
        assert len(cells) == len({a for a,_,_ in cells}) == count
        assert all(M == mod for _,M,_ in cells)
        assert {tuple(h) for _,_,h in cells} == {(Q,R)}
        assert cells[0][0] == minimum
        assert min(first(cell,0) for cell in cells) == minimum
        assert all(first(cell,0,minimum-1) is None for cell in cells)
        reads = tuple(v_unit(minimum,p) for p in primes)
        assert reads == expected
        print('anchor',chart,'parent residues',[a for a,_,_ in cells],
              'modulus',mod,'least',minimum,'actual reads',reads)

    cell = min(branches((0,1),primes,target))
    t,M,holes = cell
    assert holes == {Q:147781,R:391}
    u,_ = join((holes[Q],Q),(holes[R],R))
    bad = t+M*u
    assert bad == 55235812112955370906056533283339749
    assert tuple(v_unit(bad,p) for p in primes) == ((1,2760),(4,75781),(4,141))
    assert first(cell,bad,bad+M-1) is None and first(cell,bad) == bad+M
    assert tuple(v_unit(bad+M,p)[0] for p in primes) == (1,3,3)
    lock = M*Q**2*R**2
    assert all(pell(S*lock,p**e) == (1,0) for p,e in ((P,2),(Q,5),(R,5)))
    assert not list(branches((bad,lock),primes,target))
    print('same-parent even control',bad,'digits',holes,
          'next true point on this parent',bad+M,'infinite control modulus',lock)


if __name__ == '__main__':
    main()
