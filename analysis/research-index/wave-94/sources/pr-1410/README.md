# Transverse frozen-index isometry and exact two-prime local address counts

**The singular index lift has one all-depth address per transverse progression.** Away from that address, the parity of the first nonzero determinant digit decides the local square-direction obstruction. I verified the law on the frozen \(823\)-adic progression and on a new progression at \(p=5483,\ k\equiv2\pmod{2741}\). The two primes together leave infinitely many actual frozen indices locally admissible. [Frozen #1400 plane and evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## All-depth index law

Write \((U_k,Z_k)\) for the Pell pair at exponent \(2(R+Mk)\), and let
\[
W(Z)=100Z^4+36Z^2+5.
\]
Fix an odd inert prime \(p\), a base index \(k_0\), and an index step \(T\). In the Pell ring \(\mathbb Z_p[\theta]\), \(\theta^2=250\), suppose the step multiplier at exponent \(2MT\) is
\[
g=1+p^h(\alpha+\beta\theta),\qquad h\ge1.
\]
Let \(U_0=U_{k_0}\), \(Z_0=Z_{k_0}\). The simple-root and transverse-index hypotheses are
\[
p\mid W(Z_0),\qquad W'(Z_0)\not\equiv0\pmod p,\qquad
D_Z=\alpha Z_0+\beta U_0\not\equiv0\pmod p.
\]
For \(j\ne j'\) in \(\mathbb Z_p\), the exact difference law is
\[
v_p\!\left(W(Z_{k_0+Tj})-W(Z_{k_0+Tj'})\right)
     =h+v_p(j-j').
\]

Indeed, if \(j-j'=p^r u\) with \(u\) a unit, binomial expansion gives
\[
g^{j-j'}\equiv1+p^{h+r}u(\alpha+\beta\theta)\pmod{p^{h+r+1}}.
\]
The resulting change in the \(Z\)-coordinate, divided by \(p^{h+r}\), is \(uD_Z\bmod p\). Taylor expansion of \(W\) multiplies it by \(W'(Z_0)\bmod p\). The binomial congruences also define the extension from integer \(j\) to \(p\)-adic \(j\).

If \(W(Z_0)\) is divisible by \(p^h\), the normalized determinant \(W(Z_{k_0+Tj})/p^h\) is a bijection of \(\mathbb Z_p\). Each new input digit changes the corresponding output digit by the same unit \(W'(Z_0)D_Z\). Hence there is a unique \(\kappa\in\mathbb Z_p\) with zero determinant, and
\[
v_p(W(Z_{k_0+Tj}))=h+v_p(j-\kappa)\qquad(j\ne\kappa).
\]
If \(v_p(W(Z_0))<h\), the valuation is constant on the progression.

To connect this to square directions, use \(A=4Z^2+1\) and
\[
A Q_Z(a,b)=(Aa-3Zb)^2+Wb^2.
\]
At an inert divisor of \(W\), \(A\) is a nonsquare unit, since \(W=(10Z^2+1)^2+4A\) and \(A,W\) cannot vanish together modulo an odd prime. A primitive solution has \(b\) a unit. The valuation of \((Aa-3Zb)^2-AH^2\) is twice the minimum valuation of its two coordinates. Thus finite odd determinant valuation \(d\) fails for the first time modulo \(p^{d+1}\). For even \(d\), division by \(p^d\) leaves a smooth unit norm equation with a solution modulo \(p\), so a primitive \(p\)-adic solution exists.

**Exact address counts.** Among \(j\bmod p^L\), exactly \((p-1)p^{L-r-1}\) have \(v_p(j-\kappa)=r\) for each \(0\le r<L\), and one has valuation at least \(L\). At conic precision \(p^{h+L}\), the number of surviving **index addresses** is therefore
\[
1+(p-1)\sum_{\substack{0\le r<L\\h+r\ {\rm even}}}p^{L-r-1}.
\]
The limiting locally admissible fraction on the progression is \(1/(p+1)\) for odd \(h\), and \(p/(p+1)\) for even \(h\).

## Frozen controls and scope

Both checked progressions have \(h=1\). The digits shown are the first four digits of \(\kappa\), least significant first.

| \(p\) | \(k_0\) | \(T\) | \(D_Z\bmod p\) | \(W'(Z_0)D_Z\bmod p\) | Digits |
|---:|---:|---:|---:|---:|---|
| 823 | 42 | 103 | 289 | 393 | \(790,117,11,272\) |
| 5483 | 2 | 2741 | 4370 | 1527 | \(1657,2006,3863,1915\) |

At \(5483,\ k=2\) the determinant has valuation one, so the literal \(+25\) target is excluded. At the first lifted representative \(k=4541839\), the determinant has valuation exactly two, with \(W/5483^2\equiv1835\pmod{5483}\). This verifies opposite local outcomes along the same frozen progression.

On the intersection of the two base progressions, the two address counts combine by CRT, since \(103\cdot823^L\) and \(2741\cdot5483^L\) are coprime. In particular, the actual index
\[
k=4106150004439784423
\]
has valuation exactly two at both primes. The same holds throughout its residue class modulo \(5748869132177293163\). This proves that these two primes do not cover the frozen indices by local obstructions. The \(p\)-adic address \(\kappa\) itself is a zero of the interpolated determinant. The determinant is positive at every actual frozen integer index, so the address is never an actual zero. The locally admissible indices remain undecided as integer square directions.

## Replay

Run from the [pinned verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane). I checked the four digits at both primes and the simultaneous valuation-two index.


Run `python3 -I -B verify.py` from this directory. Positive joint control remains local only.
