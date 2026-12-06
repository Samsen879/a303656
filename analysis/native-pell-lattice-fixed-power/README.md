# Exclude the exact bounded-coefficient native Pell branch

Let r=5^78013467072450. This note proves that u²=Dr²+2hr+A has no integer solution for D=2,3, negative integer A, and |A|,|h| bounded by the exact constant below. Application to a broader mixed-denominator theorem is conditional on its separate algebraic reductions; this note does not certify those reductions.

### Exact reduction

Use the established coefficient identity with \(M=0\),
\[
F_i\overline F_i-F_0\overline F_0
  =T^2(Az^2+Bzw+Dw^2)\Delta_i.
\]
At the native values \(z=5^{348075}\), \(w=5^{78013467420525}\), the scalar equality is \(c^2=Az^2+Bzw+Dw^2\). Since \(z\mid w\), this implies \(z\mid c\). Write
\[
u=|c|/z,\qquad h=B/2,\qquad r=w/z=5^{78013467072450}.
\]
The inherited conditions give \(A<0\), \(h\in\mathbb Z\), and \(|A|,|h|\le M_*=4\cdot84^2\,2^{37962}\). The equation to rule out is
\[
u^2=Dr^2+2hr+A.
\]
Set \(x=Dr+h\) and \(L=h^2-DA\). Then \(x^2-Du^2=L>0\) and \(L\le M_*^2+3M_*=:L_*\).

### Pell reduction and lattice exclusion

Take the integral norm-one unit \(\varepsilon=3+2\sqrt2\) or \(2+\sqrt3\). For each \(D\), the verifier fixes one exponent \(m\) and encloses
\[
\theta=2Dr\,\varepsilon^{-m}
\]
in the interval \([1/2,128]\). A putative solution gives
\[
\beta=(x+u\sqrt D)\varepsilon^{-m}=p+q\sqrt D,\qquad p,q\in\mathbb Z.
\]
Writing \(v=x+u\sqrt D>1\), the identity \(v=2x-L/v\) gives
\[
|\beta-\theta|\le (2M_*+L_*)\varepsilon^{-m}<2^{-153000}.
\]
Indeed, the certified upper bound on \(\theta\) implies \(\varepsilon^m\ge r/32>2^{78013467072450}\). Also \(1/4<\beta<129\) and \(\bar\beta=L/\beta\), so \(|q|<2^{76000}\). The same bounds apply to every allowed \(A,h\).

Put \(Q=2^{153000}\), \(R=2^{76000}\), and \(s=\lfloor Q\sqrt D\rfloor\). The verifier produces an integer \(t\) with \(t\le Q\theta\le t+1\). Thus the lattice point \((q,sq+Qp)\) would have to lie in
\[
[-R,R]\times[t-R-4,t+R+4].
\]
For \(a+b\sqrt D=\varepsilon^\ell\), this lattice has the basis
\[
(b,sb-Qa),\qquad (a,sa-QDb).
\]
Its determinant is \(Q(a^2-Db^2)=Q\). Inverting this basis gives two closed intervals for the integer basis coordinates. **Both intervals miss the integers for each native \(D\).**

### Standalone replay

All arithmetic is exact. An interval triple \((a,b,e)\) represents \([a2^e,b2^e]\). Products round the two endpoints outwards, so no logarithm or floating-point decision enters the proof. The interval mantissas have at most 153,161 bits, and multiplication uses at most twice that width.

Run `python3 -I -S -B verify.py`.

```text
2 1 [5, 7] [False, False]
3 1 [9, 7] [False, False]
positive 2 14 5
positive 3 20 6
```

The reusable step is the unit normalization: it turns a bounded-coefficient equation at a specified enormous prime power into a single shifted lattice box for each \(D\). Emptiness depends on the actual shifted position and must be certified anew if the exponent changes. Denominators beyond the inherited range and ordinary-height constructions outside this model remain open.