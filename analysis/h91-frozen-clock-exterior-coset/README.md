# Exact outside-order coset gate on the frozen H91 clock

Write the literal exponent as n=A+Bj=g(a+bj), with gcd(a,b)=1
and b odd, and retain the original denominator. For a selected finite
prime panel, factor ord_p(gamma^g)=m_p f_p into its b-supported and
b-coprime parts. Choose L=lcm(f_p) and j_0=-a/b modulo L. The projected
clock j=j_0+Lv neutralizes the f_p parts.

For each row set e_p=gcd(m_p,b) and k_p=m_p/e_p. In the cyclic
residue torus the values y=gamma^(2n) form exactly the size-k_p coset
of y_0=gamma^(2(A+Bj_0)) in the m_p subgroup. In fact
gcd(m_p,2bL)=e_p, since m_p is odd and coprime to L. The exponent of
y_0 in that m_p subgroup is a unit at every prime dividing m_p.
A quartic root is reached iff y^k_p=y_0^k_p. It then fixes one
v-class modulo k_p.

If m_p>1, the quotient order e_p is odd and larger than one.
The coset of y_0 is a generator, so it is distinct from its inverse.
The quartic y^4+356y^3+49286y^2+356y+1 is reciprocal. Each non-self-
reciprocal root pair contributes at most one compatible root, and
any self-reciprocal root is excluded (its quotient has order at
most two). Thus at most two v-classes are hit by a row. A cover
using these rows alone must have sum(c_p/k_p)>=1 by counting a
common finite period, even before imposing odd valuation.

At p=66587, m_p=33293, f_p=1, and k_p=13. The roots 1753 and
34528 have thirteenth powers 7446 and 21364, while the actual clock
has y^13=59868 throughout. The row therefore adds no hits. Before
locking the clock, the actual original exponent at t=1725 reaches
one of these same roots and has exact valuation one. The seven
named rows remain units on j=131842838 mod 332781301, with original
denominator locks, nine identities, 47 negatives, and e=73.

Run `python3 -I -B replay.py` in this directory; the replay
checks byte pins on both fixtures before running. Public source:
[original Pell inputs](https://github.com/Samsen879/a303656/blob/8533b1f43f34666b5a2f88700a3ab332e9ac614f/analysis/analysis/h91_kernel_gap_five_halves_wave199/h91_crossphase.py)
and [original control fixture](https://github.com/Samsen879/a303656/blob/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_odd_veto.py).
This is a finite-panel obstruction and a reusable local counting
tool, not a global square-norm witness or an additional positive.
