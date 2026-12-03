#!/usr/bin/env python3
"""Exact paired frozen-row overlap and an independence obstruction.

For a good odd prime p, let d_p be the physical order of gamma^S
modulo p. Its norm is one, hence d_p divides p-(250/p), and for
p<q the larger prime q cannot divide d_p. Assume both rows have
ordinary depth-one unit slopes at every base root a mod d_p.
Then exact Hensel descent gives a center alpha_a in Z_p and
v_p(W(t))=1+v_p(t-alpha_a) on the corresponding tame class.
Indeed shifting t by d_p*p^i changes W by a unit times p^(i+1)
modulo p^(i+2). For coefficient depth l>1 the analogous statement
on active W=0 mod p^l branches starts at l, and nonactive branches
have a constant valuation below l. The CRT argument below also
works with those branches and their individual weights.

For p<q put g=gcd(d_p,d_q), s=v_p(d_q). The pair of base roots
a,b is admissible iff a=b mod g. On that pair the q lift coordinate
is free, and the p lift coordinate is in b mod p^s with higher
digits free. Let theta(a,b) be its conditional probability of a
p-odd valuation. A first disagreement j=v_p(b-alpha_a)<s gives
theta=1 for j even and 0 otherwise. A full prefix match gives
theta=p/(p+1) if s even, 1/(p+1) if s odd. A finite cap uses the
same test truncated by 1+j<=cap and the geometric tail truncated
at cap. For ordinary rows the exact intersection is
  eta_q * g/(d_p*d_q) * sum_{compatible (a,b)} theta(a,b),
where eta_q=q/(q+1) or the capped row-root probability. This is
also valid for two different caps. Agreement of all tame periods
alone does not give factorization. Disjointness means all theta
are zero; conditional nesting on the lower root locus means all
compatible theta are one. Full nesting V_q in V_p also needs every
compatible lower tame class for every b to be a root. Reverse
inclusion of a nonempty V_p is impossible for ordinary rows,
since the free q digits can always produce an even valuation.

Write m,n for the two numbers of base roots and T for the number
of compatible root pairs. Let A be the number of compatible pairs
with a mismatch of even depth before s, and C the number of full
matches through s. All-depth independence is equivalent to
  g*((p+1)*A + (p if s even else 1)*C) = p*m*n.
For T<p and m,n positive, odd s rules it out by reduction mod p.
Even s then requires A=0 and g*C=m*n. In the case s=0 this is
the exact common-tame balance condition g*T=m*n. W is quartic
in Z and each root Z has at most two X, so both root counts are
at most 8 and the T<p premise is automatic for p>64.

The finite-cap obstruction is stronger. If s>0 and p does not
divide mn, at odd cap k the lower marginal has exact denominator
p^k at p: its top shell contributes (p-1)/p^k per base root.
Conditional on V_q, at most max(k-s,0) formerly free lower digits
remain. The tame and branch averaging denominators are p-units.
Thus the conditional probability cannot equal the marginal for
any odd cap k, even when the infinite equation could balance.
All exact shell conditions are finite congruences. Their limiting
ordinary t-densities follow by bounding the two periodic deep tails.
"""
from fractions import Fraction
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def valuation(n,p):
    assert n
    a = 0
    while n%p == 0:
        a,n = a+1,n//p
    return a


def odd_weight(p,s=0,cap=None):
    if cap is None:
        return Fraction(1 if s%2 else p,p+1)
    return sum((Fraction(p-1,p**(i+1)) for i in range(s%2,cap-s,2)),Fraction(0))


def table(src,p,d,roots):
    assert src['row'](p,d) == list(roots)
    x,z = src['pell'](src['S']*d,p*p)
    assert x == 1 and z and z%p == 0
    for a in roots:
        f,shifted = src['read'](a,p,2),src['read'](a+d,p,2)
        assert f%p == shifted%p == 0 and (shifted-f)//p%p
    return p,d,roots


def overlap(src,lower,upper,pcap=None,qcap=None):
    p,d,aa = lower
    q,e,bb = upper
    assert p < q and d%p != 0 and d%q != 0 and e%q != 0
    g,s = gcd(d,e),valuation(e,p)
    A,C,T,total = 0,0,0,Fraction(0)
    for a in aa:
        alpha,period = a,d
        for i in range(1,s+1):
            alpha = src['child'](p,alpha,period,i)
            period *= p
        for b in bb:
            if (a-b)%g:
                continue
            T += 1
            if (alpha-b)%p**s == 0:
                C += 1
                total += odd_weight(p,s,pcap)
            else:
                j = valuation(alpha-b,p)
                assert j < s
                if j%2 == 0:
                    A += 1
                    if pcap is None or 1+j <= pcap:
                        total += 1
    qweight = odd_weight(q,cap=qcap)
    joint = qweight*Fraction(g,d*e)*total
    a_marginal = Fraction(len(aa),d)*odd_weight(p,cap=pcap)
    b_marginal = Fraction(len(bb),e)*qweight
    if pcap is None and qcap is None:
        assert (joint == a_marginal*b_marginal) == (
            g*((p+1)*A+(1 if s%2 else p)*C) == p*len(aa)*len(bb))
    return (g,s,T,A,C),joint,a_marginal*b_marginal


def controls(src,ori):
    W,pell,E,S = (src[k] for k in ('W','pell','E','S'))
    assert ori['recover'](W,12,10,538)[2] == (1390,383)
    for t,expected in ((0,1875),(2,625)):
        z = pell(E+S*t,11*3125)[1]
        f = 11*442**2+4*(50*z*z+9)*442-16
        assert f%3125 == expected and f%11 == 1
    p,q,L = 10079,161263,1523
    assert src['v_unit'](3043,p) == (1,4026)
    assert src['v_unit'](6982058,p) == (2,9756)
    for t,read in ((88,((1,2405),(0,9313))),(90,((0,683),(1,5234)))):
        assert tuple(src['v_unit'](t,r) for r in (3547,13003)) == read
        print('same tame clock, t and actual reads:',t,read)
    for t,reads in ((3043,(1,0)),(2698722857600956,(1,1)),(2085217283053644,(0,1))):
        assert tuple(src['v_unit'](t,r)[0] for r in (p,q)) == reads
    for t,e,unit in ((2217332227754377715186,2,9756),(4108055682446628821022,3,9254)):
        assert t%(5039*p) == 6982058 and t%(761*L) == 92
        assert src['v_unit'](t,p) == (e,unit)
        assert src['v_unit'](t,q) == (0,138689) and src['v_unit'](t,L) == (1,57)
        print('same fixed first P digit and L read, t and P read:',t,(e,unit))
    assert odd_weight(p,1) == Fraction(1,10080)


def main():
    src = pin('h91_first_joint_odd_veto',
              'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = pin('h91_oriented_relative_norm',
              '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    src['frozen_controls']()
    L = table(src,1523,761,(92,341))
    a = table(src,3547,197,(88,166))
    b = table(src,13003,197,(90,164))
    P = table(src,10079,5039,(3043,3975))
    Q = table(src,161263,10079,(3013,5656))
    for lower,upper,wanted,numerator in ((a,b,(197,0,0,0,0),Fraction(0)),
                                         (L,a,(1,0,4,0,4),Fraction(5402081,202656001596)),
                                         (P,Q,(1,1,4,4,0),Fraction(161263,2047572273596))):
        actual,joint,product = overlap(src,lower,upper)
        assert actual == wanted and joint == numerator
        print('p, q, (g,s,T,A,C), joint and product:',lower[0],upper[0],actual,joint,product)
    for cap in (1,3,5):
        cond = overlap(src,P,Q,cap,3)[1]/(Fraction(2,10079)*odd_weight(161263,cap=3))
        marg = Fraction(2,5039)*odd_weight(10079,cap=cap)
        assert cond == Fraction(2,5039) and valuation(marg.denominator,10079) == cap
    controls(src,ori)


if __name__ == '__main__':
    main()
