# Exact minimum additive period of the full native Gaussian profile

This theorem applies to every positive integer V, including the project's
complete Q and literal Q_I. It concerns the eventual profile H_V, not the
finite-prefix profile J_V or the original integer representation count Y_X.
The origin-sensitive finite-prefix remainder must still be paid separately.

## 1. Definitions

For b=3,5 put e_b=v_b(V), n_b=V/b^e_b, and let P_{b,V} be the uniform law
of the eventual native orbit b^(e_b+j) modulo V, with
0<=j<ord_{n_b}(b). Set ord_1(b)=1. Define

\[
\nu_V(t)=V^{-1}\#\{(x,y)\bmod V:x^2+y^2=t\},\qquad
H_V=P_{3,V}*P_{5,V}*\nu_V.
\]

Write a_p=v_p(V). Every maximum over an empty set below is 0.

For an odd prime p|V and b in {3,5} with p!=b, define the actual local depth
and actual cofactor-clock maximum

\[
w_{b,p}=v_p\bigl(b^{\operatorname{ord}_p b}-1\bigr),\qquad
M_{b,p}(V)=\max_{\substack{q\mid V\text{ prime}\\q\ne p,b}}
                    v_p(\operatorname{ord}_q b).
\tag{1}
\]

The p=3 constraint for b=3 is omitted; the p=5 constraint for b=5 is omitted.
Define

\[
c_p=\min\left(\{a_p\}\cup
 \{w_{b,p}+M_{b,p}(V):b\in\{3,5\},\ b\ne p\}\right)
\quad(p\text{ odd}).
\tag{2}
\]

For these primes when present, the unambiguous special cases are

\[
c_3=\min\{a_3,1+M_{5,3}(V)\},\qquad
c_5=\min\{a_5,1+M_{3,5}(V)\}.
\tag{3}
\]

For the binary part, put A=v_2(V), and

\[
K_b(V)=\max_{\substack{q\mid V\text{ odd prime}\\q\ne b}}
                  v_2(\operatorname{ord}_q b),
\qquad b=3,5.
\]
\[
u=\min\{A,\ 2+\max(1,K_3),\ 2+K_5\},
\qquad
c_2=\begin{cases}
0,&u\le1,\\
0,&u=2\text{ and }K_3=0,\\
u,&\text{otherwise}.
\end{cases}
\tag{4}
\]

If 2 does not divide V, (4) gives c_2=0. Finally put

\[
T(V)=2^{c_2}\prod_{\substack{p\mid V\\p\text{ odd}}}p^{c_p}.
\tag{5}
\]

The depths w in (1) are the real Wieferich depths. Replacing all of them by
1 is not permitted. The maximum M uses actual orders at q, not q-1 unless
one is intentionally replacing this exact formula by an upper bound.

## 2. The exact theorem

**Theorem.** For every positive integer V,

\[
\boxed{H_V(t)=H_{T(V)}(t\bmod T(V)),\qquad
\text{the minimum positive integer additive period of }H_V\text{ is }T(V).}
\tag{6}
\]

More strongly, every primitive additive Fourier coefficient at conductor
T(V) is nonzero. The construction therefore does not merely combine
unrelated periods through an LCM: its top surviving conductor is itself
active. If T(V)=1 this means H_V is the constant density 1.

## 3. Exact orbit-spectrum lemma

For any multiplicative subgroup H of G=(Z/nZ)^*, define
K_p=ker(G -> (Z/(n/p)Z)^*) for p^2|n. This group has order p. Then

\[
\sum_{h\in H}\zeta_n^h=0
\iff \exists p^2\mid n:\ K_p\subseteq H.
\tag{7}
\]

For H=<b> this is equivalently

\[
\operatorname{ord}_n b=p\operatorname{ord}_{n/p}b
\quad\text{for some }p^2\mid n.
\tag{8}
\]

Here is a short self-contained argument for the needed equivalence. A K_p
coset is a complete top-digit additive fiber, so inclusion implies a zero
primitive root sum. Conversely take multiplicative characters of G/H.
If K_p is not contained in H, its image in G/H has order p. These images
lie in distinct primary components, hence a character can be chosen that
is nontrivial on every one. The local Gauss-squared calculation is

\[
|\tau_{p^a}(\chi)|^2=
\sum_{t\in(\mathbb Z/p^a)^*}\chi(t)c_{p^a}(t-1).
\]

For a>=2 it is p^a when chi is nontrivial on K_p and 0 otherwise; for a=1
it is 1 for the principal character and p otherwise. CRT therefore makes
the chosen Gauss coefficient nonzero. The multiplicative Fourier transform
of eta(a)=sum_{h in H}zeta_n^(ah) at this character is |H| times that nonzero
Gauss coefficient. If eta(1) were zero then all its Galois conjugates eta(a)
would be zero, a contradiction. The cyclic order ratio in (8) is exactly
|H intersect K_p|. This proof includes p=2,a=2.

For the original nonunit axis use n=d/b^v_b(d). Indeed the eventual prefix
starts at e=v_b(d), so e(-h b^(e+j)/d)=e(-h b^j/n) exactly. Nonunit removal
is valid only for this eventual-orbit lemma, not for the actual u=0 prefix.

## 4. Odd-prime caps and the cofactor powers

For odd p!=b, put r=ord_p b and w=v_p(b^r-1). Binomial lifting gives

\[
\operatorname{ord}_{p^j}b=r p^{\max(0,j-w)}.
\tag{9}
\]

If the cofactor unit order is k, lowering p^j to p^(j-1) lowers the whole
LCM order by a factor p exactly when

\[
j>w+v_p(k).
\tag{10}
\]

Thus (7)–(8) forbid precisely the depths exceeding this threshold.

There is no missing contribution from powers of the other primes. For
q!=p,b, the kernel of units modulo q^t -> units modulo q is a q-group.
Consequently ord_{q^t}b/ord_q b is a power of q (the same statement applies
at q=2 with a 2-group). It changes no p-adic valuation. Hence

\[
v_p\!\left(\operatorname{ord}_{m/b^{v_b(m)}}b\right)
=\max_{\substack{q\mid m\text{ prime}\\q\ne b}}
                   v_p(\operatorname{ord}_q b),\qquad p\nmid m.
\tag{11}
\]

Equation (11) is a statement about the LCM order of one shared exponent;
it does not declare prime coordinates independent. It proves both the
necessity of (2) and the fact that the full prime-support maximum supplies
all permissible odd-prime depths. When p=b this axis has no unit p-clock
at all, which is why that cap is omitted in (2)–(3).

## 5. Binary caps and both small-layer exceptions

For a candidate conductor with binary depth t and odd cofactor-clock
valuations K3,K5, the exact local possibilities for a nonzero Gaussian
profile coefficient are:

| t | Condition for both native factors and the Gaussian factor to be nonzero |
|---:|---|
| 0 | Always |
| 1 | Never: the Gaussian coefficient is zero |
| 2 | K3>=1 |
| 3 | K5>=1 |
| t>=4 | K3>=t-2 and K5>=t-2 |

Indeed ord_2(3)=1, ord_4(3)=ord_8(3)=2, and ord_(2^t)(3)=2^(t-2) for
t>=3. For base 5, ord_2(5)=ord_4(5)=1 and ord_(2^t)(5)=2^(t-2) for t>=2.
Apply (8) to the top binary layer. The Gaussian coefficient has squared
weight 0 when t=1 and 4/d^2 when t>=2. Formula (4) is exactly the largest
t<=A allowed by this table. In particular the t=2,b=3 cancellation and
the t=3,b=3 order plateau must not be conflated.

## 6. Proof that the cap product is active and minimal

If a conductor d|V has a nonzero coefficient of H_V, then neither native
orbit vanishes and its Gaussian coefficient is nonzero. Its cofactor-clock
maxima are no larger than those of V. Equations (10) and the binary table
therefore imply d|T(V). Thus the Fourier support gives T(V) as a period.

Conversely, every odd prime of V still divides T(V): all odd caps in (2)
are at least 1. For an odd p, lowering any other prime-power depth changes
the cofactor order only by powers of that other prime, hence leaves its
p-adic clock unchanged. Dropping the entire binary part also changes no
odd-primary clock. The cofactor p-clock maxima at T(V) are therefore the
same as those used in (2). For p=2 the odd prime support is unchanged and
odd-primary lifting does not change the binary clock, so K3,K5 also remain
the same. Every cap of T(V) consequently passes the exact local nonvanishing
test. Its binary exponent is 0 or >=2, so its Gaussian coefficient is nonzero.

Both primitive orbit coefficients at conductor T(V) are nonzero by (7),
and so is their product with the Gaussian coefficient. By Galois conjugacy
this is true for every primitive character at T(V). Any additive period
must therefore be divisible by T(V), proving minimality. Finally exact
conditional projection of the same orbit laws and Gaussian kernel onto
T(V) gives the identity with H_{T(V)} in (6).

For a local witness to an odd cap, one can select at most two actual
cofactor primes q3,q5 attaining the relevant maxima in (1), and use them
only to the first power. A positive p-clock requires p|q-1, hence q>p;
these first-power factors cannot introduce a new top-power obstruction.
This gives another proof that each individual odd cap is attainable.

## 7. Literal project consequences and controls

For Q_I=8*27*product_{p in I}p with all p>=7 inert, every odd prime other
than 3 has depth 1 and is retained. The fixed prime 19 belongs to I and
ord_19(5)=9, so c_3=3. The binary cofactor includes 3 for base 5, giving
K5>=1, while all inert local binary orders are at most 2. The table gives
c_2=3. Therefore T(Q_I)=Q_I, proving that the actual complete inert profile
has no proper period reduction, even after adding more inert targets.

Independent native controls are:

| V | Minimum period T(V) | Relevant primitive Gaussian energy |
|---:|---:|---:|
| 28 | 28 | E_28(H)=1/3024 |
| 56 | 56 | E_56(H)=1/1512 |
| 112 | 56 | E_112(H)=0 |
| 216 | 24 | E_24(H)=1/48 and E_216(H)=0 |

In particular H_56 does not have period 28: the real cofactor 7 supplies
the binary clocks that make conductor 56 active. Treating it as a pure
binary tower would give the wrong answer.

The attached verifier compares (2)–(5) with an independent native
orbit-pair collision/Möbius reconstruction of every Gaussian conductor
energy for all V<=500. It also checks the above exact controls. This finite
test supports the implementation; Sections 3–6 prove the full quantifier.

## 8. Scope for the original integer window

The formula is exact for H_V and includes all mixed prime powers, actual
Wieferich depths, and actual shared cofactor clocks. It does not assert
that the finite J_V has the same smaller period; the explicit positive
double-block controls show that it can fail. It does not replace the
original Q in the AP/lattice bridge or in the adaptive weighted raw square.
Using a reduced H-period inside that bridge requires retaining the full
J-H spectrum and the original integer denominator and physical endpoints.

For an implicit astronomical Q, the formula is not a claim that all its
prime-support clock maxima have already been computed. An exact numerical
T(Q) still needs certified maxima over that full support. The conclusion
T(Q_I)=Q_I is already unconditional for the literal project modulus because
the original prime 19 and its original binary/ternary depths suffice.
