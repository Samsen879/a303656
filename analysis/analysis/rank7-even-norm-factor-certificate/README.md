# Use even definite norm witnesses as rank-7 factor certificates

In the certified imaginary donor field, any non-scalar exponent-two literal norm witness yields a proper divisor of at most 407 bits. Exact primitive exponent-two branch is excluded; residue-only checks recover a divisor or coordinates at general exact witnesses. Root true and strict countercontrols passed; C/T still UNKNOWN.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** The 426-bit imaginary field now gives an even-power factor route. **Any non-scalar solution of \(x^2+Py^2=C^2\) would produce a proper divisor of the literal \(C\)**, with a complementary representation at smaller norm. This requires neither the odd class exponent nor a Pell cycle. I verified the extraction on controls and independently ruled out the primitive exponent-two branch on the literal input. No literal witness was found.

### Exponent two is a proper-divisor certificate

Use the previously certified prime \(P=s^2-C\equiv7\bmod8\), \(s=\lfloor\sqrt C\rfloor+452\). Suppose \(x^2+Py^2=C^2\) with \(y\ne0\), and set \(g=\gcd(x,y)\), \(d=C/g\). Then
\[
\frac{x+y\sqrt{-P}}{g}=\pm(a+b\sqrt{-P})^2,\qquad a^2+Pb^2=d .
\]

Indeed, the primitive part has norm \(d^2\). At inert primes all content was removed by \(g\). At each split prime, only one orientation remains, and its exponent is even because the norm is a square. Thus the primitive principal ideal is the square of an ideal of norm \(d\). The class group of discriminant \(-P\) has odd order, so that ideal is principal. Its generator has odd norm and lies in \(\mathbb Z[\sqrt{-P}]\). The only units are \(\pm1\).

For the literal input there is no representation of \(C\) at exponent one. Hence \(g>1\). The new generator is nonreal, so \(d\ge P+1\), making \(g\) a proper factor with **at most 407 bits**. Conversely, a nonreal representation \(d=a^2+Pb^2\) of a proper divisor produces an exponent-two certificate by squaring and multiplying by \(C/d\).

There is also a direct check of the primitive exclusion. If \(\gcd(x,y)=1\), factoring \((C-x)(C+x)=Py^2\) gives a representation of \(C\) or \(2C\) by \(a^2+Pb^2\), according to parity. The earlier congruence excludes \(C\). For \(2C\), the least absolute residue of \(s\sqrt2\bmod P\) is **more than \(184\sqrt{2C}\)**, so a first coordinate in the required interval cannot exist.

### Compact extraction at any exponent

For any nonscalar exact norm \(x^2+Py^2=C^j\), even or odd, remove full common factors of \(C\) from both coordinates while \(C\mid y\). Each removal lowers \(j\) by two. Afterward, **residues modulo \(C\) suffice**. If \(y\) is a unit modulo \(C\), then \(x/(sy)\) is a square root of \(-1\bmod C\). If \(\gcd(y,C)\) is proper, it is already a factor. When its saturated support is a square, Gaussian gcd on the complementary block recovers full coordinates for \(C\). No expansion of a large \(C^j\) is needed for this residue check.

The controls recover \(137=4^2+11^2\) from a primitive exponent-two witness and split \(2697=93\cdot29\) from a nonprimitive one, with \(v_3(2697)=1\). They also recover \(153=3^2+12^2\) from residues with inert square content. The true Gaussian norm \(17\) gives a strict failure at exponent two in the field of discriminant \(-47\), while exponent five works.

Run `python3 -I -B check.py` in this directory.
