# Negative original Brun weights in every true critical window

This is a **negative control for an illegitimate positivity assumption**,
not a counterexample to the Boolean target.  The constructed integers are
actual positive Boolean witnesses.  Their original signed Brun weights are
strictly negative.

## Provenance

The frozen project defines the exact Brun polynomial and already supplies
fixed-`v=137` actual negative-weight examples in PR #2341, Section 6.2.
The same PR gives an every-window CRT construction for a different
convolution-power minorant obstruction.  The argument here combines those
inherited elementary mechanisms to prove the following **new quantifier
strengthening in this session**: negativity of the original `w_v` itself,
with the prescribed growing power cutoff, in every true original window.
No global literature novelty is claimed.

## 1. Exact statement

Let the original project weights be

\[
 y_p=\frac{p+1}{2p-1},\qquad
 w_v(N)=\sum_{d\mid N}\rho_v(d)y(d),
\]

with the unchanged integer coefficients `rho_v` and boxes

\[
 \mathcal P_j=(v^{2^{-j-1}},v^{2^{-j}}]\cap\{p:p\equiv1\pmod4\},
 \quad m_j=13+2j,
\]

\[
 U_j=\sum_{r=0}^{m_j-1}(-1)^r e_r,\quad V_j=e_{m_j},\quad
 L=\prod_j U_j-\sum_jV_j\prod_{i\ne j}U_i.
 \tag{1}
\]

At an integer N, each variable in these elementary symmetric polynomials
is the literal rational number `y_p 1_{p|N}`.  Thus `w_v(N)=L` exactly.

**Theorem.** For every fixed `C>0` and every fixed `0<beta<1/84`, there
is `X_0(C,beta)` such that for every real `X>=X_0`, every real
`Z in [X/3,X]`, and every `alpha in {73,181}`, setting

\[
 H=CX^{2/3},\qquad v=\lfloor X^\beta\rfloor,
\]

there are at least

\[
 \frac C{864}X^{1/6-14\beta}
\]

distinct integers `m` in the actual set

\[
 \{m\in\mathbb Z:Z<m\le Z+H,\ m\equiv\alpha\pmod{216}\}
\]

such that

\[
 b(m)b(m+24)=1,\qquad w_v(m(m+24))<0.\tag{2}
\]

In particular, `beta=1/128` gives exponent `11/192` in the witness count.
The threshold is existential; no practical numerical size is asserted.

## 2. A single explicit family carries both original phases

Use the integer polynomial

\[
 m(s)=2s^2+10s+73=(s-3)^2+(s+8)^2,
\]

\[
 m(s)+24=(s-4)^2+(s+9)^2.\tag{3}
\]

Every integer parameter gives an actual pair of sums of two squares.
Moreover

\[
 s\equiv0\pmod{108}\Longrightarrow m(s)\equiv73\pmod{216},
\]

\[
 s\equiv54\pmod{108}\Longrightarrow m(s)\equiv181\pmod{216}.
 \tag{4}
\]

The exact identity

\[
 (2s+5)^2=2m(s)-121\tag{5}
\]

shows that each split prime `p` has a root of `m(s)=0 mod p`: choose
`i_p^2=-1 mod p` and impose

\[
 s\equiv(11i_p-5)2^{-1}\pmod p.
\]

All split primes exceed 3 and none equals 11, so these congruences are
compatible with the phase condition modulo 108.

For sufficiently large v, the fixed-modulus prime number theorem ensures
at least 14 split primes in `(sqrt(v),v]`.  Choose any such distinct primes
`p_1,...,p_14`.  CRT gives one parameter class `s=a_alpha mod M`, where

\[
 M=108\prod_{i=1}^{14}p_i\le108v^{14}\le108X^{14\beta}.
 \tag{6}
\]

Every member of that class has the original phase and all 14 chosen top-box
events `p_i|m(s)`.

## 3. The same CRT class meets every real physical window

On the positive branch, the inverse image under (3) of the **actual** window
`(Z,Z+H]` is exactly

\[
 \left(\frac{-5+\sqrt{2Z-121}}2,
       \frac{-5+\sqrt{2Z+2H-121}}2\right].\tag{7}
\]

Its length is

\[
 \Delta_s=\frac H{\sqrt{2Z+2H-121}+\sqrt{2Z-121}}.
\]

For sufficiently large X, `H<=X`; hence, uniformly in every allowed Z,

\[
 \Delta_s\ge\frac H{4\sqrt X}=\frac C4X^{1/6}.
 \tag{8}
\]

A real left-open, right-closed interval of length `Delta_s` contains at
least `Delta_s/M-1` members of any specified residue class modulo the
actual integer M.  Equations (6)–(8) therefore give at least

\[
 \frac C{432}X^{1/6-14\beta}-1
       \ge\frac C{864}X^{1/6-14\beta}
\]

such parameters, once X is sufficiently large.  `m(s)` is strictly
increasing on this positive branch, so their m-values are distinct.  This
establishes the claimed all-window quantifiers without averaging starts,
without dropping endpoints, and without treating CRT residues as values
at unrelated heights.

For the concrete beta `1/128`, adjacent CRT m-values have spacing
`O(sqrt(X) v^14+v^28)=O(X^(39/64))=o(X^(2/3))`.  This is another way
to see the strict room in the interval-length argument, not an imported
spectral estimate.

## 4. Why the exact original signed polynomial is negative

Each nonzero variable satisfies `1/2<y_p<1`.  With exactly the 14 forced
top-box variables, the top odd truncation is

\[
 S_{13}=U_0-V_0=\sum_{r=0}^{13}(-1)^r e_r
        =\prod_{i=1}^{14}(1-y_{p_i})-\prod_{i=1}^{14}y_{p_i}<0.
 \tag{9}
\]

The strict inequality follows term by term from `1-y_p<y_p`.
For any additional top-box event with value y, elementary symmetric
polynomial recursion gives

\[
 S_{13}^{\rm new}=S_{13}^{\rm old}-yU_{12}^{\rm old}.
\]

The even Bonferroni polynomial satisfies
`U_{12}>=product(1-y_i)>0`; therefore extra events preserve strict
negativity.  The proof never excludes any other prime divisor of the
actual integer, nor any prime power.

In every other box, the same even Bonferroni inequality gives `U_j>0`,
and `V_j>=0`.  Factoring (1),

\[
 L=\left(\prod_j U_j\right)
       \left(1-\sum_j\frac{V_j}{U_j}\right).
\]

The top-box inequality `U_0-V_0<0` implies `V_0/U_0>1`; all the other
terms in the sum are nonnegative.  Hence `L<0`, proving (2).

All y denominators, all polynomial signs and all integer moduli are the
original ones.  No convolution power or modified Brun polynomial is used.

## 5. An exact finite control with the correct critical cutoff scaling

The companion script takes

\[
 X=6^{384},\quad H=6^{256},\quad C=1,\quad
 v=216=6^3=\lfloor X^{1/128}\rfloor.
\]

Thus `H^3=X^2` and `v^128=X` hold as integer identities.  It selects
14 actual split primes in the top box, uses CRT as above, and constructs
one witness for each original phase at each of the true starts
`X/3,2X/3,X`.  The complete original polynomial `L`, including every
additional event among all split primes `p<=216`, is evaluated with exact
fractions.  Each of the six values is strictly negative.  The replay output JSON
contains the full integers, both pairs of square coordinates, the original
weight's exact numerator and denominator, and the precise interval checks.

```
python3 verify_negative_brun_every_window.py
```

For the root thread's smaller spectral-interface exponent `beta=1/512`,
the same checker also accepts

```
python3 verify_negative_brun_every_window.py --beta-denominator 512
```

It then takes `X=6^1536,H=6^1024,v=216`, retaining the exact identities
`H^3=X^2` and `v^512=X`.  The expected output digests for both runs are in REPLAY_SHA256.txt.

The enormous X is intentional: this is a short exact arithmetic control
whose `v=X^(1/128)` and `H=X^(2/3)` are literally consistent.  The proof
of all-window existence is in Sections 2–4, not in this finite run.

Frozen source for inherited rho/box definitions and prior examples:
[#2341 at the pinned commit](https://github.com/Samsen879/a303656/blob/02375213fdf29c98b6a377e68ec123abc017d367/analysis/r5-p4-actual-brun-critical-window-obstruction/P4_round5_report.md), Sections 1, 5 and 6.2.
