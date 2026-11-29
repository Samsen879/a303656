# Local isometry of same-norm primitive witnesses and the exact modulus threshold

For primitive vectors v,w in Z³ of the same **exact** positive norm C, their saturated orthogonal lattices are isometric over Z_p for every prime p. This is compatible with the different integral spectra in [#209](https://github.com/Samsen879/a303656/pull/209).

For odd p, first apply a signed permutation to w to obtain w' with C−v·w' a p-unit. If C is a unit, one of the two global signs works. Otherwise align a unit coordinate of both vectors and choose the sign at that coordinate so the dot product is not zero mod p. Reflection in v−w' has p-unit denominator and sends v to w'; undo the signed permutation. At 2, equal exact norms give the same number of odd coordinates modulo 4. Align their parity positions, and put h=(v−w')/2. Flipping one aligned odd sign toggles the parity of ||h||², so choose signs making this norm odd. Then reflection in h is 2-integral and sends v to w'. Equality of norms only modulo 2 is insufficient, as the vector (1,1,1) is fixed by the orthogonal group over F₂. These maps restrict to the saturated kernels. Reducing and using CRT gives equal residue counts for every modulus, also with primitive-coordinate or square-norm filters.

## Odd C and primitive square norms

For odd C, let Q(a,b) be the binary form of a saturated integral orthogonal kernel of a primitive witness. A primitive square congruence modulo C always exists: choose v·t=1 over the integers and use n=v−Ct, in the kernel, which has square length 0 modulo C and nonzero residues modulo all primes dividing C. In contrast:
```
C is a sum of two squares
iff Q(a,b) is a square modulo C² for some gcd(a,b,C)=1.
```
To see the precise depth, work at an odd p|C. The norm form on Z_p³ contains a primitive isotropic vector (solve x²+y²=−1 using intersecting square-residue translates modulo p, then lift a unit derivative). Complete it to a hyperbolic pair e,f with e·f=1 by replacing f by f−(f·f)e/2. The complement has coefficient −1 up to a unit square by determinants. The equal-norm isometry over Z_p just proved carries the witness to e+(C/2)f, giving kernel form −a²−C b² after reordering coordinates.

If p is split, pick b=0 and a=1. If inert and e=v_p(C) is even, choose b=1; the needed p-adic norm a²+s²=−C exists by finite-field norm surjectivity on nonzero units, Hensel, and scaling by p^(e/2). If inert and e is odd, at depths j≤e the zero square with b=1 works, but at depth e+1 a,s must be multiples of p (from the inert norm mod p); hence b is a unit and the left norm cannot have odd valuation e. Thus e+1 is exactly the first failure and 2e≥e+1 suffices. Combine local conditions by CRT and the two-square criterion. This does not require the right-side square root s to be coprime to C: C=9 is a lawful norm with positive even inert valuation.

## Explicit native transfers

For the two reflected original witnesses in #209, v_±=H_±v/3, mod C² the orthogonal transporter is explicitly 3^−1 H_± (C≡2 mod 3). This preserves full output residues and hence any valid plane-output tau_C readout modulo C², not exact integral compressibility. Separately, if an integral T compresses either new witness at scale k, TH_± compresses the original at 9k, and [#199](https://github.com/Samsen879/a303656/pull/199) gives 9k>100S. This stronger lower bound is for these two named witnesses only.

Run `python3 verify.py` with assertions enabled. It reproduces both bounded Gram comparisons, local maps including a 2-adic case that requires one coordinate sign change, and literal odd inert thresholds. No global compression or norm decision for original C is claimed.
