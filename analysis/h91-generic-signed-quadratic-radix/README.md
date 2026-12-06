# Signed quadratic radix carries without materializing the modulus

### Carry theorem

Represent a residue by \(u+cv\) modulo \(Q=c^2+s\). Put \(h=c/2\), \(H=|s|\). Normalize to
\[
-h\le u<h,\qquad -h-1\le v\le h.
\]
Carry the lower digit by taking \(q=\lfloor(u+h)/c\rfloor\) and replacing \((u,v)\) with \((u-cq,v+q)\). If the upper digit is outside its interval, take \(t=\lfloor(v+h)/c\rfloor\) and replace \((u,v)\) with \((u-st,v-ct)\). This fold subtracts exactly \(tQ\).

For initial bounds \(|u|\le U,\ |v|\le V\), the first lower carry is at most \(A=\lfloor(U+h)/c\rfloor\) in absolute value. The first possible top carry is at most \(B_0=\lfloor(V+A+h)/c\rfloor\). After a top carry bounded by \(B_i\), the next lower carry is at most \(\lceil HB_i/c\rceil\), and the next top carry, if needed, is at most
\[
 B_{i+1}=\left\lceil HB_i/c^2\right\rceil.
\]
When \(HB_i\le c\), the next lower carry has absolute value at most one and the top slack absorbs it. Otherwise the positive bounds decrease strictly. This proves termination and gives a finite carry budget entirely in integer arithmetic.

For streamed products, splitting each signed digit product as \(l+ck\), with \(|l|,|k|<c\), gives \(U=(1+3H)(c-1)\) and \(V=(3+H)(c-1)\). In the \(s=3,\ c\ge20\) kernel used for \(529515\), these give \(A=10,\ B_0=6\), so **one top fold and two lower sweeps suffice**. This is an analytic check on that kernel. The independent replay below uses older orders.

The slack matters. At \(c=6,s=3\), strictly balancing both digits cycles \((3,2)\to(-6,-3)\to(3,2)\). With the stated slack, every normalized representative has absolute value at most \((c^2+3c)/2<Q\). Thus zero is exactly \((0,0)\). Compare arbitrary representations by normalizing their difference.

### Rejecting an exponent reduction

For a unit base \(B\) and a fixed unit prefactor, a proposed period \(p\) preserves the full phase for **all** exponents iff \(B^p=1\). It preserves the **squared** phase iff \(B^{2p}=1\). For a single exponent \(n\), replace \(p\) in those tests by \(n-(n\bmod p)\). Test each identity by digit powering and normalizing power minus one.

The squared test must allow composite-modulus sign mixtures. For example, \(6^2=1\bmod35\), although \(6\) is neither \(1\) nor \(-1\bmod35\). Also, a squared period \(p\) dividing \(2T\) does not by itself establish H91 family invariance. The required test is \(B^{2T}=1\). Negative powers require a unit, and the radix itself is a unit iff \(\gcd(c,s)=1\).

The independent replay used the frozen address and the cubic signed trace at these already covered orders:

| Old order \(m\) | Modulus bits | Literal gcd | Is \(n\mapsto n\bmod(m/3)\) valid for this frozen \(n\)? |
|---:|---:|---:|:---|
| 1575 | 13,774 | 1 | No |
| 1845 | 16,135 | 1 | Yes |
| 99 | 866 | 199 | Yes |

In all three rows, \(m/3\) fails the universal squared-period test. The \(99\) cell preserved orientation \(127\) and squared label \(56\) at \(199\), with bare depth one and ordinate depth two. It also preserved orientation \(694\) and literal \(P=282\bmod991\).


Run `python3 -IB verify.py`; it checks signed carry bounds with explicit-modulus oracles and the literal earlier-order period controls. This replay does not independently regenerate the earlier nine-positive/47-negative catalogue or close any new H91 phase.
