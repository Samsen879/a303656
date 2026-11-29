# Sharp mixed-parity expansion for the actual 3/5 shift box

## The theorem and its exact quantifiers

Let

\[
\mathcal B=\{a^2+b^2:a,b\in\mathbb Z_{\ge0}\},
\qquad S=\{3^c+5^d:0\le c,d\le2\}
=\{2,4,6,8,10,14,26,28,34\}.
\]

For every **finite** set `A subset B`, including the possibility of the source zero, let `A_e` and `A_o` be its even and odd parts. The verified finite integer certificates prove

\[
\boxed{
|A+S|\ge
\left\lceil\frac{68|A_e|}{27}\right\rceil+
\left\lceil\frac{83|A_o|}{27}\right\rceil.
}
\tag{1}

The even coefficient 68/27 and odd coefficient 83/27 are separately optimal. Both upper obstructions consist entirely of actual integer norms. The theorem concerns the fixed complete nine-label box and all finite source subsets, not a growing exponent box or a statement that every target is represented.

## Exact local source sets used by the certificates

For a modulus m, let

\[
\mathcal N_m=\{a^2+b^2\pmod m:a,b\in\mathbb Z\}.
\]

These finite sets can be constructed by enumerating squares modulo m. Their relevant sizes are

```text
|N_64|=33, |N_9|=7, |N_49|=43, |N_121|=111.
```

The first certificate uses

\[
Q_e=64\cdot9\cdot49=28224,
\quad\Omega_e=\{r:r\bmod64\in\mathcal N_{64},
 r\bmod9\in\mathcal N_9,
 r\bmod49\in\mathcal N_{49}\}.
\]

It has `33*7*43=9933` source residues. The certificate itself covers both parities; its restriction to even true sources will be used in (1).

The odd certificate uses

\[
Q_o=4\cdot9\cdot49\cdot121=213444,
\]

\[
\Omega_o=\{r:r\equiv1\pmod4,
 r\bmod9\in\mathcal N_9,
 r\bmod49\in\mathcal N_{49},
 r\bmod121\in\mathcal N_{121}\}.
\]

It has `7*43*111=33411` source residues. Every odd true norm is 1 modulo 4.

Only the necessary implication is used: an actual norm source belongs to the applicable local source set. No locally admissible integer is declared an actual norm.

## Integer certificate specification

There are nonnegative integer arrays `F_e(r,s)` and `F_o(r,s)`, indexed by their allowed residues and by all nine actual shifts. Extend each array by zero on disallowed source residues. The finite checks are

\[
\sum_{s\in S}F_e(r,s)=68\quad(r\in\Omega_e),
\qquad
\sum_{s\in S}F_e(t-s\bmod Q_e,s)\le27
\quad(t\bmod Q_e),
\tag{2}
\]

\[
\sum_{s\in S}F_o(r,s)=83\quad(r\in\Omega_o),
\qquad
\sum_{s\in S}F_o(t-s\bmod Q_o,s)\le27
\quad(t\bmod Q_o).
\tag{3}
\]

All entries lie between 0 and 27. The total outgoing integer masses are respectively

```text
68*9933 = 675444,
83*33411 = 2773113.
```

The computational proof consists solely of verifying the local residue sets and these row/column constraints. An optimizer's status or floating-point output is not sufficient; the supplied reconstruction/verification code checks the exact integer arrays. The mathematical deduction below is independent of which feasible arrays the generator returns, so regenerating a different valid certificate after a runtime reset does not change the theorem.

## Passing from residue arrays to actual integer targets

For each actual even source `a in A_e`, send `F_e(a mod Q_e,s)` units to the actual target `a+s`. Each such source sends 68 units. At a fixed actual even target n, the incoming mass is bounded by the full residue-column sum in (2), hence by 27. All its destinations lie in `A_e+S`. Thus

\[
68|A_e|\le27|A_e+S|.
\]

The same reasoning using (3) gives

\[
83|A_o|\le27|A_o+S|.
\]

Two sources may have the same residue without causing a problem. For a fixed actual target n and a fixed shift s, there is only one possible actual source `a=n-s`; the capacity inequality is applied at each actual target separately.

All shifts are even. Therefore `A_e+S` and `A_o+S` have different parities and are disjoint. Apply integrality to each cardinality and add the two inequalities to obtain (1). There is no need to replace the two small certificates by one certificate at their least common multiple.

## Actual even equality witness

Take

```text
B0={0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29,32,34,
    36,37,40,41,45,49,50,52,53},
A_e0=2 B0.
```

Every member of B0 is an actual sum of two squares. Multiplying by 2 preserves this property by

\[
2(a^2+b^2)=(a+b)^2+(a-b)^2.
\]

Explicitly,

```text
A_e0={0,2,4,8,10,16,18,20,26,32,34,36,40,50,52,58,
      64,68,72,74,80,82,90,98,100,104,106}.
```

It has 27 members, and direct addition of the full shift set gives

\[
A_{e0}+S=\{2,4,6,\ldots,140\}\setminus\{122,136\},
\]

of size 68. This proves that the even coefficient cannot be increased.

## Actual odd equality witness

Take

```text
A_o0={1,5,9,13,17,25,29,37,41,45,49,53,61,65,73,81,
      85,89,97,101,109,113,117,121,125,137,145}.
```

All 27 members are actual odd norms. Suitable coordinate pairs in the displayed order are

```text
(0,1),(1,2),(0,3),(2,3),(1,4),(0,5),(2,5),(1,6),(4,5),
(3,6),(0,7),(2,7),(5,6),(1,8),(3,8),(0,9),(2,9),(5,8),
(4,9),(1,10),(3,10),(7,8),(6,9),(0,11),(2,11),(4,11),(1,12).
```

The nine-shift image is exactly

\[
A_{o0}+S=\{3,5,7,\ldots,179\}
\setminus\{157,161,167,169,175,177\},
\]

of size 83. Hence the odd coefficient cannot be increased.

Combining the two equality sets gives 54 true sources with equal parity counts and 151 outputs. Thus 151/54 is also the sharp coefficient for the subclass of finite source sets having equal even and odd cardinalities.

These witnesses constrain any all-source transport scheme with a uniform minimum outgoing amount and capacity one at each actual target. They do not prove optimality of a different theorem about complete ordinary interval sections or asymptotic target counts.

## Deterministic native-interval consequence

For integers x and H with `H>=32`, let

\[
J=\{m:x-2<m\le x+H-34\}.
\]

Let `B_e(J)` and `B_o(J)` count actual even and odd norms in J. Every source in J sends all nine outputs into `(x,x+H]`. Applying (1) to `A=B intersect J` gives

\[
\boxed{
U_S(x,H)\ge
\left\lceil\frac{68B_e(J)}{27}\right\rceil+
\left\lceil\frac{83B_o(J)}{27}\right\rceil.
}
\tag{4}

The exact number of fixed-box exceptions in that target interval is consequently at most H minus the right side. No boundary error appears because J is the common preimage of the full shift menu.

Formula (4) does not assert that J contains any norm. It supplies no uniform positive proportion or prescribed-target representation by itself. The global fixed finite shift box can still have many exceptions.

## What is proved and what remains separate

Proved by the finite integer certificates and the mass argument:

1. The all-finite-true-source mixed expansion inequality (1).
2. Separate sharpness of 68/27 and 83/27 by the two actual 27-source witnesses.
3. The uniform native-interval exception bound (4).

Separate finite or conjectural questions:

- Optimal ratios when the source set must be the entire norm set inside an ordinary interval.
- A possible uniform direct inequality `U>=3B_inner` after legitimate boundary sources are counted.
- Any assertion about growing exponent boxes, almost-all target representation, or every prescribed target.

The accompanying `finite_native_report.md` keeps those domains distinct and records only their verified finite ranges.
