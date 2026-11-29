**The new degree-eight family realizes five simultaneous integer norms at offsets \(0,5,10,20,25\), with all 47 negative requirements and the exact \(e=73\) residue.** It keeps 43 of the previous quartic’s negative witnesses. The four replacements are necessary on the chosen quartic, since the previous primes have no root even modulo \(p\).

### A second cover with integer parameters

In the preceding quartic construction, take the first denominator \(d=1\) and write \(a=2z\). Then
\[
n=2z^2-1,\qquad t=5(n^2-1)=20z^2(z^2-1).
\]
The offsets \(5,10,20,25\) retain their integer identities. For the fifth offset, use the factorization of \(t\) and impose
\[
z=\frac{b^2+D^2+1}{2D},\qquad z^2-1=(z-D)^2+b^2.
\]
This gives integer coordinates for \(t\) by multiplying the latter norm by \(20z^2\). The factorization at \(d=1\) is essential to this argument. For a general first denominator, the earlier idea of representing \(a^2-4\) as a two-square norm only yields a three-square expression for \(n^2-1\).

The new cover can preserve a prescribed class \(z\equiv z_0\bmod S\) without factoring \(D\). The reusable criterion is to supply, at each prime power \(q\) of \(2S\), local data \(b,D,U,V\) satisfying
\[
D\text{ a unit},\qquad b^2+D^2+1\equiv2Dz_0,\qquad U^2+V^2\equiv D\pmod q.
\]
CRT gives residues for all four variables. Lift \(U,V\) primitively while keeping those residues, then set \(D=U^2+V^2\). To make the lift primitive, fix a nonzero \(V\) and take \(U\equiv1\) modulo the part of \(|V|\) coprime to \(2S\). Local primitivity handles the remaining primes. Now \(U/V\bmod D\) is a square root of \(-1\). Impose \(b\equiv U/V\bmod D\) and its chosen class modulo \(2S\). The quotient defining \(z\) is integral and remains in the prescribed class throughout that progression in \(b\).

Here the dyadic choice \(z=17,\ b=12,\ D=5\) preserves \(v_2(t)=7\). At the six small odd guard primes use \(z=1,\ b=0,\ D=1\) modulo \(p^4\). At the other witness primes, \(z^2-1\) is a unit. Its norm circle gives a representation \((z-D)^2+b^2\) with \(D\) a unit, and a second norm circle supplies \(U^2+V^2=D\). Both lift modulo \(p^2\).

### Exact controls and scope

The replay retains 20 of the 24 previous odd-prime residues exactly, including
\[
2t+73\equiv4259\cdot4017\pmod{4259^2}.
\]
For the other four, the old local equation \(20z^2(z^2-1)\equiv-h/2\bmod p\) has no root. The replacement primes for \(h=29,37,41,61\) are \(179,199,191,227\), respectively. The 23 small-prime and dyadic negative blocks remain inherited.

This is a genuine further cover. On the base quartic \(20z^2(z^2-1)\), offset 0 has no rational-function two-square identity because the polynomial is negative on \(0<|z|<1\). The nearby first-denominator choice \(d=3\) also fails for offset 0 in the integer chart: integrality forces \(a=6z\), giving \(t=60z^2(3z^2+1)\), whose 3-adic valuation is odd for \(z\ne0\).

The new family changes the previous quartic denominator and remains outside the integral Pell polynomial. It gives no frozen Pell gain or claim about a sixth offset.


### Replay

Run `python replay.py` with Python 3.8+. Exact congruences make all the witnesses persist along the entire integer parameter progression with positive targets. Four old odd-prime witnesses must be replaced for the specific new base quartic, not for every possible five-positive construction.
