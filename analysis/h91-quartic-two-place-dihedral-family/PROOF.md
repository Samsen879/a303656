# H91 degree-four fibres: global irreducibility from two locally reducible places

Use the original frozen cofactor and octic (G(T)=T^8+356T^6+49286T^4+356T^2+1), irreducible over (L=\mathbb Q(\sqrt{10},\sqrt{11})), with (K=\mathbb Q(\sqrt{10})). See [#3333](https://github.com/Samsen879/a303656/pull/3333) for the original context, and [#3341](https://github.com/Samsen879/a303656/pull/3341) for a single-place example.

**Theorem.** Let (M=63677=37\cdot1721) and (R) be the localization of (\mathbb Z) allowing denominators coprime to (M). For every ((a,b,\eta,c_0)\in(1,1,25816,39746)+MR^4), put
$$
T=a(U^2+\eta^2/U^2)+b(U+\eta/U)+c_0.
$$
The quartic fibre over (F=L(z)), (G(z)=0), is irreducible with dihedral splitting group of order eight. It is nevertheless reducible at every completion of (F) over either certifying prime. The frozen cofactor remains a nonnorm over (L(U)/K(U)).

**First stage.** Set (V=U+\eta/U), (D=b^2-4a(c_0-2a\eta-z)). The two conjugate inner discriminants (d_i=V_i^2-4\eta) have product
$$
N=((z-c_0-2a\eta)^2-4\eta b^2)/a^2,
$$
by expanding ((V_1^2-4\eta)(V_2^2-4\eta)=(V_1V_2+4\eta)^2-4\eta(V_1+V_2)^2). At 37 the parameters reduce to ((1,1,27,8)); at 1721 to ((1,1,1,163)).

**Exact local checks.** Both primes split in (L). The squarefree factorization mod 37 has roots (13,17,20,24) and irreducible quadratic factors (z^2+6,z^2+31); mod 1721 the eight roots are (217,227,230,326,1395,1491,1494,1504). Above each split place of L at 37, in all six factor types, (D,N) are units with characters ((-1,+1)). In the two degree-two residue fields one may check the characters of their finite-field norms instead. Above each split place of L at 1721 the characters are ((+1,-1)) at six places and ((+1,+1)) at the other two (230 and 1395). These checks give the exact local square status by Hensel lifting. At 37 the unramified quadratic first stage has a square inner discriminant because its norm is a square unit; this gives local degrees (2,2). At 1721 the first stage splits everywhere, so the quartic is always reducible there. At (z=217) the two inner discriminants reduce to 45 and 60, with opposite characters.

**Global conclusion.** The 37-adic check makes (D) nonsquare over (F). The 1721-adic check makes (N) nonsquare over (F) and it stays nonsquare over (F(V)) because the chosen 1721-adic place splits under adjoining (V). The conjugate (d_1,d_2) are each nonsquare (their product is already nonsquare in (F) and irreducible first-stage conjugation preserves square status). Their product stays nonsquare in (F(V)), so adjoining their square roots has degree four over (F(V)). Over (F) this gives degree eight and the imprimitive action on two pairs identifies the group with the dihedral group of order eight. Since (z=T(U)), (U^{16}G(T(U))) is irreducible over (L) up to its nonzero leading constant, with degree 32. Its nonzero constant term and (G(0)=1) exclude cancellation with the original rational poles. This simple, invariant polynomial must have even valuation in a relative norm, a contradiction.

This gives a full rational congruence family, not a classification of all quartic substitutions. The original frozen integer-norm and tenth-witness questions remain open. No inherited frozen integer control is promoted or changed.

Run `python3 -I -B verify.py` to check the finite arithmetic and the explicit locally split control.
