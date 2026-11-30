# Wave 112 · Active-31 global projection and the effective H91 height bound

## #1520 · Exact update from #1513

| Scope | Verified #1513 cap | Verified #1520 cap |
|---|---:|---:|
| Overall actual-integer exception limsup | 224.217363664916 ppm | **224.207779521084 ppm** |
| Within every fixed mod-216 class | 226.908261919849 ppm | **226.891950647694 ppm** |

The window is \(X<n\le2X\) and an exception has no \(n=a^2+b^2+3^c+5^d\) with nonnegative integer variables. Classes **23 and 131** attain the largest certified slice score. The existing \(K_7\), seven-marker panel, inverse envelope and actual-integer transfer #208/#212/#238 are inherited. The cap supplies no effective finite threshold or pointwise representation claim. The #367, #356, #693 and #765–774 evidence retains its indexed scope. [Pinned #1520](https://github.com/Samsen879/a303656/commit/d94cb68f2e1ed41d6db1924a28d6455c13435d8a) · [Pinned #1513](https://github.com/Samsen879/a303656/commit/85255d93b871c9622987ca2ca99a7ae8f6c767de)

### Disjointness and exact weighting

Freeze the original selector before testing either cohort. Its first maximum among eligible phases and all 7,552 right-profile classes are the same as in Wave 111. In the selected phase both cohorts require the mod-7 and mod-19 rows to be empty. #1513 requires the mod-31 target **outside** that phase's label image. #1520 requires the target **inside** the same image. Since the 15 labels for \(u\bmod15\) are distinct, each #1520 target names a unique veto \(r\bmod15\). The predicates are disjoint on every literal slice address, regardless of equal scoring signatures or whether a phase would win in another slice. The same seed may occur in different mod-216 classes. The independent aggregation counts those as different slice addresses.

Let \(N_t\) count \(v\bmod5\) survivors of rows 11 and 71 at \(u=t\bmod35\). For paid row orders \((a,b)\), put \(s=\gcd(a,315)\). The independent implementation uses the generalized CRT formula
\[
Q_r(t,j)=\frac{315}{\operatorname{lcm}(35,s)}
  \mathbf1_{t\equiv j\ (\bmod\gcd(35,s))}
-\frac{315}{\operatorname{lcm}(35,s,15)}
  \mathbf1_{\text{all three residues compatible}} .
\]
The second indicator adds precisely \(t\equiv r\bmod5\) and \(j\equiv r\bmod\gcd(s,15)\) to the first. This counts the old \(u\) lifts surviving the actual 31 veto. The survivor count is independently \(\sum_t N_t(9-3\mathbf1_{t\equiv r\bmod5})\). Since \(\gcd(5,b)=1\) for rows 43, 127 and 271, \(\sum_tN_tQ_r(t,j)\) weights the literal labels in the paid row box at \(u\equiv j\bmod s\). The total box count is \(k(a/s)b\). This calculation keeps the compatibility of shared addresses before forming marginal collision energies.

Use Wave 111's monotone partial-row interval \(L\le S_*\le U\le S_0\), where the exact comparison \(S_*\) reads all seven single rows and keeps the same pair capacity bounds. The existing pair bounds apply to correlated row collisions of the shared exponents. With positive possible gain, require \(10(S_0-U)\ge9(S_0-L)\). This makes the partial gain valid and at least 90% of the full comparison gain. Partially identical scores may share computation. The independent aggregation keeps each literal right target through pricing and weights it on its complete selector class.

### Replay results

- The independent active update scored **110,451** signatures and accepted **103,692**. It applies to **111,310,589** new literal slice-address occurrences, with **903,370** in each worst class. The disjoint total with #1513 is **549,543,879** of **695,533,608** occurrences, about **79.01%**.
- The active gain is **666609413930481337871**, against possible gain at most **718376541857050991055** on those accepted addresses. The corresponding certified fractions are about **92.79%** globally and **93.07%** in each worst class.
- The exact new integer-score sum is **15594404583196764490489165**, with maximum **73060637527846240190419**. The ceilings use denominators \(216\cdot100\cdot3{,}220{,}063\) and \(100\cdot3{,}220{,}063\) for the displayed density numerators at scale \(10^{18}\).
- The native control in class 23 has phase \((0,0)\), targets \((0,0,2,0,0)\), and veto \(r=0\). Literal enumeration gives 1470 survivors and agrees on all three paid-row statistics. The exact gain and possible gain are 2222601674310 and 2434390141807 at score scale \(10^{20}\).
- The pinned #1520 transcript consists of one leading dependency histogram line followed by the exact published log. The first attempt at the instrumented comparison assumed the published log included that line and stopped at its equality check. The corrected comparison requires the exact histogram prefix. An instrumented copy recovers the old and new ledgers. The checker reconciles every prior column with the frozen Wave 111 ledger and every new column with the independent replay. [Frozen #1520 entry point](sources/pr-1520/active31.py) · [Frozen prior ledger](inputs/wave111-slice-totals.json)

## #1519 · Effective height exclusion on the protected \(h=5\) slice

**Proof audit.** The argument excludes \(D=10r^2\) for every integer \(1\le r\le\exp(10^{80})\) and every actual frozen index \(k\ge0\), including \(D=342250\) at \(r=185\). This leaves larger multipliers, other squareclasses and the tenth positive witness open. [Pinned #1519](https://github.com/Samsen879/a303656/commit/c4ab4de4e1f3cfb32ffdb9f2d7ec75fbf49cf288)

- Substituting \(D=10r^2\) and \(C=2c\) into the exact #1507 square equation and dividing by four yields \(c^2-500r^2Z^2=L_r=275r^4+90r^2-4\). Choose \(c\ge0\), \(X=\beta^\ell\) and \(a=r\sqrt2\). With \(\eta=c+10rZ\sqrt5\), the norm is \(L_r>0\) and \(\eta-L_r/\eta=a(X-X^{-1})\). If \(\eta=aX\), this would give \(L_r=a^2\), which is impossible for all \(r\ge1\). The bound \(\eta\ge a(X-X^{-1})\ge aX/2\) yields the nonzero multiplicative error bound \(366r^2X^{-2}\).
- With \(\epsilon=(3+\sqrt5)/2\), normalize \(\eta=\gamma\epsilon^n\) by choosing \(\sqrt{L_r}\le\gamma<\epsilon\sqrt{L_r}\). Multiplication by the inverse integral unit preserves integrality. Both conjugates of \(\gamma\) exceed one, since \(\sqrt{L_r}/\epsilon>1\). The quadratic norm gives \(h(\gamma)=\frac12\log L_r\). In the real degree-four field \(\mathbb Q(\sqrt2,\sqrt5)\), \(4h(\gamma/a)\le2\log L_r+4\log(r\sqrt2)<12\log r+14\). This also bounds the absolute real logarithm, by the degree-times-height inequality. The other two height bounds are \(4h(\epsilon)=2\log\epsilon<2\) and \(4h(\beta)=2\log\beta<40\). From \(\eta/\sqrt{L_r}\le1+X\), \(\log\epsilon>1/2\) and \(\log\beta<19\), it follows that \(0\le n<40\ell\).
- Apply the real multiplicative form of Matveev to \(\Lambda=(\gamma/a)\epsilon^n\beta^{-\ell}-1\ne0\), with coefficients \(1,n,-\ell\), degree four and three height inputs \(20(1+\log r),2,40\). The real dimension-and-degree factor is strictly below \(10^{16}\), and \(1+\log B<6+\log\ell\). Comparing the lower bound to the weaker upper estimate \(732r^2X^{-2}\) gives the pinned necessary inequality. Using the multiplicative form directly removes any dependence on the additive-versus-multiplicative convention. [Matveev, Corollary 2.3](https://www.mathnet.ru/eng/im314) · [Bugeaud–Mignotte–Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)
- At \(\ell=10^{24},r=185\) the right side of that necessary inequality is below \(7\cdot10^{21}\) and the left side exceeds \(\ell\). At \(\ell=10^{110}\) uniformly for \(\log r\le10^{80}\), the right side divided by \(\ell\) is below \(10^{-8}\), the left side exceeds \(\ell\), and the small-error condition holds. The factor \((6+\log\ell)/\ell\) decreases beyond both endpoints. The frozen exponent starts above \(10^{110}\) with \(\ell=2(R+Mk)\).

**Executable evidence.** The frozen height command and 9+47 verifier exited zero. The height command also runs the original first-48 verifier. The independent program certifies the elementary numerical inequalities using rational exponential-series lower bounds, checks the fixed native period modulo each \(p^2\), and computes the square roots for the residues \(2,5,20,3210\) at \(p=7,19,31,4259\). It confirms \(2t+73\equiv17108403=4259\cdot4017\bmod4259^2\) on the original progression. The controls establish these arithmetic inputs and show that the candidate passes the four local tests. The exclusion itself follows from the height proof above.

## Local replay

Run `python3 -I -B check.py` for source, receipt and ledger verification. Add `--full` to rerun every archived command. The global replays require NumPy. All data needed for the replay is included in this directory.
