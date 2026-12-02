# A modular endpoint exclusion for the fixed-U D=13 jump

## Integer parameter on the outer positive side

The frozen dimensions are B=3^92378, C=3^22610, A=(B-C)/2 and S=(B+C)/2. For a physical pair let ab=A and dt=S. Fix the exact ordinary-height trace U of one anchor and put
\[
G=26(U+B),\qquad H_U=26(U-B),\qquad
M=b+13a,\qquad N=t+13d .
\]
These positive sum coordinates satisfy M^2+N^2=G. The original squared differences D_A=(b-13a)^2 and D_S=(t-13d)^2 satisfy D_A+D_S=H_U. A positive fixed-U jump is Delta=N^2-N'^2, and its extreme geometric endpoint is D_S. Define a parameter for the distance from that endpoint by
\[
E=D_S-\Delta=N'^2-52S,\qquad N'\ge N_0=\lceil\sqrt{52S}\rceil.
\]
This integer sum parametrizes the outer regime close to balanced plus factors. Its exact companion square conditions are
\[
N'^2-52S,\qquad G-N'^2,\qquad G-52A-N'^2
\quad\hbox{all nonnegative squares}.
\]
Once these hold, take the positive M'=sqrt(G-N'^2). The plus roots are (N' +/- sqrt(N'^2-52S))/26 and the corresponding minus roots use M' and its discriminant. Positive integral divisor roots, both signed coordinate equations and the original norms are then checked. The two differences from these roots must have the original signed widths because their squared lengths add to H_U. Since the trace is fixed exactly, native integer inverses have the same ordinary height, both heads, every original valuation row and all 42 inert tests.

## Exact congruence interval at the endpoint

The lower endpoint N0 is an exact integer ceiling. Modulo 512 the full native dyadic projection is obtained by enumerating odd d and t=S/d, and both possible exponents v2(a)=1,3 with b using the complementary exponent of 2 in A. Exponents 0 and 4 fail the parity of the Gaussian numerators. Exponent 2 gives 169a^2+b^2=32 mod 128 and the plus trace 26 mod 128, so fails the 64-head. Retain a positive plus sum residue if its square plus an actual projected minus sum square is G mod 512. This is a necessary gate for every signed physical point.

The three square expressions are also tested modulo the ordinary primes 3,7,11,19. Join those projection residues and the dyadic residues by CRT. It uses the common period
\[
W=512\cdot3\cdot7\cdot11\cdot19=2247168
\]
for the admissible residue classes. Consider the entire first interval of that length from N0. Each residue class has an exact unique first representative. The replay generates this list by CRT and independently checks it by clearing forbidden periodic slices of a byte array over the full interval.

For the retained representatives, check the same three square conditions modulo p^2 on the frozen valuation and inert primes and at 3. A residue with zero reduction mod p is a square mod p^2 precisely when it is zero mod p^2. A nonzero reduction is a square exactly when its reduction has Legendre symbol +1. Also require N' to be a unit mod 13, since N'=13d'+t' and S is a unit at 13. This gate is necessary in the original orientation. The finite congruence checks suffice to prune all candidates before any root inverses are needed. The factor list comes entirely from the original frozen gates.

The wheel retains 960, 3072 and 1440 candidates on the three anchors, all of which fail the subsequent checks. A single common cover after the CRT projection uses only p^2 at p=23,29,31,1181. The replay certifies this cover by exact bit masks. It also checks that four is minimal among the available gates for a common cover of this fixed wheel and interval.

Thus all three anchors exclude the exact interval
\[
D_S-E_0\le\Delta\le D_S,\qquad
E_0=(N_0+W-1)^2-52S .
\]
E0 has bit length 73233. The replay verifies that its jump interval is disjoint from the earlier central Farey exclusion.

## A deeper endpoint interval at preserved interior depth

Both A and S have valuation m=22610 at 3. The 3-head forces exactly one axis to have an interior phase, since each endpoint axis gives one unit square in the native trace modulo 3 and each interior axis gives none. Suppose the new interior axis has depth at least h, where depth is the smaller valuation of 3 in its factor pair. On that axis the positive sum is divisible by 3^h. Use the original anchor's interior-minus depth for h. It is 26, 35 or 36 on the three anchors.

Use the projected dyadic sum residues for both axes, each computed with the fixed companion square condition mod 512. For the case of an interior plus axis, combine its dyadic residue classes with N'=0 mod 3^h by CRT. Round N0 upward to the first member N_min across the resulting classes. Necessarily
\[
E\ge E_{\rm plus}=N_{\min}^2-52S.
\]
For an interior minus axis, M' is at most M_cap=floor(sqrt(G-52S)). Combine its dyadic classes with M'=0 mod 3^h and round M_cap downward to the largest class representative M_max. Then
\[
E\ge E_{\rm minus}=G-52S-M_{\max}^2 .
\]
The replay certifies each extremal rounding directly across the finite class list. At the two equality boundaries it also tests the exact companion square and divisor discriminants. Each equality fails because the companion sum is a nonsquare. Thus the depth-restricted interval with E<=min(E_plus,E_minus) is empty. This rounding uses modulus 512*3^h and does not enumerate offsets or any factor support.

| Anchor | Interior depth h | Unconditional E0 bit length | Depth-restricted cutoff bit length |
|---|---:|---:|---:|
| 1198448091 | 26 | 73233 | 73255 |
| 2104726299 | 35 | 73233 | 73271 |
| 3116554459 | 36 | 73233 | 73272 |

The depth hypothesis allows either interior-axis orientation and only restricts the smaller valuation on that axis. The unconditional CRT interval holds for all allowed phases. The replay reconstructs all three original Q anchors and checks both signed norms, both heads, ordinary height, all 49 valuation entries and all 42 inert conditions. It also preserves the two earlier physical seven-row controls and two out-of-height controls. The remaining positive tail, the negative tail and unrestricted fixed U remain open.
