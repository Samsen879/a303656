# A two-root certificate for the original shift 6

Freeze the actual orbit as in [the fixed #3536 proof](https://github.com/Samsen879/a303656/blob/836925fcd701228b11ccfadc9731c90cf5fc2ea4/analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md). Write \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\), \((u_j,v_j)^t=T^j(1,1)^t\), and \(n_j=70u_j^2+4=42v_j^2+32\) for \(j\ge0\).

**Statement.** For any integers \(e\ge0,k\ge1\) with \(239\nmid k\), some \(j\in e+k\mathbb Z_{\ge0}\) with \(j\le e+477k\) has \(v_{479}(n_j-6)=1\). The exact valuation persists on \(j+\operatorname{lcm}(k,114481)\mathbb Z_{\ge0}\). This gives a shift-6 obstruction on a complete matrix return for every modulus \(2^a3^b5^c\) with nonnegative exponents. The statement does not make shifts 2 or 10 fail at the same return.

## Modular criterion

Consider an integer sequence of period \(dp\) modulo \(p^2\), where \(p\) is prime and \(p\nmid d\). Suppose that in two distinct classes modulo \(d\), every value is divisible by \(p\), and within each class only one residue modulo \(p\) gives divisibility by \(p^2\). Suppose these two excluded residues differ.

If \(\gcd(k,d)=1\), both classes occur on \(e+k\mathbb Z_{\ge0}\) with first hits \(j=e+kt\), \(0\le t<d\). When \(p\mid k\), at least one class avoids the residue \(e\bmod p\). Otherwise the first hit of either class and its successor at distance \(dk\) cannot both be excluded. Thus some hit \(j\le e+(2d-1)k\) has exact valuation 1. Adding \(\operatorname{lcm}(k,dp)\) preserves the valuation and membership in the original progression.

## Original instance

Take \(p=479,d=239\), both prime. Reduce \(\sqrt{15}\) to 276 modulo \(p\). The trace formula \(n_j-6=12+7(\Gamma^{2j+1}+\Gamma^{-(2j+1)})\), \(\Gamma=4+\sqrt{15}\), gives the two targets \(89=280^{21}\) and \(183=280^{457}\). Since 280 has exact order 239, the root classes are \(a=10,228\bmod239\). The full matrix satisfies
\[
T^{239}\equiv I+479M\pmod{479^2},\qquad
M=\begin{pmatrix}0&199\\172&0\end{pmatrix}.
\]
Thus \(T^{239t}\equiv I+479tM\bmod479^2\), and \(T^{239\cdot479}\equiv I\). Since \(n_j\) is quadratic in the coordinates, \((n_{a+239t}-6)/479\bmod479\) is affine in \(t\). At the two classes it is \(445+372t\) and \(73+107t\), respectively, excluding precisely \(j\equiv328,150\bmod479\). The modular criterion proves the stated bound. For \(2^a3^b5^c\), the mod-prime orders \(2,3,10\) lift with only the corresponding prime factors, so the complete order is never divisible by 239.

If a return order is divisible by 239, \(j\equiv0\bmod239\) gives the unit 68 modulo 479: this prime supplies no obstruction on that progression. At \(j=0\), \(68=2^2+8^2\) is a genuine success. At \(j=2400\), the full matrix returns modulo 60 and the residual is \(479\cdot333\bmod479^2\); \(j=76968\) has exact valuation 2, demonstrating the excluded digit.

## Replay

`python3 -I -B replay.py | cmp - REPLAY.txt` verification uses Python's standard library. Do not use `-O`; the controls use assertions. The unbounded quantifiers use the CRT argument above.
