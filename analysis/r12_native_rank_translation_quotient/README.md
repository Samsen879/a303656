# Rank-stratified translation quotient for the native ninth-layer branch

On the fixed #232 native branch, the largest shared translation space has **dimension three**. The rank-three stratum admits one more translation direction, so the full weighted count reduces to **210 representatives**: 100 at rank three and 110 at rank two. I also verified an original-equation counterexample to the tempting larger compression. It keeps the rank, the entire Jacobian image, and the main carry equation fixed, but changes a liftable fibre into an empty one. [Frozen #232 source and dependencies](https://github.com/Samsen879/a303656/tree/9e2172e43321e91b68f2a5c4d29eacefe9e77244/analysis/r11_ninth_nonmerge_branch)

### When representative testing preserves counts

Suppose an old parameter \(\xi\) has exact next-digit condition \(M_\xi\eta=-c_\xi\), with \(\eta\in\mathbb F_p^d\), and each accepted \(\eta\) has \(w_\xi\) original-coordinate realizations. Its contribution is
\[
w_\xi\,p^{d-\operatorname{rank}M_\xi}
\,\mathbf1\!\left([c_\xi]=0\text{ in }\operatorname{coker}M_\xi\right).
\]
Let the parameter domain be a union of cosets of a translation space \(K\). A sufficient condition for testing one representative per coset is that \(w_\xi\) is constant on the coset, the images \(\operatorname{im}M_\xi\) agree there, and \(c_{\xi+h}-c_\xi\in\operatorname{im}M_\xi\) for \(h\in K\). This preserves the contribution by the displayed formula, even when different cosets have different ranks. The same argument works with an explicit invertible identification transporting the images and carry classes. Different strata can use different translation spaces when each stratum is a union of the corresponding cosets.

### Native quotient on #232

I used the published \(\alpha=1,\beta=4\) parent and branch \(U\ne0,\ A=U,\ B=Z_1=0\). In its coordinates \(\xi=(u,v,z_0,z_2,z_3,z_4)\), write
\[
D=6+9u+v+8z_0+10z_2+7z_3+5z_4.
\]
All formulas below are over \(\mathbb F_{11}\), with zero-based row numbers. A useful simplification of the published digit matrix is \(E=3D\). Its first three rows are
\[
(10u,2z_0,5u,5u,u,9u,8u),\quad
(0,2u,0,0,0,0,0),\quad
(D,3D,0,0,0,0,0).
\]
The remaining five rows are zero. The carry, reconstructed from the original evaluator, satisfies
\[
c_3=2(D^2-u^3-2),\qquad c_4=\cdots=c_7=0,\qquad
c_2\big|_{D=0}=(1-u^2z_0+6u^3)/2.
\]

For \(D\ne0\), the image is \(\langle e_0,e_1,e_2\rangle\), so the projected carry depends only on \((u,D)\). For \(D=0\), the image is \(\langle e_0,e_1\rangle\), so the projected carry depends on \((u,z_0)\). The shared space and the larger rank-three space are consequently
\[
K=\ker(du,dD,dz_0),\qquad K_3=\ker(du,dD).
\]
The shared space is maximal among translations preserving the domain, rank, and compatibility throughout this branch. Domain preservation forces \(du=0\), rank preservation forces \(dD=0\), and on the compatible fibre \(u=4,D=z_0=0\), any nonzero \(dz_0\) produces \(c_2=3\,dz_0\ne0\).

| Stratum | Representative coordinates | Tested | Compatible | Orbit size | Original weight per compatible parameter |
|---|---|---:|---:|---:|---:|
| Rank 3 | \((u,D)\) | 100 | 10 | \(11^4\) | \(11^{31}\) |
| Rank 2 | \((u,z_0)\), \(D=0\) | 110 | 1 | \(11^3\) | \(11^{32}\) |

The seven-variable next-digit system gives \(11^{7-\mathrm{rank}}\) choices. Each leaves \(11^{27}\) original choices: six tangent parameters modulo \(11^7\) and one normal parameter modulo \(11^6\), with their first three digits fixed. The compressed count is \(10\cdot11^{35}+11^{35}=11^{36}\).

### Original-equation controls

The allowed shift \((0,1,0,0,0,2)\) takes `(4,2,0,1,3,7)` to `(4,3,0,1,3,9)`. Their raw carries differ, their projected classes agree, and both yield exact \(11^9\) roots.

The naive shift \((0,0,1,0,0,5)\) instead takes the first point to `(4,2,1,1,3,1)`. It preserves \(u,D\), rank two, the full image \(\langle e_0,e_1\rangle\), and \(c_3=0\). It changes \(c_2\) from 0 to 3. The resulting original-coordinate point is a genuine mod \(11^8\) root. Its original equation in row 14 has residue \(2\cdot11^8\bmod11^9\), unchanged by all 32 highest-digit coordinate steps, so it has no ninth-layer child.

### Reproduction and scope

Save the script below beside the [pinned #232 driver](https://github.com/Samsen879/a303656/blob/9e2172e43321e91b68f2a5c4d29eacefe9e77244/analysis/r11_ninth_nonmerge_branch/ninth_nonmerge_branch.py) and its frozen dependencies. Run `python3 -B translation_232.py frozen`.

I verified the evaluator and catalogue hashes, rebuilt the selected branch’s carry from 462 original-graph Newton nodes, checked the polynomial identities below, and checked all seven digit columns directly against the original graph on the three new controls. The reconstructed carry and matrix hashes matched #232. This covers one signed branch of one fixed parent.


The replay needs the pinned Python dependencies from #217 (replay.py, sixth121.py, seventh_rankzero.py and frozen), #219 (eighth_one_parent.py), #223 (q1_eighth_family.py), #224 (ninth_matched_fibers.py), and #232 (ninth_nonmerge_branch.py). Use the exact heads 8efc05583b5128af699a9a5e2e4b63e417edf0ac, 1e540aa0d8d5b344e9da94a7fadb301ee5cb3005, d6d73bc88556c338a2cb0a2f2d46f4b102468f7c, 8bfea5a8f580cc59b88cd8b3e3ced6740109f47f, and 9e2172e43321e91b68f2a5c4d29eacefe9e77244, respectively. Put the sources side by side with the frozen subdirectory, and run `python3 -B translation_232.py frozen`.

The unrelated branches and higher digits are not included. This verifies a new quotient and a strict counterexample to a larger compression, not a change to the already published total count on the selected branch.
