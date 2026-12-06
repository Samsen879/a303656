# Conditional Gaussian projection carry in the #367 transfer

The whole-Haar squared-energy subtraction of #208 has an extra term on a fixed progression when its modulus does not divide the profile modulus. This matters before the divisibility step in #212. The original #367 limsup proof uses that eventual step, and its two caps are unchanged.

## Exact disintegration

Write H for the nonnegative L² Gaussian profile on Haar targets, with H_q=E[H | n mod q]. This conditional expectation follows from the compatible norm and label laws and the L² martingale limit in the pinned [#208 proof](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md) and [#212 proof](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md).

Fix any d>=1 and n=r mod d. Put L=lcm(d,q). On this conditional space, E_r[H | n mod q]=H_L. In fact the pair of residues modulo d and q determines exactly one admissible residue modulo L, and both the slice mask and H_L−H_q are L-measurable. Integrating the product of that mask, H_L−H_q, and H−H_L gives zero. Hence
```
E_r (H−H_q)^2 = E_r (H−H_L)^2 + Delta_r,
Delta_r = E_r (H_L−H_q)^2.
```
If d divides q, Delta_r vanishes. Full Haar Parseval from #208 gives an upper bound for the first conditional term by d times the ambient unretained energy sum over denominators e not dividing L. This uses the exact Haar slice mass 1/d. The unretained energy is inherited, and is not estimated numerically here. In a finite physical window the cross term with the physical representation-count error would still have to be paid. Orthogonality here is on the Haar profile, not on the physical counts.

The same identity can be written as the difference of the two conditional squared norms with a correction **minus** 2 E_r[H_q(H_L−H_q)]. The whole-Haar energy-difference formula does not justify dropping this correction on a fixed slice.

## Native q=60 witness

At real start X=2^(2^64), the modulus schedule of #208 gives q=60 by 36<log log X<49. Take d=216, so L=1080. Evaluate only the five target slots r+216j, 0<=j<5, for each of r=2 and r=23. The replay uses actual common-power cycles at 60 and 1080, then CRT factorization of the **norm** kernels. It independently checks direct q=60 counts and the ambient Haar averaging of H_1080 down to H_60 for the selected targets.

In the fixed slice r=2, the two conditional means are 5/6 and 7/12. The squared norms are 101/144 and 2497/7200. The actual refinement penalty is Delta_2=53/800, whereas simply subtracting conditional squared norms gives **−851/2400**, which cannot be the squared discrepancy. The cross term before doubling is −101/480. In r=23 this extra shell is zero on all five targets, so the earlier r=23 nonuniformity control does not detect this term.

The projection repair does not increase the number of physical target cells on any fixed slice. Put g=gcd(d,q). The q residues compatible with r mod d correspond bijectively to the L residues in that slice, and both cycles have length q/g=L/d. In the literal window X<n<=2X, define N_r=floor((2X−r)/d)−floor((X−r)/d). Writing N_r=k*a+t with k=q/g, the same incomplete-turn mass occurs in either address system. For the native r=2 window above, X=736 mod 1080 and the last three slots are j=4,0,1. The exact finite mean of (H_1080−H_60)^2 is **53/800+21/(400 N_2)**. This is a profile computation at the given real start, with no claim about the finite physical representation count. The first endpoint at X=109 includes n=218 as the upper atom, and the same n is excluded at X=218 as the lower atom.

No effect on [#367's limiting ceilings](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md) follows. In particular a corrected finite conditional projection does not supply finite physical square error, a small-positive-mass estimate, or an effective onset.

## Replay

Run `python3 -B verify.py | diff -u EXPECTED.txt -` and `sha256sum -c SHA256SUMS.txt`. Optional source paths in ANCHORS.json order authenticate the three immutable proof blobs. The replay uses the Python standard library, with no full native scan.
