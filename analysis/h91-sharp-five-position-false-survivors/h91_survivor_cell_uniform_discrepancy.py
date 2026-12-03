#!/usr/bin/env python3
"""A clipped six-row survivor cell with no norm, and uniform window bounds.

Cell: 0<=t<107671037103, t=1175107921 mod 36516630239, obtained
from the old 10079 lift t=6982058 mod 5039*10079 and the archived
1439 base phase t=205 mod 719. Its three points all have six-row
depth tuple (2,0,0,0,0,0); their 1439 depth is exactly one.

Put A=50Z^2+9 and U=11R+2A. A positive-oriented solution would
satisfy U^2-11D^2=100W, U=2A+22 mod 88, and
2A<U<=1000 Z^2+128 by the exact height cutoff. Since 11 is a
nonresidue at P=10079, its depth two forces U,D divisible by P.
The new variables u=U/P,d=D/P retain the congruence and the whole
height with U=P*u. At q=1439, 11 is again a nonresidue. The
valuation of u^2-11d^2 is even: divide out the square of the
smaller coordinate valuation and the remaining form is nonzero
mod q. But 100W/P^2 has q-depth one. Thus the entire finite cell
has no admissible R,D. There is no new prime-panel scan: 1439
is the archived veto, now matched to these literal window survivors.

Uniform discrepancy. For an aggregated zero-hit signed residue
block c_a mod m, set C=sum_a c_a and
  G_m(s)=sum_(a<s)c_a-C*s/m, 0<=s<m.
The difference from N times the full-period pass fraction on
[lo,hi] is G(hi+1)-G(lo), G(t)=sum_m G_m(t mod m).
For an anchor D and a phase r mod D, constrain s=t mod m by
s=r mod gcd(m,D). Between successive jumps a+1, m*G_m(s) is an
affine integer function of s. Its conditional extrema are exactly
at the first and last permitted s of each such segment. Add the
lower and upper extrema over m to get L(r)<=G(t)<=U(r).
For any interval, absolute discrepancy is at most max U-min L.
For a specified length N it lies in the asymmetric interval
 min_r [L(r+N)-U(r)], max_r [U(r+N)-L(r)] (indices mod D).
The bounds are rigorous envelopes, not a claim of globally
synchronized extrema. The exact worst discrepancy would be the
range of G, since period shifts allow either endpoint ordering.
The code gives the exact integer-scaled envelopes without walking
any original m or full period and verifies the bounds on native
finite windows. Work per m is O((number of tested residues+1)*gcd(m,D)).
Only the fixed six-row caps are counted.
"""
from fractions import Fraction
from math import gcd, lcm
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from bisect import bisect_left


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def constrained_prefix(m,residues,prefix,g):
    """Exact extrema of m*G_m on each residue modulo g|m."""
    assert m%g == 0
    low,high = [None]*g,[None]*g
    C = prefix[-1]
    left = 0
    for i,right in enumerate([*residues,m-1]):
        mass = prefix[i]*m
        for r in range(g):
            first = left+(r-left)%g
            if first > right:
                continue
            last = right-(right-r)%g
            a,b = sorted((mass-C*first,mass-C*last))
            low[r] = a if low[r] is None else min(low[r],a)
            high[r] = b if high[r] is None else max(high[r],b)
        left = right+1
    assert all(a is not None and a<=b for a,b in zip(low,high))
    return low,high


def envelope(blocks,period,anchor):
    phase_sums = {}
    for j,m,r,prefix,_,_ in blocks:
        assert j == 0 and period%m == 0
        g = gcd(m,anchor)
        a,b = constrained_prefix(m,r,prefix,g)
        weight = period//m
        x,y = phase_sums.setdefault(g,([0]*g,[0]*g))
        for k in range(g):
            x[k] += weight*a[k]
            y[k] += weight*b[k]
    low,high = [0]*anchor,[0]*anchor
    for g,(a,b) in phase_sums.items():
        for k in range(anchor):
            low[k] += a[k%g]
            high[k] += b[k%g]
    return low,high


def cell(src):
    P,q = 10079,1439
    lo,hi = 0,107671037102
    a,m = src['join']((6982058,5039*P),(205,719))
    assert (a,m) == (1175107921,36516630239)
    first,last = (lo-a+m-1)//m,(hi-a)//m
    assert (first,last) == (0,2)
    assert src['prime'](q) and all(pow(11,(p-1)//2,p) == p-1 for p in (P,q))
    assert src['pell'](src['S'],88) == (1,0) and src['pell'](src['E'],88)[1] == 0
    ps = (P,161263,1523,3547,13003,66587)
    for j,units in enumerate(((6247,394),(2163,939),(8158,45))):
        t = a+j*m
        reads = tuple(src['v_unit'](t,p) for p in ps)
        assert tuple(e for e,_ in reads) == (2,0,0,0,0,0)
        assert reads[0] == (2,units[0]) and src['v_unit'](t,q) == (1,units[1])
        normalized = 100*src['read'](t,q,2)*pow(P*P,-1,q*q) % (q*q)
        assert normalized%q == 0 and normalized//q
        print('finite survivor t, six depths, 1439 read, normalized 1439 unit:',
              t,tuple(e for e,_ in reads),(1,units[1]),normalized//q)
    # Each point can separately be locked on the original E+St, with
    # all seven stated depths retained at every nonnegative translation.
    lock = lcm(5039*P**2,761,13*197,719*q)
    assert lock == 1032198368578629288920039
    assert all(src['pell'](src['S']*lock,p**k) == (1,0) for p,k in (
        (P,3),(161263,1),(1523,1),(3547,1),(13003,1),(66587,1),(q,2)))


def main():
    src = pin('h91_first_joint_odd_veto',
              'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = pin('h91_oriented_relative_norm',
              '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    old = pin('h91_finite_crt_tree',
              '8cf4db55e43d75b634630855c4d20b454ea3953d010da5a2af900138f9fd42eb')
    hist = pin('h91_private_digits_hit_histogram',
               '5955226c54e8aa62b018dfb5e75b0a3442a39d370e9d1327f3b0b834adc82042')
    win = pin('h91_six_row_clipped_windows',
              'b665c8ae25ba79bd49de8025ce878c1d3986623b60b990c21564eab5468029a2')
    hist['controls'](src,ori)
    t = win['first_four'](src)
    cell(src)

    residues,prefix,m = [0,2,7,24],[0,-3,4,-1,2],30
    for g in (1,2,3,5,6,10,15,30):
        lo,hi = constrained_prefix(m,residues,prefix,g)
        for r in range(g):
            exact = [m*prefix[bisect_left(residues,i)]-i*prefix[-1] for i in range(r,m,g)]
            assert (lo[r],hi[r]) == (min(exact),max(exact))

    for caps in ((1,)*6,(3,)*6,(1,3,1,3,1,3)):
        B = win['grouped'](win['compile_table'](src,old,caps),pass_only=True)
        M = lcm(*(d*p**k for (p,d,_),k in zip(win['DATA'],caps)))
        lo0,hi0 = envelope(B,M,1)
        D = 197
        lo,hi = envelope(B,M,D)
        plain = Fraction(hi0[0]-lo0[0],M)
        improved = Fraction(max(hi)-min(lo),M)
        assert improved < plain
        outward = {(1,)*6:304379,(3,)*6:2117518,(1,3,1,3,1,3):820000}
        assert improved < Fraction(outward[caps],1000)
        ceiling = lambda x: -(-x.numerator//x.denominator)
        print('caps, independent and 197-conditioned uniform ceilings:',caps,
              ceiling(plain),ceiling(improved))
        for a,b in ((0,t-1),(0,10**12),(t-20,t+21),(1175107921,1175107921)):
            counts,mu,_ = win['query'](B,a,b,0)
            N = b-a+1
            error = (counts[0]-N*mu[0])*M
            r,s = a%D,(b+1)%D
            assert lo[s]-hi[r] <= error <= hi[s]-lo[r]
            lb = min(lo[(i+N)%D]-hi[i] for i in range(D))
            ub = max(hi[(i+N)%D]-lo[i] for i in range(D))
            assert lb <= error <= ub
        q,_,_ = win['query'](B,1175107921,1175107921,0)
        assert q == [1]


if __name__ == '__main__':
    main()
