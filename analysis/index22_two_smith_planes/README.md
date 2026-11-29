**The index-22 mod-\(121\) parent below has exactly 242 literal mod-\(11^3\) children that reach \(11^6\). None reaches \(11^7\).** The 242 children form two affine planes over \(\mathbf F_{11}\). On one plane, row 29 is constant on the entire chart. On the other, row 29 varies, but an exact combination with row 27 forces the same carry at every genuine sixth-layer root.

### Two reachable planes

Set \(p=11\). Use catalog index 22, twist \(1\), gauge \(x_0=1\), and zero-based original coordinates and rows. The parent is
```text
(1,1,4,27,3,15,22,0, 52,12,37,72,67,16,11,0,
 27,111,101,4,92,97,55,0, 20,109,38,71,45,79,44,0) mod 121
```
The rank-25 original graph has free coordinates \(25,\ldots,31\). The replay verifies that every child reaching level four has free coordinates
\[
h=h_0+p^2K(a,b,c,d)+p^3T,
\]
where \(h_0,K\) are the literal integer sections in the code and \(T\) has seven coordinates. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

The fifth-layer row-15 carry is \(2+6a+3b+8c+3d\). Its vanishing lets us write
\[
c=b+2a+\ell,\qquad d=3+\ell.
\]
On this section the exact sixth-layer row-28 carry is
\[
F_{28}/p^5=7(\ell-1)(\ell-8)\pmod p.
\]
Thus only the planes \(\ell=1,8\) can reach level six. On either plane the normalized leading equations from rows \(14,26,27,15\) have rank four in \(T\bmod p\). The first three have one additional digit to solve, with rank three. All other rows vanish mod \(p^6\). Since \(T\bmod p^3\) has 21 digits, every literal child on either plane has exactly \(p^{21-4-3}=p^{14}\) sixth-layer roots.

### A uniform seventh-layer obstruction

On both planes, before solving the normal digits \(T\), the original graph satisfies the coefficient identity
\[
\boxed{F_{29}+4(\ell-1)p^2F_{27}\equiv4p^6\pmod{p^7}.}
\]
For \(\ell=1\) this fixes row 29 itself. For \(\ell=8\), the added row has coefficient \(6p^2\) at the relevant precision. Every sixth-layer root has \(F_{27}=0\bmod p^6\), so its raw row-29 carry is still \(4\). Original Jacobian row 29 is zero mod \(p\), which prevents any seventh digit from canceling it.

The weights on \((a,b,T)\) are \((2,2,3,3,3,3,3,3,3)\). At precision \(p^7\) the integral graph has weighted degree at most six. The **59 lower Newton nodes per plane** certify the identity coefficientwise. The earlier entry and selection tests use 22 and 38 nodes.

The replay constructs original sixth-layer points on **both** planes at \((a,b)=(0,0)\). These are distinct mod-\(p^3\) siblings and differ from the preceding fixed \((a,b,\ell)=(0,1,1)\) fibre. It also checks an original fifth-layer point at \(\ell=0\) with raw row-28 carry \(1\) and no sixth-layer child.

| Level reached | Literal mod-\(p^3\) children of this parent | Original roots over the parent |
|---|---:|---:|
| \(p^4\) | \(p^4\) | \(p^{15}\) |
| \(p^5\) | \(p^3\) | \(p^{14}\) |
| \(p^6\) | \(2p^2\) | \(2p^{16}\) |
| \(p^7\) | \(0\) | \(0\) |

The count and exclusion concern this one mod-\(121\) parent.


### Replay

Run `python -B index22_sheets.py`. The two planes and obstruction are scoped to the named literal mod-121 parent, not all index-22 mod-121 parents.
