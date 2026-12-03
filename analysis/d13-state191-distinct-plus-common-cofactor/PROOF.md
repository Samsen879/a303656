# The distinct large p+1 labels with a common smooth cofactor

Work on the original fixed-receiver state 191, j=1, signed
(222241,1) of [#3255](https://github.com/Samsen879/a303656/pull/3255).
Keep p<q, both physical roles (8,9) and (9,8) modulo 17, and
the exact original closed product endpoints L,U. The following
conditions apply only when the two p-1 normalized multipliers are
the same odd c, and the two p+1 smooth cofactors are the same s:

    p=1+16416*c*ell_p, q=1+16416*c*ell_q;
    (p+1)/2=s*lambda, (q+1)/2=s*mu, with distinct primes lambda,mu>12000.

Since s divides (p+1)/2 but 16416*c divides p-1, s is coprime to
16416*c. The odd labels ell_p and ell_q differ by 2*s*j for an
integer j>0. Thus mu-lambda=16416*c*j and q-p=2*16416*c*s*j.
For the two reduced torus stocks of #3255, p|B_lambda and
q|B_mu, their product must be at least L, and the stocks are coprime.

Write D=q-p and P_C(X)=C X^2-(gQ-13HE X^2)^2, with C equal to the
original sigma and sigma+52A separately. If the literal quotient
k=N/(E*p*q) exists and both original radicands are squares,
P_C(pq) is a square for either C (it is the original square times
(pq)^2). Because p=-1 mod lambda and q=-1 mod mu, the same
two polynomials must be squares at 1-D modulo lambda and
1+D modulo mu. No invertibility or nonzero-square assumption
is imposed at either label.

On the high-c branch c>=160, the original common-multiplier filter
leaves exactly c=169,171,175. Let p0=1+16416*c*266663 from the
replayed original floor. If pq<=U then q<=floor(U/p0) and hence
the exact bound on s*j is floor((floor(U/p0)-p0)/(2*16416*c)).
Using s<=s*j also bounds lambda below; that lower bound exceeds
either possible original ell at these c, excluding order reuse.

| c | upper s*j | lower lambda | unique p per fixed c,s,j and role if |
|---|---:|---:|---:|
|169|19969|18523818|s>=90|
|171|16404|22816366|s>=89|
|175|9637|39746263|s>=87|

For each row and given s,j, join p=1+16416*c modulo 2*16416*c,
p=-1 modulo 2s, and the physical role modulo 17. Since 17 does
not divide either c or s in these roles, the CRT period is
34*16416*c*s. Two feasible p's in this class give a difference
in p(p+D) of at least the period times ceil(2*sqrt(L)): this
follows by subtracting the two products and using
the lower bound on 2p+D from (2p+D)^2=4p(p+D)+D^2. Comparing with U-L
gives the last column. Above half the cap, j=1; the permitted
s residues modulo 17 in role order (8,9), (9,8) are (10,7),
(7,10), (15,2), respectively. This excludes the other s
residues at those heights, not an entire signed key.

The two exact prime projections in the replay use c=1 and
s=5, one per original role. They test the general opposite
label shifts, their actual residue characters, and all four
exact reduced-stock gcds. The second passes each old small-prime
square table but fails the new label tests. Both fail the
literal quotient; neither is an original integer witness.

For replay place the three pinned public inputs named in
[#3255](https://github.com/Samsen879/a303656/pull/3255) in the
current directory. Also place its exact
[replay.mjs](https://github.com/Samsen879/a303656/blob/57cfae75ce57912ddb99343a3e1a46cbcd4e1e68/analysis/d13-state191-shared-plus-nonreuse/replay.mjs)
here under the name shared-replay.mjs. The checker pins its bytes
before use and preserves all preceding genuine-input checks.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    node replay.mjs | cmp ROOT_REPLAY.txt -
