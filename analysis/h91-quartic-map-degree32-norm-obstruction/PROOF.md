# An original H91 norm obstruction after a degree-four map

Use the frozen six-allocation cofactor and original irreducible (over L) octic from [#3258](https://github.com/Samsen879/a303656/pull/3258) and [#3333](https://github.com/Samsen879/a303656/pull/3333). Here K=Q(sqrt(10)), L=K(sqrt(11)), and G(T)=T^8+356T^6+49286T^4+356T^2+1. This is a function-field result.

**Claim.** The specific degree-four map T=(U^4+U^3+U^2+U+1)/U^2 preserves the original nonnorm. The simple detecting factor has degree 32 over L. This is not a theorem for arbitrary even-degree maps or original integer values.

Set V=U+1/U, so the map is V^2+V-1. If z is a root of G and F=L(z), the two successive fibre equations are V^2+V-1-z=0 and U^2-VU+1=0. Their discriminants are 5+4z and V^2-4. Provided the first is nonsquare, the norm of the second to F is (z-3)^2-4: multiply the two factors using the sum -1 and product -1-z of the V roots. If this norm is nonsquare, its input is nonsquare as well.

There is a 37-adic embedding of F sending sqrt(10), sqrt(11), z to residues 11,14,13. Each is a simple root of its defining polynomial in the relevant residue field; successive Hensel lifts give the embedding using the inherited irreducibility of G over L. The two required tests reduce to 20 and 22 modulo 37, both nonsquare units, so the successive extensions have degree 2 each. As z is a rational function of U, the whole irreducible fibre polynomial has degree 8·2·2=32. The polynomial U^16 G((U^4+U^3+U^2+U+1)/U^2) is monic of degree 32, hence is that irreducible polynomial; its constant is 1, so no factor is introduced at U=0.

This simple factor is already defined over K and remains irreducible in the quadratic constant extension L(U)/K(U). Its valuation in a relative norm must be even. In the cofactor it occurs once: the poles from T and U, the factor 10000, and C² introduce no zeros there; the constant 1621 is itself a norm. That certifies the obstruction on the original frozen function field. The inherited nine positive identities, 47 negative controls and e=73 are not altered or reinterpreted.

Run `python3 -I -B verify.py` for the direct finite-place and degree-control arithmetic. The proof above supplies the field-theoretic argument.
