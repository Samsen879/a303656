# Global H91 two-square characterization

Standalone Lean 4 source increment for Samsen879/a303656 frozen main
21ca85cc4eb2058ea165ceedabeb60425532a54d. The three inherited Lean modules
MovingOffset, LocalObstruction, and H91 match the SHA-256 manifest of
[draft #2619](https://github.com/Samsen879/a303656/blob/5d71669/analysis/h91-lean-moving-offset-certificates/SHA256SUMS).
The H91 criterion and original controls are from
[draft #2605](https://github.com/Samsen879/a303656/pull/2605).

## Statement and checked hypotheses

For integers a,b set d=a²−250b², H=100b²+18d,
V=100b⁴+36db²+5d², and u=ab+wd. The theorem
MovingOffset.h91_iff_twoSquares says that, for d≠0, there exist rationals
w,y satisfying y²=11u²+2Hu−16d² exactly when there exist integers r,s
satisfying r²+s²=V. The statement includes the original d>0 case.
It uses no primitivity hypothesis and allows either sign of a,b,w,y.
The guard d≠0 supplies the inverse moving-offset map and positivity of V
through the already verified H91 lemmas.

NormComposition.lean proves the explicit identity for two rational
representations F=x²−A y²=u²−B v². When x+u≠0 the composed pair is

    ((xu+F)/(x+u), yv/(x+u))

and its coefficient is A*B. If x+u vanishes and one real coordinate is
nonzero, negating u gives a nonzero sum and leaves its norm unchanged.
For the forward H91 construction the positive two-square target guarantees
a nonzero coordinate, which is placed in the real slot. In the reverse
direction the +11 representation of positive V has a nonzero real
coordinate. The automatic −11 representation is
(H/10, 2d/5). It composes with the −1 representation to give +11,
or with the +11 representation to give −121. The reverse direction
absorbs 121 by multiplying the second coordinate by 11.

TwoSquareDescent.lean clears a positive common denominator z, then writes
x=zu+a and y=zv+b with centered residues. It proves 2|a|≤z, 2|b|≤z, and
z∣a²+b². Put t=(a²+b²)/z and C=u²+v²−V. The cleared equation gives

    zC+2(ua+vb)+t=0.

For t=0 both residues vanish and (u,v) is integral. For t>0,
(ut+aC,vt+bC,t) is another cleared witness with 2t≤z and therefore t<z.
The Lean function descendTwoSquares returns an integer witness by
well-founded recursion on z. The proof uses only Lean Std arithmetic,
without factoring or an external sum-of-two-squares theorem.

This theorem concerns rational offsets. The oriented 31-power upgrade
to integer offsets is outside its scope.

## Clean replay

Use official Lean 4.28.0, commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b.
The tested platform was x86_64 Linux. The source archive uses only Lean
Std and basic shell tools. The replay checks SHA256SUMS, compiles into a
new temporary directory, audits the theorem dependencies, and runs the
CLI controls. The proofs and their finite controls use the kernel.

    LEAN=/absolute/path/to/lean bash replay.sh
    LEAN=/absolute/path/to/lean bash replay.sh check h91 7969 504 two-squares 1765775 1828454

The new CLI tag checks that its integer witnesses square to V and that
d is nonzero, then prints the constructed rational offset and ordinate.
Exit codes are 0 for accepted, 1 for rejected, and 2 for malformed input.
The offset, norm, and integral modes from the preceding checker are
also available.

Controls include the original H91 point (7969,504), its integer offset
w=1995589395946 with y=6360495053733130, and its integer square
decomposition 1765775²+1828454²=6461205380741. The replay rejects adding
one to either the supplied second square coordinate or the original
ordinate. It exercises d<0, zero-discriminant guard rejection, the
sign and coordinate-swap branches, and an unrelated descent with
(11,82,37) → (−11,2,5) → (−1,−2,1) for V=5.
