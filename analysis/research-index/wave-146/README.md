# A303656 independent audit · Wave 146

## #1695 · Actual rational degrees 11–15 excluded

The fixed genus-16 Kummer class has no rational reduced Mumford representative of degree 11–15. At degree 16, a support containing the six-point rational branch orbit J is excluded. Exactly four unbranched mod-4 types remain in this sieve. The rational branch orbits have degrees 6 and 27. A reduced support of degree at most 16 can meet only the complete J orbit, so subtracting its two-torsion class leaves effective unbranched support of degree n=r−6. The unbranched degree-19 residue-field factor of g guarantees that a primitive support q of degree n<19 is a unit there. It forces an even valuation for q(0), including the J case, and q(0) can then be normalized to 2^c with c even. The frozen exhaustive sieve runs in the entire degree-27 product algebra and includes masks vanishing on the degree-eight factor. No retained mod-4 type hits that factor.

### Exact signs and branch translation

With F=Jg, F₀=F(0), y²=−dF(d), and near branch root ρ, write q=UH and F=(d−ρ)ℓ. The monic factor U has degree m. The products of d and d−ρ each carry (−1)^m, while the curve contributes a third sign. Thus the norm is (−1)^m U(0)U(ρ)Nm_U(ℓ). Dividing by the direct branch Kummer comparison gives the additional factor (−1)^n modulo 4. More explicitly, the even comparison contains −F₀ρq(ρ)/q(0), and its ratio leaves ℓ(0) after discarding squares. The odd comparison is −q(ρ)/q(0). In both cases H(0)/H(ρ)=1 mod 4 and ℓ(0)=1 mod 4.

In the monic odd-degree coordinate u=−F₀/d, the factors are j(u)=u⁶J(−F₀/u)/J(0) and h(u)=u²⁷g(−F₀/u)/g(0). On the g component, the translation is j, of class J/J(0). At a root θ of j, evaluate its own linear Kummer coordinate by the derivative of jh. The five other linear coordinates contribute five factors of −1 after cancellation. The actual branch value is therefore −h(θ). Its square class is −g(ρ)/g(0), with unit 3 mod 4, while the direct target u(ρ) has unit 1. This yields (−1)^(m+n+ε)Nm_U(ℓ)=1 mod 4 with ε=1 for the translated branch. The independent checker reconstructs every translated mod-4 row using a separate Frobenius inversion in the product algebra. All have U=d^m mod 4 and m+n even before adding ε. Their near ratio is 3.

At the far end take w=1/d and α equal to the far branch in this coordinate. The ordinate norm of −(w−α)ℓ∞ is U∞(α)Nm_{U∞}(ℓ∞), with cancellation of the two signs. The reciprocal branch comparison has factor −F₀α for even n and −α for odd n, up to squares and the common Q(α)/q(0) with Q(w)=w^n q(1/w). In the ratios the normalized units −F₀α/64 and −α/16 are both 1 mod 4. The resulting gate is Nm(ℓ∞)=H∞(0) mod 4 for both parities. The independent branch lifts modulo 256 are ρ=236 and α=240. The inherited simple-far depth test is only invoked at even degrees here. A targeted diagnostic on the frozen types found zero odd-degree rows triggering it. The even-degree near-slope pruning follows because q(ρ)/4=3 mod 4 at c=2 and, at even c≥4, the unique simple near root has valuation c−1, making its curve value of odd valuation.

| Degree | Unbranched mod 4 | Translated mod 4 | Final survivors |
|---:|---:|---:|---:|
| 11 | 39 | 1 | 0 |
| 12 | 72 | 1 | 0 |
| 13 | 83 | 3 | 0 |
| 14 | 155 | 3 | 0 |
| 15 | 190 | 7 | 0 |
| 16 | 392 | 7 | 4 |

The four degree-16 rows are 10221020221010221, 10222000020220001, 11303011031320110 and 12210003022300011, in ascending degree and with constant exactly 1. For each row the normalized mod-8 square test in g reduces to two independent field-trace equations on 16 binary lift coefficients. To see this, if r is the binary square root, changing the root by 2z changes its square by 4(z²+rz). Dividing by r² in each residue field gives an Artin–Schreier equation. The independent checker constructs the two trace masks and directly counts 16,384 accepted lifts per row. These are g-component tests. They do not impose all ordinates or both branch conditions on a rational support. The fixed #1655 replay reproduces the unrestricted Q₂ preimage and residual valuations 11,16,26,40 separately. Global T and literal C remain open.

## #1696 · Necessary large split in the native Gaussian target

At the original (104,153,185) target the exact Gaussian divisions give Xi=−i·3^22608 L₁L₂ with odd primitive L₁L₂ and coprime norms. Independent residue-direction tests verify the three primes 353,1093,3557 in L₂ with multiplicity one and their opposite Gaussian directions absent. The two formal polynomials (13+4i)X^34884±(13−4i) are Eisenstein at 2−i. Its quotient field sets i=2 modulo 5. The leading coefficient maps to 1, and (13−4i)/(2−i)=6+i maps to 3. Hence the constant has valuation exactly one and all intermediate coefficients are zero. This formal irreducibility is compatible with the three factors of the specialized value.

For a target g≡1 mod 3, its conjugate divides Xi exactly when it divides ξ=L₁L₂. Given G dividing N(ξ), an odd primitive Gaussian ξ has only one Gaussian direction above each rational prime of its norm. The Gaussian gcd of ξ with the rational integer G therefore has norm G, and all divisors of that norm are its unit associates. For G≡1 mod 3, reduction to F₉ puts the conjugate of this gcd in its norm-one subgroup, which consists of the four reductions of Gaussian units. A unique unit realizes g≡1 mod 3. Full CRT coordinates retain information beyond the norm.

The exact U identity 2U=185²G+N(Xi)/G is decreasing below its positive minimum point and increasing above it. That point lies strictly between b²/70000 and b²/14000. Independent exact evaluation gives U²>2b⁴+25 at both endpoints, so the necessary height interval is open. With K=3^22610/12000, the three inequalities K²<Lo, K·max(N₁,N₂)<Lo and N₁N₂/K²>Hi place all assignments with two unsplit or unbalanced blocks outside the interval. In the first two inequalities at least one chosen part is ≤K, and in the last both complementary parts are ≤K. Thus a solution must split at least one block with both parts strictly larger than K.

Independent subset enumeration on the five actual block norms rejects all 32 choices on height. Exactly masks 3 and 21 pass the six inert tests. The frozen code independently reconstructs their coordinates, yielding U mod 2³² of 4020892747 and 2181447195, and U mod 64 of 11 and 27. Only the first has a complete Fano row, at 29. Both are outside ordinary height. Replaying #1692 reproduces the distinct 209-bit CRT control, including the fact that its least-coordinate representative fails the norm divisibility. The existence of a correctly oriented Gaussian divisor in the full class and a sixth actual row remain open.

## Reproduction and index scope

Run python3 -I -B check.py for integrity and python3 -I -B check.py --full to rerun all five receipts. The independent computations cover the translated rows, branch units, four finite lift counts and the Gaussian norm assignments, with the full unbranched enumeration reproduced by the frozen #1695 checker. Source-map pins are separate from the mathematical dependency edges. Git ancestry and optional #1697 were left outside this audit. Historical scopes #367, #356, #693 and #765–774 and global records #1529 and #1629 carry forward.
