# H91 oriented power-of-31 integer-offset theorem

Standalone Lean Std source increment based on Samsen879/a303656 frozen
main 21ca85cc4eb2058ea165ceedabeb60425532a54d. The statement and original
control are from [draft PR #2605](https://github.com/Samsen879/a303656/pull/2605).
The bundle reuses the previously checked two-square equivalence and
quadratic clock modules.

## Main result

Let a,b be integers, j a natural number, and put

    d = a² − 250b²
    H = 100b² + 18d
    V = 100b⁴ + 36db² + 5d²
    u = ab + wd
    F(w) = 11u² + 2Hu − 16d².

Assume gcd(a,b)=1, d=31^(2j), and a ≡ 8b (mod 31). The power hypothesis
implies d>0. The type Oriented31 carries these exact hypotheses, with
j=0 covered separately because d=1. Lean proves the equivalence of:

- Some rational w has F(w) equal to a rational square.
- V is the sum of two integer squares.
- Some integer w has F(w) equal to the square of an integer y.

The main declarations are Oriented31.integerOffset_iff_twoSquares,
Oriented31.rationalOffset_iff_integerOffset, and
Oriented31.integerOrdinate_iff_twoSquares in H91Oriented31.lean.
The integer value definition is proved to agree with the original
rational conic on integer inputs.

## Checked construction

1. Norm11Grid.lean checks a cover of 225 boxes for the norm
   x²−11y². The variable inequalities are proved symbolically using
   monotone square bounds. A finite check supplies a shift for every
   box. This gives remainders congruent to the original numerators
   modulo z with absolute norm strictly less than z².
2. Norm11Descent.lean clears the common denominator and proves descent
   for the norm x²−11y². If the remainder norm is z*t with t nonzero,
   the next positive denominator is |t|<z. At t=0 the two remainders
   vanish by a separate parity descent modulo 4. Thus every integral
   target represented by the rational norm has an integral norm
   representative. The preceding rational H91 theorem supplies the
   starting norm from a two-square witness for V.
3. Mod31.lean and OrientedOffset.lean prove the Hensel root lift with
   unit derivative. Primitivity and orientation make b a unit modulo
   31. When j>0, F(0) ≡ 10*b^4 (mod 31) and 14*b² is a unit root.
   OffsetMatch.lean builds the target of norm V modulo d.
4. Unit31.lean gives the checked seeds U^16 ≡ −1 (mod 31) and
   U^32 ≡ 1+217√11 (mod 31²) for U=10+3√11. An explicit second-order
   expansion proves the stride at every depth. UnitAction31.lean checks
   the base norm-one residues and proves surjectivity of powers of U
   onto the norm-one residues at every positive depth. It also constructs
   a norm-one sign-correction unit with residue (1,0) modulo d and real
   coefficient −1 modulo 11.
5. Upgrade31.lean uses the norm-one action to match the target modulo d
   and the sign correction to match the real coefficient modulo 11.
   The two congruences combine because gcd(11,d)=1. Dividing
   10*x−H−11ab by 11*d then produces an integer offset with ordinate 10*y.
   The sufficient normalized certificate and the exact unnormalized
   integer criterion are stated separately.

The proof of integral norm existence uses elementary norm descent.
The finite facts and the general theorems are kernel-checked.

## Controls and replay

- For (7969,504), the exact hypotheses hold with j=1. The full theorem
  accepts V=1765775²+1828454². The literal offset 1995589395946 yields
  the square 6360495053733130². A one-unit ordinate mutation is rejected.
- The first root lift at this point changes the seed 28 modulo 31 into
  369 modulo 961. Using 28 unchanged at the higher modulus fails.
- For (7969,−504), the power and primitivity hypotheses still hold,
  and V has the same two-square decomposition. The rational offset
  exists. Every integer offset fails because F(w)≡12 (mod 31), a
  nonsquare, on this opposite orientation.
- The non-H91 control uses (6/5)²−11*(1/5)²=1 to exercise norm descent.

Use the official Lean 4.28.0 release, x86_64 Linux, commit
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. Run in the extracted directory:

    LEAN=/absolute/path/to/lean bash replay.sh

The replay checks all source hashes, builds the modules in an empty
temporary directory, and checks the proof axioms and controls. It imports
only Lean Std and bundled source modules.
