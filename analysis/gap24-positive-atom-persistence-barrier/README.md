# A deterministic atom bridge and its sharp persistence loss

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This concerns the genuine positive physical atom operator for the original fixed-13 angular geometry in [#3677](https://github.com/Samsen879/a303656/blob/6f6502bf5ccaf367ef7e2b86c9b38eb421d667ba/analysis/gap24-signed-critical-short-start-rms/README.md). It is not a bad-start estimate for the signed residual by itself.

## Positive envelope and conditional packing

Use the original physical window H=C X^(2/3) and smoothing radius. For each physical level m let Phi_m(Z) be the original four-disk smoothed atom. The radial triangle inequality and dm/dR=sqrt(m(m+24)) bound the physical offset by a=3 epsilon H for sufficiently large X in the stated original domain, including up to H padding. Thus 0≤Phi_m≤1, it equals 1 on [m-H+a,m-a], and is supported on [m-H-a,m+a]. The sharp version includes exactly starts in [m-H,m). If this atom can contribute at Z for either version, its entire smoothed plateau lies in [Z-H,Z+H]. For arbitrary nonnegative summable weights w_m put N_sm(s)=sum w_m Phi_m(s) and let N_sharp be the analogous sharp count. Therefore
```text
max(N_sharp(Z), N_sm(Z)) ≤ (H-2a)^(-1) ∫_[Z-H,Z+H] N_sm(s) ds .
```
The actual signed expression is bounded in modulus by the corresponding positive envelope using absolute weights, but its own RMS is not an estimate for this envelope.

If S is the known normalized L² bound for a positive envelope on the tested interval I of length U, Cauchy–Schwarz gives a pointwise bound O(S sqrt(U/H)) for starts whose radius-H intervals are contained in I. If several such starts are 2H-separated and the signed or positive expression exceeds T at each, their open integration intervals are disjoint and the same argument gives number O((U/H)(S/T)^2). This is conditional on a positive envelope bound S at the required scale. In particular, the signed result in #3677 alone gives no such packing theorem. At U=X^(39/40), the deterministic loss is X^(37/240), much larger than the signed RMS saving exponent. Starts near the ends require the corresponding padded interval in an application; no assumption of an extended signed RMS is made here.

## Native sharpness of the general comparison

Set X=27 n^15 and H=9 n^10. Use u=(2,3), v=(1,1), primitive bottom row r=w u+5v and top row
```text
A=(24+5s)v + (ws+24(w-1)/5)u.
```
Take w as the positive progression w≡6 mod 5M with M=216*169, beginning near 6n^6/5, and fix s near 2 n^(3/2) in the class -905 or -203 mod M for the two physical phases. Directly the determinant is 24, the angular shell and fixed-13 condition hold for all these rows, and m(w) is quadratic and increasing with derivative comparable to n^9 in an interval w-w0=O(n). An initial sufficiently short subsegment of length c n gives a growing packet of true physical levels of width at most H/100 in either phase, with no change in H or the original smoothing. Its smoothed atom sum has a common plateau of length comparable to H and support of length O(H). For any positive packet weighting with total W the peak is W and the RMS on an interval of length U containing the support is comparable to W sqrt(H/U). This proves sharpness for the positive atom comparison on a genuine subcollection. It makes no claim that all other terms vanish, that the full Brun sum spikes, that the packet exceeds the arithmetic threshold, or that a particular Brun support word was selected.

For the sharp comparison take two such progression rows with native gap G near H, as verified in the replay. Set H*=G+1/4 and X*=H*^(3/2), so C=1 and both rows remain native in their phase and norm block. The two sharp atoms overlap exactly on [m1-H*,m0), of length 1/4. There is no minimum positive separation of a lower and upper event in the real-start interpolation. The smoothed packet and the literal floor check are separate.

Run `python3 -I -B replay.py | cmp - replay.out` for exact phases, determinant, shell, fixed-13 residue, polynomial monotonicity, common plateau and the literal floor control. It does not assert a small positive coefficient envelope for the signed residual.
