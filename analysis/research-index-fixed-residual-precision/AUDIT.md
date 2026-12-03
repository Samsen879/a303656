# Fixed #768/#774 modular-floor precision audit

The actual original and refined valuation-two-at-47 representatives are held fixed. This delta does not obtain either value of v−49u modulo 103. The required values remain 20 and 25 respectively on the two clocks. The former 47-depth package is restored with its original manifest SHA-256 9c7bb59cfb95baf81b3df186a74eac3fa1be51454a0c28612f5f244f41af5e43. Its three mathematical inputs are independently fetched at the immutable commits in DEPENDENCIES.json. The authored package bytes come from the prior sealed receipt. The public sources and old checker do not imply a global third norm.

## Directed original-exponent attempt

Verify.py uses exact nonnegative dyadic endpoints (integer mantissa, integer power-of-two exponent). Both directions use integer outward rounding for addition, subtraction, multiplication, division by a positive integer and square root. It uses binary powering on the original exponents and never expands their enormous integer values. At 128, 512, 2048, 8192 and 32768 mantissa bits it computes the actual first radical enclosure in each case. The lower and upper endpoints both remain in binary order 15997339567143807659843. At 32768 bits, the width has binary order 15997339567143807627135. This is much larger than either CRT period. Since the first quotient is unresolved, the script does not invent an L for the second radical.

The small arithmetic fixture evaluates the sign of the defining polynomial exactly at both ends of two nested enclosures. This checks interval polarity and contraction independently of the large-exponent resource computation.

## Exact precision scale for this method

Let A=K+U, d=sqrt(delta), and L0=sqrt(T−1+2d), using the original labels of #736 and #768. One has
```
GT      = 3^A − 3^K − 5^(U+W) + 5^U
G delta = 5^C + 3^C − 3^A − 5^U .
```
The source relation C−WR=U is checked by modular readback in the restored package. Here 2(U+W)<K−1 and U>300 imply that GT differs from 3^A by less than 2^(-200)·3^A. To bound the correction 2d/T, use T>3^K/G and delta<2·5^C/G. Since 6K>5C,
```
T^2/d^2 > 3^(2K)/(2G·5^C) > (243/125)^(C/3)/(2G).
```
The short-power guard puts this above (2·2^200)^2. Thus L0²/(3^A/G) lies between 1−2^(-200) and 1+2^(-200). The bounds on delta follow likewise from C−U>1000 and 5^1000>2^200·3^1000.

The replay uses rational upper and lower logarithms. For 1≤x≤2, t=(x−1)/(x+1) and the 64-term expansion of log x, the omitted tail is between zero and 2t^129/(129(1−t²)). Monotone division by the certified log 2 interval verifies floor(log2 L0), floor(log2 d), and the exact 46,871,357,944,725,056,243,800-bit length of 5^C. A dense copy of that single integer would occupy at least 5,858,919,744,490,632,030,475 bytes before arithmetic temporaries.

L0 is irrational because delta=17 mod 23 is nonsquare. In its binade of exponent e, consecutive p-bit dyadics have spacing 2^(e−p+1). Both endpoints of any putative width-B enclosure around L0 would belong to this binade, since L0 is separated from the binade boundaries by much more than B. The original L selector changes at boundaries separated by exactly B. A single connected interval that certifies the selected quotient must fit into one cell. It cannot bypass this requirement by reducing the answer modulo 103, since adjacent possible quotient values differ modulo 103. Accordingly the necessary significand precision is e+1−floor(log2 B). The exact thresholds are:
```
unrefined 15997339567143807659797 bits
refined   15997339567143807659780 bits
```
This is about 2 decimal zettabytes for one dense endpoint. It is a restriction of the stated interval method. It does not rule out an exact compressed, modular, or correlated computation of the two quotient digits.

## Sufficient absolute widths for an exact implementation

The integral polynomial f_L(x)=(x²−T+1)²−4delta is nonzero at every integer because delta is nonsquare. On the length-one neighborhood of L0, |f'_L|<24 L0 d: the central inner difference is 2d, its change is at most 2L0+1, and d>1000B sqrt(T). Thus |L0−j|>1/(24L0d) for each integer j within distance one. More distant integers pose no boundary issue. An enclosing interval of width less than 2^(-39433018539506335781718) therefore certifies its CRT floor cell. This is a sufficient absolute width, not the actual distance to the nearest boundary.

Once L is fixed, put J=delta+T−L² and A_Y=L²−1−T, so Y_*²=A_Y−2sqrt(J). On each actual L class J=2 mod 3 is nonsquare. The analogous polynomial f_Y(x)=(x²−A_Y)²−4J and the bounds sqrt(2B) T^(1/4)<Y_*<sqrt(12B) T^(1/4) give the derivative bound 24Y_*d and the two sufficient width exponents in EXPECTED.txt. In that estimate J<delta and Y_*<sqrt(T)<d/1000. Exact subtraction after a future successful L recovery can use the positive expression (A_Y²−4J)/(A_Y+2sqrt(J)) for Y_*². These statements preserve L0+B≤L<L0+2B and the strict Y<Y_* convention. The physical bounds H<n<2H and the six marked readings belong to the fixed radical representatives verified in the preceding packages.

## Replay

Run `python3 -B verify.py | diff -u EXPECTED.txt -` and `sha256sum -c SHA256SUMS.txt`. The restored 47-depth package is separate and byte-for-byte identical under its original manifest. The program needs only the Python standard library.
