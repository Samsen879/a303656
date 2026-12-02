# H91 fixed-certificate transfer and exact origin-sensitive lcm obstruction

### Division-free transfer

Write \(P_m=D_{c_m}(T)-T_g\), \(J_m=(D_m(T)-2,P_m)\), and \(D_m(T)-2=(T-2)L_m(T)^2\). If \(m=2s+1\), then
\[
D_{u+m}-D_u=L_m(D_{u+s+1}-D_{u+s}).
\]
Iterating by binary powers of an affine recurrence gives \(D_{c_B}-D_{c_m}=L_m Q\) with a division-free circuit for \(Q\). Thus any fixed certificate \(C_m=A(D_m-2)+VP_m\) transfers exactly to
\[
C_m=\bigl(A(T-2)L_m-VQ\bigr)L_m+VP_B.
\]
The complementary factor \(L_{B/m}(D_m(T))\) is also division-free. It still needs a certificate for its remaining order support. The shift generally has a simple zero at primitive \(m\)-th traces, so direct polynomial transfer modulo the squared factor \(D_m-2\) fails.

For the literal full \(B\), the verified short lattice relation with 402- and 396-bit endpoints gives
\[
U=D_a(T)-T_b=L_BQ+P_BV.
\]
Squaring and taking the norm produces a division-free certificate for the **nonzero scalar** \(50000\,\mathrm N(U)^2\in J_B\). Its expanded bit length is bounded by \(2^{407}\). The scalar was never expanded. The remaining exact computation is the gcd of that scalar with the six minors of \([f_B,Tf_B,P_B,TP_B]\). A verified gcd of \(10000\) would give the full unit certificate.

### Rank test and native obstruction

At a bucket of known physical order \(d\), the frozen test is simply whether
\[
[D_d-2,\ T(D_d-2),\ P_d,\ TP_d]
\]
has rank below two. A common root forces \(\alpha^{c_d}=\beta^{\pm g}\), so the root already has the exact physical order and the frozen address. This test independently reproduced the frozen exclusions in all 35 archived buckets from the two combined groups.

The obstruction is the actual comparison origin \(E'=E+8S/41\). It preserves \(S\), \(g\), and **every generator and existing certificate at every \(m\mid B/41\)**. Nevertheless, the prime \(44773\) has physical order \(533=13\cdot41\) and
\[
W(Z_{E'})\equiv23391\cdot44773\pmod{44773^2}.
\]
I reconstructed exact division-free \(2000\) certificates at **both** 13 and 41 for **both** origins. At the comparison origin their lcm fails: evaluating \(J_{533}\) at \(T=25147\bmod44773\) kills both generators. The same prime obstructs the comparison full-\(B\) ideal.

More generally, if the unchanged fixed labels have lcm \(D\), a rank-eligible pair \((p,d)\) can survive at a comparison origin exactly when one of its unit addresses modulo \(d\) agrees with \(E/g\) modulo \(\gcd(d,D)\). Applying that criterion to the two archived envelopes gives the minimal shared phase locks \(5863=11\cdot13\cdot41\) and \(15457=13\cdot29\cdot41\). This closes the comparison addresses in those envelopes. It adds no new order labels.


## Independent exact check

Compile `g++ -O3 -std=c++17 replay.cpp -lgmpxx -lgmp -o replay` and run `./replay`. The standalone replay independently computes all four exact rank-2 ideal indices and the 2000 scalar membership using gcd minors, then evaluates F and both original generators on the literal order-533 comparison trace. The input remains the same literal E,S for the frozen comparison. The example is an actual change of E used as an adverse control, not a purported original E obstruction or original full B nonunit proof.