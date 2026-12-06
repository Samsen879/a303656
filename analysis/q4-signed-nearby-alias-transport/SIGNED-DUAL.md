# Q4 d=65. Exact signed dual subtraction and a surviving off-diagonal

## Result and scope

There is an exact signed subtraction on the native Fourier lattice. The zero dual-frequency class vanishes on the specified long pairs. Terms depending on only one private modulus, even together with the fixed shared modulus, sum to zero against the entire original nonzero h' weight. The remaining signed kernel has growing rank across the actual localized t intervals. Its dual packets survive the actual h' sum and both vertical endpoint phases on the controlled native slice, for real starts outside a discrete set. This is a statement about separate signed packets. It gives no lower bound for their aggregate and pays no general off-diagonal remainder.

Use the two physical phases, the original q_j≤u, the 53/77 twist and hard difference edges, and the original nonzero h' gates. Use the dual-near centred tag with rounded-affine fixed leg cuts from NATURAL-TAG.md. Keep both literal physical endpoints. At fixed physical row let r=r_*+d_r z denote an actual allowed CRT progression inside the (2,1) or (3,2) 59-adic layer, with the original M gate included among the fixed congruences. The variable z in the finite lattice is auxiliary time, not physical height. Set T≍X^(4/5), N=sqrt X, P=X^(3/16)sqrt T and A=P/N. The hard r interval and t neighborhoods are the original ones. The latter can be chosen uniformly over the retained h' at fixed x,k, since the central tag removes the common angular carrier and no h' appears in the two carrier centres. In the nonvanishing-in-start result take an open physical start interval on which the finite angular choices, x sets, rounded-affine rectangles, hard difference edges and h' selection are fixed. Strictly retained native angular gates have such intervals. All Z dependence in the specified slice is the exact physical endpoint factor. A changing mask or a further Z-dependent prefactor is outside this last assertion. The exact signed subtraction itself needs no start interval or ray assumption.

Take n_i=|y_i| from the true translations y_i=x_i−Mk_i. The coprime case has (n_+,n_-)=1. The unequal shared case has
\[
 n_+=p^a q_+,\qquad n_-=p^b q_-,\qquad a>b\ge1,\quad
 (p,q_+q_-)=(q_+,q_-)=1,
\]
with p^a fixed, private factors q_i≍P, and unit time slopes at the private factors and at p on the high side. In the coprime case use shared factor p^a=1 and q_i=n_i. In either case use the original available time lattice S=lcm(n_+,n_-)=p^a q_+q_-, without dropping any shared power. The low slope at p is allowed to be nonunit. These conditions include the fixed shared (2,1) native controls. Each private factor is odd and prime to M. The number of allowed time classes in the full period is not used to replace the actual hard interval.

## The signed transform and exact deleted terms

Put Q_i(z)=m_i+V_i(r_*+d_r z), with its true sign, and define on the original common-unit domain G
\[
 F(z)=\sum_{i=\pm}\sigma_i\,4\,\frac{S}{n_i}\,
                  \overline{M Q_i(z)}\pmod S,\qquad
 \sigma_+=\operatorname{sgn}(y_+),\quad
 \sigma_-=-\operatorname{sgn}(y_-).
\]
An inverse in this formula is taken modulo n_i before lifting. The signed time factor is 1_G(z)e_S(h'F(z)) exactly. For all true completed t, write
\[
 C_h(t)=\sum_{z\bmod S}1_G(z)e_S(tz+h'F(z)),\qquad
 D_t(v)=\sum_{\substack{z\bmod S\\z\in G,\ F(z)=v}}e_S(tz).
\]
The completed h-transform, divided by S, is precisely D_t. In particular the finite signed sum over the actual nonzero h' and t in either neighborhood is
\[
 \sum_{t\in{\cal B}}\sum_{h'\ {\rm retained}}\widehat g_h(t)C_h(t)
 =\sum_{t\in{\cal B}}\sum_{v\bmod S}D_t(v)\,W_t(v),
 \qquad
 W_t(v)=\sum_{h'\ {\rm retained}}\widehat g_h(t)e_S(h'v).
\]
The original h' support is used directly and is not extended in this formula. The weight g_h is the exact one from NATURAL-TAG.md including its real hard ends, actual θ integral, both physical endpoint phases, and signed hard arc at 53/77. This identity applies to that exact weight, even if h' enters it discontinuously.

On each private q_i the map is a single inverse of an affine unit-slope function times a unit. In particular F(z) is a unit modulo each q_i on G. The column v=0 is zero; the same holds whenever v is a nonunit on a private factor. On a shared p^a the local map is of the form
\[
 A_+/Q_+(z)+p^{a-b}A_-/Q_-(z)\pmod{p^a}.
\]
Modulo p the high term fixes at most one z for each v, and its derivative is a unit there. The lower-unit test depends only on z mod p. Each retained root lifts uniquely, since at every step the derivative of the high term is still a unit modulo p while the lower term has an explicit p factor. This proves that F is injective on G on the entire stated lattice, with full CRT phases. Thus D_t(v)=e_S(t z(v)) on the image, and zero otherwise.

There is a second exact subtraction independent of this injectivity. For D|S, average W_t along the fibers of v mod D. The inner Fourier character survives only when S/D divides h'. If S/D exceeds the original nonzero h' bound, the average vanishes identically. Therefore every summand depending on v only modulo D pairs to zero with W_t, uniformly for each true t and its exact endpoints. This applies to both D=p^a q_+ and D=p^a q_-, because the omitted private modulus is ≍P≫K. It also removes their overlap and the constants. One may subtract both conditional expectations of D_t and add their overlap, exactly, before summing. The remaining joint component needs both private variables. This is a signed subtraction even for a rounded mask or any admissible h' subset. In particular it is not a replacement of the original h' sum by a complete average.

The subtraction has an explicit Ramanujan form. Write by CRT \(D_t(v)=D_{0,t}(v_0)D_{+,t}(v_+)D_{-,t}(v_-)\), with the shared part omitted in the coprime case. For \(i=\pm\), put \(d_i=d_rV_i\) and \(\lambda_i=\overline{S/q_i}\pmod{q_i}\). The exact private average is
\[
 R_i(t)=\frac{e_{q_i}(-\lambda_i t\,\overline{d_i}\,Q_i(0))}{q_i}\,
            c_{q_i}(\lambda_i t\,\overline{d_i}).
\]
Indeed, the private inverse map ranges over precisely those \(z_i\) with \(Q_i(z_i)\) a unit. The shift and rescaling give the displayed Ramanujan sum. Inclusion–exclusion of the two deleted averages leaves exactly
\[
 D_{0,t}(v_0)\,(D_{+,t}(v_+)-R_+(t))\,(D_{-,t}(v_-)-R_-(t)).
\]
For unit t on both private factors, \(|R_i(t)|\le 1/q_i\), since \(c_{q_i}\) at units is the Möbius value. The original off-diagonal entries on the admissible image therefore remain nonzero after subtraction at such t. In particular, for private prime squares and unit t the two averages vanish exactly.


## Nonzero signed kernel on the localized grid

On any m consecutive modes t in a genuine neighborhood, and any m distinct v in F(G), the matrix D_t(v) has determinant
\[
 \prod_j e_S(t_0 z(v_j))\prod_{i<j}\big(e_S(z(v_j))-e_S(z(v_i))\big)\ne0 .
\]
This is an exact signed statement, including the two CRT moduli and the shared term. In particular adjacent t and distinct admitted dual modes give a nonzero 2×2 minor. For fixed shared powers and private q_i≍P, the natural neighborhood contains ≍S A/T≍X^(37/80) consecutive modes. The image F(G) on the coprime prime or fixed shared and private prime-power controls has positive density. The joint component still has rank ≫X^(37/80) after the two private conditional averages are removed. Fix one admitted shared v-class and take mixed column differences over a private rectangle. These differences annihilate both one-private projections and their overlap. On the private plus side choose two allowable time residues with difference 1. Such residues exist by CRT, since each odd prime excludes at most two starting classes for two adjacent units. Restrict to a consecutive subinterval of m≍S A/T modes not containing a multiple of q_+. This is possible since the full interval length is o(q_+). The plus-side difference of exponentials is then a nonzero row multiplier. On the private minus side fix a reference time residue and vary over m other allowable time residues. This is possible since φ(q_-)≳P^(1−o(1))≫m. The mixed columns are exactly the minus Fourier columns minus their reference column, multiplied rowwise by the nonzero plus difference and by the shared CRT phase. The unsubtracted m-by-m matrix of minus columns is Vandermonde. Subtracting one reference column from every column loses at most one in rank. This proves the rank bound for the exact joint component on a real localized neighborhood. It does not claim a rank bound after contraction against a particular physical W_t.

## Survival after the literal endpoints and exact h' sum

For a signed packet assertion take the nondegenerate balanced slice of NATURAL-TAG.md with |k_- / V_-| / |k_+ / V_+| close to 2. Take private primes, or the exact large even private powers in a fixed M-class with each prime sufficiently large, and optional fixed shared powers as above. Require a fixed retained h_0' with nonzero cutoff. Strip only the scalar physical vertical factor from g_h, calling the resulting exact weight a_h(z). Define
\[
 b_h(z)=\sum_{t\in{\cal B}}\widehat a_h(t)e_S(tz).
\]
This is the actual localized projection. The remaining affine and rounded masks are unchanged, independent of Z on the specified open interval.

For this slice b_(h_0) is nonzero on ≫T genuinely admitted time rows in the original hard r block. Here one uses the off-neighborhood first-derivative calculation, not a bound for the arithmetic second moment. Outside the two arcs each affine corner contribution is bounded by O(1/(S dist(t/S,carrier))) once the distance exceeds C A/T. Squaring this envelope and summing by distance yields ∑_(t outside) |hat a_(h_0)(t)|²≪T/(S A). The rounded-end errors change the corresponding time-space norm by O(T(P/U+1/W)²); this follows directly from their original pointwise bound and orthogonality. Thus ∑_z|b_(h_0)(z)−a_(h_0)(z)|²=o(T). The four distinct reciprocal phases and the two separated arc carriers give ∑_z |a_(h_0)(z)|²≍T on the literal block by the diagonal and cross-term calculation in NATURAL-TAG.md. Its supremum is O(1). The shifted unit tests exclude at most O(T∑_{p|n_+n_-}1/p + ω(n_+n_-)) rows. For the growing private primes and sufficiently large fixed shared prime this loses an arbitrarily small proportion of the diagonal mass; the same applies to finitely many sufficiently large fixed private primes in the finite controls. Consequently a positive proportion of the genuine rows have |a_(h_0)| bounded below, and on a positive proportion of those |b_(h_0)| is bounded below as well. The same holds in each separate neighborhood: split a_h into its two signed edge terms. Each term has squared norm ≍T from its four distinct corners. Projecting it off its own neighborhood has squared norm O(T/A)+o(T), as above. Projecting the other edge into this neighborhood has the same error since the two neighborhoods are disjoint. This argument is solely a support check for the localized endpoint weights and gives no arithmetic Cauchy payment.

For each such allowed z, put v=F(z). All these v are distinct and off zero. Its exact signed contribution after summing both neighborhoods and the actual h' is
\[
 {\cal P}_{v}(Z)=\sum_{h'\ {\rm retained}}
 b_h(z)e_S(h'v)\,|\chi_h|^2
 \left(\int_{U_Z}^{U_{Z+H}} e(h'w/L)\,dw\right)^2 .
\]
Here U_Y=2sqrt((Y-M(q_j))/q_j), and the square is the original opposite-branch cross product on a same-q row. The expression retains both endpoints exactly. Equivalently the numerator is
\(2e(h'(U_Z+U_{Z+H})/L)-e(2h'U_Z/L)-e(2h'U_{Z+H}/L)\)
divided by \((2\pi h'/L)^2\). In particular the three literal phases have their original signs. The e_S(h'v) factor and b_h are the actual signed ones, with 53/77 already in b_h.

The endpoint functions for distinct nonzero integers h' are linearly independent as real-analytic functions of Z on every open interval above the lower radical threshold. To prove it, set w_0=sqrt(Z−M(q_j)) and use real analyticity. As w_0→∞ the corresponding endpoint function is
\[
 (H^2/q_j) w_0^{-2}
      e(4h'w_0/(L\sqrt{q_j}))\,(1+O_{h'}(w_0^{-1})).
\]
A finite linear combination that vanishes on any open physical interval would therefore give a finite exponential polynomial with distinct real frequencies tending to zero. Cesàro orthogonality forces all its coefficients to vanish. This continuation is a proof of independence of the literal functions on the physical interval; no continuation of the hard geometric mask is made. For each displayed packet the coefficient at h_0' is nonzero, so its exact signed sum is not identically zero. Finitely many such packets at fixed X are simultaneously nonzero off a discrete exceptional set in the allowed open interval. This proves genuinely signed survival with the full h' sum on ≫T distinct off-diagonal modes, in either neighborhood. It makes no uniform assertion on packet magnitudes and no conclusion for their signed sum.

For private primes the same aggregate packet survives **after** both Ramanujan subtractions. On their admitted image, the change in its h_0 coefficient from unit t is \(O(\sqrt A\,(1/q_++1/q_-))\), using the endpoint Fourier \(\ell^1\) estimate. Each neighborhood has length \(o(q_i)\), so it contains at most one mode divisible by \(q_i\). Those modes cost \(O(T/(S\sqrt A))\) by the endpoint Fourier supremum established independently by the second-derivative estimate. Both errors are o(1), while the selected coefficient was bounded below. This use of the endpoint supremum is just a finite leakage check for exceptional t, with no supremum bound on completed arithmetic coefficients. The same proof works for the even private powers of the previous localized-trace replay when each private factor is squareful with fixed prime divisors and \(q_i/\operatorname{rad}(q_i)\gg |\mathcal B|\). More generally at an individual unit t, the Ramanujan bound above suffices for any private factors. In particular, any true t in the nondegenerate stationary interval of LOCAL-TRACE.md at which the endpoint coefficient for h_0' is nonzero, and any admitted v, yields a nontrivial signed h' packet even after both exact subtractions when t is a private unit. The two modes and admitted columns in each carrier neighborhood in the replay check these arithmetic conditions.

With the normalization of NATURAL-TAG.md, a sufficient remaining fixed-row estimate for this localized balanced part is
\[
 \left|\sum_{x,k}\sum_{t\in{\cal B}_{x,k}}\sum_{v\bmod S(x,k)}
       D^{\rm joint}_{x,k,t}(v) W_{x,k,t}(v)\right|
   \ll_\epsilon K\,\omega_j^2 P^2 T\sqrt X\,X^\epsilon.
\]
All quantities in this signed estimate retain their exact cut values. The zero diagonal, the one-private conditional averages and the nonvanishing result provide no payment for this remaining aggregate. The projection deductions and literal physical atoms remain separate.

## Replay

Run python3 -IB check_signed_dual.py. The pinned endpoint checker verifies both native phases, the (2,1) and (3,2) 59-adic layers, the rounded-affine central tag, hard q prefixes and both endpoints. The new part checks exact full-lattice injectivity on two actual hard rows, the private and full shared CRT inverse, a nonzero two-sided mixed column and signed minor in each stationary neighborhood, and an explicit vetoed dual class. It also verifies the endpoint factors are nonzero on two distinct original h' in one genuine CRT class while the angular gates and both physical endpoints persist. The real-analytic argument above supplies the finite full-h packet survival; the replay certifies its exact arithmetic inputs rather than evaluating the huge localized DFT.
