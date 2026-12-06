# Exact first 2-isogeny Selmer groups over H=Q(sqrt(-11))

This certificate proves everywhere local solubility (ELS), not global rational points.

Let \(s^2=-11\), \(\omega=(1+s)/2\), and
\[
C=11+37s=-26+74\omega,\quad
E_0:y^2=x^3+Cx,\quad E_1:y^2=x^3-4Cx.
\]
The two Kummer-cover families are
\[
\mathcal T_\delta(C):N^2=\delta U^4+(C/\delta)V^4,
\]
and the analogous family for \(-4C\).

## 1. Complete squareclass support: only 64 classes

The ring \(\mathcal O_H=\mathbf Z[\omega]\) is norm-Euclidean, with units \(\pm1\). One has the exact prime factorization
\[
C=2\,s\,\bar\omega\,\pi\,\rho,\qquad
\pi=1+\omega,\quad \rho=4+\omega,
\]
where the norms of these five prime generators are \(4,11,3,5,23\), respectively. The prime 2 is inert and 11 is ramified.

If \(v_{\mathfrak p}(C)=0\) and a candidate squareclass has odd valuation, represent it with \(v_{\mathfrak p}(\delta)=1\). The two terms of its quartic have valuations \(1+4v(U)\) and \(-1+4v(V)\). They cannot tie, and their minimum is odd. Hence their sum cannot be a square. The same argument applies to \(-4C\) away from its support.

Consequently every ELS squareclass is represented uniquely by
\[
\delta=\epsilon\,2^{e_2}s^{e_{11}}\bar\omega^{e_3}\pi^{e_5}\rho^{e_{23}},
\quad \epsilon=\pm1,\quad e_\bullet\in\{0,1\}.
\]
These are exactly 64 classes. No inactive conjugate prime has been omitted: at those primes the preceding valuation argument applies.

Write \(c_\delta=C/\delta\), which is integral for these chosen representatives.

## 2. Odd-prime tests are exact iff conditions

At each active odd prime, \(v(C)=1\). Exactly one of \(\delta,c_\delta\) is a unit, and the other has valuation one. Normalize \(U,V\) to be integral with at least one a unit. The variable multiplying the unit coefficient must itself be a unit; otherwise the other term has unique odd valuation one. Thus ELS is equivalent to the unit coefficient being a quadratic residue in the residue field.

The same statement holds for \(-4C\), replacing \(c_\delta\) by \(-4c_\delta\). All surviving roots have \(N\) a unit; the derivative \(2N\) is a unit, so Hensel proves actual local points.

The active primes are
\[
(p,\omega\bmod p)=(3,1),(5,4),(11,6),(23,19).
\]
At 11 this is reduction in the ramified local field, not an assertion that \(s\) lies in \(\mathbf Q_{11}\).

These four exact residue tests leave 8 classes on \(E_0\) and 8 on \(E_1\).

## 3. Complete dyadic tests, including all valuation tails

The dyadic field is unramified quadratic over \(\mathbf Q_2\), with ring \(\mathcal O_{H,2}\). A unit is a square iff its residue modulo \(8\mathcal O_{H,2}\) is a square. Sufficiency is strict Hensel: if \(n_0^2-u\) is divisible by 8 and \(n_0\) is a unit, then
\[
v_2(n_0^2-u)\ge3>2v_2(2n_0)=2.
\]
The exact unit-square residues in the \((1,\omega)\) basis are
\[
(1,0),(1,5),(5,0),(5,1),(6,3),(6,7).
\]

### E0

Here \(v_2(C)=1\). There is one unit coefficient \(u\) and one coefficient \(e\) of depth one. The variable multiplying \(u\) must be a unit: otherwise the other term has odd depth one. After dividing by its fourth power, ELS is equivalent to
\[
u+e t^4\ \text{square},\qquad t\in\mathcal O_{H,2}.
\]
Modulo 8, \(t^4\) depends only on \(t\bmod2\), since
\((r+2z)^4-r^4\in8\mathcal O_H\). The four possibilities are
\[
(0,0),(1,0),(1,5),(6,3).
\]
For each of the 8 odd-prime survivors, at least one produces a unit-square residue. This is both necessary and sufficient, and supplies a strict Hensel point.

### E1

Here the coefficient is \(-4C\), of depth three.

If \(e_2=0\), \(\delta\) is a unit and its companion coefficient has depth three. The \(\delta\)-variable must be a unit; the other term disappears modulo 8. ELS is therefore equivalent to \(\delta\) being a unit square modulo 8.

If \(e_2=1\), \(\delta\) has depth one and the companion coefficient has depth two. A unit \(U\) would give odd depth one, impossible. Thus \(U=2t,V=1,N=2n\) after scaling, and
\[
n^2=4\delta t^4-C/\delta.
\]
The first term has depth at least three. ELS is equivalent to \(-C/\delta\) being a unit square modulo 8.

Exactly 4 of the 8 odd-prime survivors pass. This covers all dyadic valuation configurations; it is not a bounded residue experiment being extrapolated to the tails.

## 4. The actual ELS groups

The exact survivors, in the \(1,\omega\) basis, are:

| Family | Representatives of ELS squareclasses |
|---|---|
| E0 | \(1,\ 7-4\omega,\ -14+6\omega,\ -26+74\omega,\ -1-\omega,\ -19+\omega,\ 2-4\omega,\ -34-20\omega\) |
| E1 | \(1,\ 5+\omega,\ -2-12\omega,\ 26-74\omega\) |

Thus the two isogeny Selmer groups have sizes exactly \(8\) and \(4\).

At a finite place outside \(2C\), both quartic coefficients are units and the smooth projective quartic is a genus-one curve with good reduction. Hasse's bound gives a residue-field point, and smooth Hensel lifting gives a local point. The complex place is automatic. This supplies all places, not just the listed bad primes.

These are Selmer/ELS sizes, **not** the sizes of the global Kummer images. They imply only the familiar rank upper bound 3 without an additional global descent or pairing certificate.

## 5. Explicit strict Hensel points for the two unresolved generators

Write
\[
T_1:\ N^2=(-2s)U^4+\frac{-37+s}{2}V^4,
\]
\[
T_3:\ N^2=\eta U^4+\epsilon V^4,\quad
\eta=(11+s)/2=5+\omega,\quad \epsilon=-32-24s=-8-48\omega.
\]

For odd primes the following entries are actual residue solutions with \(N\ne0\). The derivative \(2N\) is a unit, so the point lifts over the stated local field with \(U,V\) fixed.

| Place | T1: \((U,V,N)\) | T3: \((U,V,N)\) |
|---|---|---|
| \(3,\omega=0\) | \((1,1,1)\) | \((0,1,1)\) |
| \(3,\omega=1\) | \((1,0,1)\) | \((0,1,1)\) |
| \(5,\omega=2\) | \((1,0,2)\) | \((0,1,1)\) |
| \(5,\omega=4\) | \((1,0,1)\) | \((1,0,2)\) |
| \(11,\omega=6\) | \((0,1,3)\) | \((0,1,1)\) |
| \(23,\omega=5\) | \((0,1,3)\) | \((1,3,1)\) |
| \(23,\omega=19\) | \((1,0,8)\) | \((1,0,1)\) |

At 2 use:

* T1: \(U=0,V=1,N_0=\omega\). The residual is
  \(\omega^2-(\omega-19)=16\), of valuation 4, while
  \(v_2(2\omega)=1\). Thus \(4>2\) is strict Hensel.
* T3: \(U=1,V=0,N_0=\omega\). The residual is
  \(\omega^2-(\omega+5)=-8\), of valuation 3, while
  \(v_2(2\omega)=1\). Thus \(3>2\) is strict Hensel.

These are true local points in every relevant completion. No statement that T1 or T3 has a global H-rational point follows.

## Replay

    python3 -I -B selmer_els.py

The script enumerates all 64 classes, proves every accepted local test by the exact iff rules above, supplies Hensel roots, checks the two generator tables, and prints the 8/4 groups. It uses no prior root-level Selmer enumeration code.

