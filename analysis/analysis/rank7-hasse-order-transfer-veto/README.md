# Rule out neighboring ECPP order transfer into literal rank-7 factors

A quantitative Hasse bound excludes the 813-bit certified prime order factor q from every elliptic curve over any prime factor of C. Endpoint scalar sq reduces to its cofactor s for good-reduction groups; intermediate failure and other factoring routes remain possible. Root positive/negative exact controls replayed, no literal factor or C/T decision.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I ruled out an entire order-transfer route from the ECPP certificate of the neighboring prime \(N=C-2370^2\). Its first step has elliptic-curve order \(sq\), with \(s=486854=2\cdot229\cdot1063\) and \(q\) an 813-bit certified prime. **No elliptic curve over any prime divisor of \(C\) has order divisible by \(q\).** For order-annihilation tests transferred from this step, the scalar can therefore be reduced from \(sq\) to \(s\), regardless of the curve or twist chosen.

### Hasse obstruction

Let \(C\) be composite, \(1<s<C\), and \(q\ge16\). Put \(H=1+2(\lfloor\sqrt C\rfloor+1)\). Suppose
\[
|C-sq|q+2CH<q^2.
\]
If \(p\mid C\) and an elliptic curve over \(\mathbb F_p\) has order \(jq\), then Hasse’s bound gives \(p>q/2\): for \(p\le q/2\), even \(p+1+2\sqrt p<q\). With \(d=C/p\), we have \(d<2C/q\), and
\[
q|dj-s|\le |C-sq|+d\,|jq-p|
          < |C-sq|+(2C/q)H<q .
\]
Thus \(dj=s\). Since \(p\) is a proper prime divisor of \(C\), \(d>1\), so this route can succeed only if \(\gcd(C,s)>1\), in which case that gcd is already a proper factor.

For the literal input the inequality holds and \(\gcd(C,s)=1\). Because \(q\) is prime, multiplication by \(q\) is an automorphism of every good-reduction point group at \(p\mid C\). Over each such field, \([sq]P=0\) is therefore equivalent to \([s]P=0\). This concerns endpoint annihilation. It does not rule out a useful nonunit encountered in an intermediate affine addition for some other scalar.

The controls show both sides. At \(C=2481\), the inequality holds and a donor order \(3\cdot827\) can transfer its \(827\)-part to a curve over the factor \(827\). The predicted cofactor is \(3\). At \(C=33\), the donor order \(34\) differs from \(C\) by only one, and \(\gcd(C,2)=1\), yet a curve over \(11\) has order \(17\). The quantitative inequality matters.

### Standalone replay

Run `python3 -I -B check.py` in this directory.
